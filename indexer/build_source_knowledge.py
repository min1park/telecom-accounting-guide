# -*- coding: utf-8 -*-
"""Build a source-first knowledge ledger from data/*.js.

This is not a vector index.  It normalizes the embedded HTML knowledge entries
into document/page/original-text units so later search can cite evidence safely.

Usage:
    python indexer/build_source_knowledge.py

Outputs:
    indexer/source_knowledge.json
    indexer/source_knowledge_report.json
"""
import datetime as _dt
import html
import io
import json
import os
import re
import sys
from collections import Counter, defaultdict

import pdfplumber
from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
OUT_PATH = os.path.join(ROOT, "indexer", "source_knowledge.json")
REPORT_PATH = os.path.join(ROOT, "indexer", "source_knowledge_report.json")
SHINGLE_LEN = 16


def read_json_array_from_register_data(path):
    text = io.open(path, encoding="utf-8").read()
    try:
        inner = text.split("[", 1)[1].rsplit("]", 1)[0]
        return json.loads("[" + inner + "]")
    except Exception as exc:
        raise RuntimeError("registerData parse failed: %s: %s" % (path, exc))


def content_to_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, dict):
        parts = []
        if content.get("question"):
            parts.append("□ 질의내용\n" + str(content.get("question", "")).strip())
        if content.get("answer"):
            parts.append("□ 답변내용\n" + str(content.get("answer", "")).strip())
        for key, value in content.items():
            if key in ("question", "answer"):
                continue
            parts.append("%s\n%s" % (key, value))
        return "\n\n".join(p for p in parts if p.strip())
    return json.dumps(content, ensure_ascii=False)


def html_to_plain(text):
    text = html.unescape(text or "")

    def img_repl(match):
        tag = match.group(0)
        alt = re.search(r'alt=["\']([^"\']+)["\']', tag, re.I)
        return " [그림: %s] " % alt.group(1) if alt else " [그림] "

    text = re.sub(r"<img\b[^>]*>", img_repl, text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</p\s*>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return re.sub(r"[ \t]+\n", "\n", text).strip()


def normalize_for_match(text):
    text = html_to_plain(text)
    text = text.lower()
    text = text.replace("ㆍ", "").replace("·", "").replace("‧", "")
    return re.sub(r"[\W_]+", "", text, flags=re.UNICODE)


def compact_ws(text):
    return re.sub(r"\s+", " ", html_to_plain(text)).strip()


def source_label(category, year, source_company):
    y = str(year or "")
    co = source_company or ""

    if "회계처리 일원화" in category:
        if y == "2021":
            return "[자문단]2022.12_2021회계연도 회계처리 일원화 방안(배포용).pdf"
        if y == "2022":
            return "[자문단]2023.12_2022회계연도 일원화방안(회계법인).pdf"
        return "[자문단] 파일결합본.pdf (FY%s 회계처리 일원화 방안)" % y

    if "회계전문위원회" in category:
        if y == "2019":
            return "[자문단]2020.03_제1차 회계전문위원회 서면회의 안건_★ 회의결과_수정본.pdf"
        if y == "2021":
            return "[자문단]2022.12_FY2021 회계전문위원회 회의 결과(배포용).pdf"
        if y == "2022":
            return "[자문단]2023.12_2023년도 회계전문위원회 회의 결과 최종(회계법인).pdf"
        if y == "2023":
            return "[자문단]2024.12_2023회계연도 회계전문위원회 1차 안건(회의결과).pdf"
        if y == "2024":
            return "251217_FY2024 설명자료.pdf"
        return "[자문단] 파일결합본.pdf (FY%s 회계전문위원회 회의 결과)" % y

    guide_ver = {
        "2016": "2017.12",
        "2017": "2018.03",
        "2019": "2020.04",
        "2020": "2021.05",
        "2021": "2022.04",
        "2022": "2023.04",
    }.get(y)
    guide_base = "[가이드라인]영업보고서 작성 참고자료_%s.pdf" % guide_ver if guide_ver else None

    if "영업보고서 검증" in category or "지적사항" in category:
        if y in ("2023", "2024"):
            return "[해설서]전기통신사업 회계분리기준 해설서_2026.04.pdf (지적사항 섹션)"
        return (guide_base + " (지적사항)") if guide_base else "[가이드라인] FY%s (지적사항, 미상)" % y

    if "영업보고서 작성 주의" in category:
        return (guide_base + " (작성 주의사항)") if guide_base else "[가이드라인] FY%s (작성 주의사항, 미상)" % y

    if category == "참고자료" or "참고자료" in category:
        return (guide_base + " (참고자료)") if guide_base else "[가이드라인] FY%s (참고자료, 미상)" % y

    if "질의" in category:
        if y == "2020" and co == "SK브로드밴드":
            return "[사전질의]2020회계연도전기통신사업회계제도질의답변서_SK브로드밴드(배포용).pdf"
        if y == "2022" and co:
            return "[질의회신]2022회계연도 전기통신사업 회계제도 질의·답변서(배포용)_1차~4차.pdf"
        if y == "2025" and co:
            return "[질의회신]2025회계연도 전기통신사업 회계제도 질의 답변서_%s.pdf" % co
        qna_guide_ver = {
            "2016": "2017.12",
            "2017": "2018.03",
            "2019": "2020.04",
            "2020": "2021.05",
            "2021": "2022.04",
            "2022": "2023.04",
        }.get(y)
        if qna_guide_ver:
            return "[가이드라인]영업보고서 작성 참고자료_%s.pdf (질의회신 섹션, 추정)" % qna_guide_ver
        co_label = (" _" + co) if co else ""
        return "[자문단] 파일결합본.pdf 또는 [질의회신] FY%s%s (출처 미상)" % (y, co_label)

    if "해설서" in category:
        return "[해설서]전기통신사업 회계분리기준 해설서_2026.04.pdf"
    if "고시" in category:
        return "[고시]전기통신사업 회계분리기준(과학기술정보통신부고시)(제2025-23호).pdf"
    return ""


def split_label_section(label):
    m = re.match(r"^(.*?\.pdf)(?:\s*\((.*)\))?$", label or "")
    if not m:
        return label or "", ""
    return m.group(1), m.group(2) or ""


def list_pdf_files():
    out = []
    for dirpath, _, filenames in os.walk(ROOT):
        for filename in filenames:
            if filename.lower().endswith(".pdf"):
                path = os.path.join(dirpath, filename)
                rel = os.path.relpath(path, ROOT)
                out.append(
                    {
                        "path": path,
                        "relative_path": rel,
                        "name": filename,
                        "norm_name": normalize_filename(filename),
                    }
                )
    return out


def normalize_filename(name):
    return re.sub(r"[\W_]+", "", name.lower(), flags=re.UNICODE)


def find_pdf_by_tokens(pdf_files, must_have=(), prefer=()):
    candidates = []
    for rec in pdf_files:
        n = rec["name"]
        nn = rec["norm_name"]
        if all((token in n or normalize_filename(token) in nn) for token in must_have):
            score = sum(1 for token in prefer if token in n or normalize_filename(token) in nn)
            candidates.append((score, len(rec["relative_path"]), rec))
    if not candidates:
        return None
    candidates.sort(key=lambda x: (-x[0], x[1]))
    return candidates[0][2]


def resolve_pdf(label, category, year, pdf_files):
    doc_name, section = split_label_section(label)
    y = str(year or "")

    if not doc_name:
        return None, doc_name, section, "source_unknown"

    exact = find_pdf_by_tokens(pdf_files, must_have=(doc_name,))
    if exact:
        return exact, doc_name, section, "document_resolved"

    if "제2025-23호" in doc_name:
        rec = find_pdf_by_tokens(pdf_files, must_have=("제2025-23호",))
        return rec, doc_name, section, "document_resolved" if rec else "document_missing"

    if "해설서" in doc_name and "2026.04" in doc_name:
        rec = find_pdf_by_tokens(pdf_files, must_have=("해설서", "2026.04"), prefer=("data",))
        return rec, doc_name, section, "document_resolved" if rec else "document_missing"

    guide_match = re.search(r"_(\d{4}\.\d{2})\.pdf", doc_name)
    if guide_match:
        ver = guide_match.group(1)
        rec = find_pdf_by_tokens(pdf_files, must_have=("가이드라인", ver), prefer=("영업보고서",))
        return rec, doc_name, section, "document_resolved" if rec else "document_missing"

    # 뷰어 라벨형 가이드라인 파일명([가이드라인]2023.04_... 등 버전이 앞에 오는 꼴)도 해석
    ver_anywhere = re.search(r"(20\d{2}\.\d{2})", doc_name)
    if "가이드라인" in doc_name and ver_anywhere:
        rec = find_pdf_by_tokens(pdf_files, must_have=("가이드라인", ver_anywhere.group(1)), prefer=("영업보고서",))
        return rec, doc_name, section, "document_resolved" if rec else "document_missing"

    if y == "2024" and "회계전문위원회" in category:
        rec = find_pdf_by_tokens(pdf_files, must_have=("FY2024",))
        return rec, doc_name, section, "document_resolved" if rec else "document_missing"

    rec = find_pdf_by_tokens(pdf_files, must_have=(doc_name.replace("[", "").replace("]", ""),))
    return rec, doc_name, section, "document_resolved" if rec else "document_missing"


def fallback_pdf(category, pdf_files):
    if "영업보고서 검증" in category or "지적사항" in category:
        return find_pdf_by_tokens(pdf_files, must_have=("해설서", "2026.04"), prefer=("data",))
    return None


def alternate_pdf_candidates(category, year, pdf_files):
    y = str(year or "")
    if "회계전문위원회" in category and y == "2024":
        out = []
        for rec in pdf_files:
            if os.path.dirname(rec["path"]) != ROOT:
                continue
            if rec["name"].startswith("251") and (
                "회계전문위원회" in rec["name"] or "배부기준수" in rec["name"]
            ):
                out.append(rec)
        return out
    return []


def unique_pdf_records(records):
    seen = set()
    out = []
    for rec in records:
        if not rec:
            continue
        key = rec["relative_path"]
        if key in seen:
            continue
        out.append(rec)
        seen.add(key)
    return out


def match_entry_against_pdf(entry, pdf_rec, pages_cache):
    document_path = pdf_rec["relative_path"]
    if document_path not in pages_cache:
        print("loading PDF:", document_path, flush=True)
        pages_cache[document_path] = build_doc_search(extract_pdf_pages(pdf_rec["path"]))
    return match_pages(entry["title"], entry["plain_text"], pages_cache[document_path])


def confidence_rank(page_match):
    if not page_match:
        return (0, 0)
    ranks = {"low": 1, "medium": 2, "high": 3}
    return (ranks.get(page_match["confidence"], 0), page_match["score"])


def clean_pdf_text(text):
    text = (text or "").replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"법제처\s+\d+\s+국가법령정보센터", "", text)
    return text.strip()


def extract_pdf_pages(path):
    pages = []
    try:
        reader = PdfReader(path)
        for i, page in enumerate(reader.pages, 1):
            text = clean_pdf_text(page.extract_text() or "")
            pages.append({"page": i, "text": text, "norm": normalize_for_match(text)})
        return pages
    except Exception:
        pages = []

    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages, 1):
            text = clean_pdf_text(page.extract_text() or "")
            pages.append({"page": i, "text": text, "norm": normalize_for_match(text)})
    return pages


def build_doc_search(pages):
    shingle_pages = defaultdict(set)
    for page in pages:
        norm = page["norm"]
        seen_on_page = set()
        if len(norm) < SHINGLE_LEN:
            continue
        for pos in range(0, len(norm) - SHINGLE_LEN + 1):
            shingle = norm[pos : pos + SHINGLE_LEN]
            if shingle in seen_on_page:
                continue
            shingle_pages[shingle].add(page["page"])
            seen_on_page.add(shingle)
    return {
        "pages": pages,
        "shingle_pages": shingle_pages,
    }


def find_probe_pages(doc, probe, max_hits=30):
    if not probe:
        return set()
    if len(probe) == SHINGLE_LEN:
        return set(doc["shingle_pages"].get(probe, set()))
    if len(probe) > SHINGLE_LEN:
        probes = select_chunks(probe, chunk_len=SHINGLE_LEN, max_chunks=3)
        pages = set()
        for p in probes:
            pages.update(doc["shingle_pages"].get(p, set()))
        return pages

    # Short probes are uncommon and noisy.  Keep a bounded fallback for tiny
    # entries rather than indexing every possible short substring.
    out = set()
    for page in doc["pages"]:
        if probe in page["norm"]:
            out.add(page["page"])
            if len(out) >= max_hits:
                break
    return out


def select_chunks(norm_text, chunk_len=SHINGLE_LEN, max_chunks=32):
    if not norm_text:
        return []
    if len(norm_text) <= chunk_len:
        return [norm_text] if len(norm_text) >= 8 else []
    if max_chunks <= 1:
        return [norm_text[:chunk_len]]
    step = max(chunk_len, (len(norm_text) - chunk_len) // (max_chunks - 1))
    chunks = []
    seen = set()
    for pos in range(0, max(1, len(norm_text) - chunk_len + 1), step):
        chunk = norm_text[pos : pos + chunk_len]
        if len(chunk) >= 8 and chunk not in seen:
            chunks.append(chunk)
            seen.add(chunk)
        if len(chunks) >= max_chunks:
            break
    tail = norm_text[-chunk_len:]
    if len(tail) >= 8 and tail not in seen and len(chunks) < max_chunks:
        chunks.append(tail)
    return chunks


def match_pages(entry_title, entry_text, doc):
    title_norm = normalize_for_match(entry_title)
    body_norm = normalize_for_match(entry_text)
    title_chunks = select_chunks(title_norm, chunk_len=SHINGLE_LEN, max_chunks=3) if len(title_norm) >= 8 else []
    chunks = select_chunks(body_norm, chunk_len=SHINGLE_LEN, max_chunks=36)
    if not title_chunks and not chunks:
        return None

    page_hits = defaultdict(lambda: {"title_hits": 0, "chunk_hits": 0})
    for title_chunk in title_chunks:
        for page_no in find_probe_pages(doc, title_chunk, max_hits=50):
            page_hits[page_no]["title_hits"] += 1

    for chunk in chunks:
        for page_no in find_probe_pages(doc, chunk, max_hits=12):
            page_hits[page_no]["chunk_hits"] += 1

    scored = []
    denom = max(1, len(chunks))
    page_text_by_no = {page["page"]: page["text"] for page in doc["pages"]}
    for page_no, hit in page_hits.items():
        title_hit = hit["title_hits"] > 0
        hits = hit["chunk_hits"]
        hit_ratio = hits / denom
        title_ratio = hit["title_hits"] / max(1, len(title_chunks))
        score = hit_ratio + min(0.35, title_ratio * 0.35)
        if score > 0:
            scored.append(
                {
                    "page": page_no,
                    "score": round(score, 4),
                    "title_hit": title_hit,
                    "chunk_hits": hits,
                    "chunk_count": len(chunks),
                    "text_excerpt": compact_ws(page_text_by_no.get(page_no, ""))[:300],
                }
            )

    if not scored:
        return None

    scored.sort(key=lambda x: (-x["score"], x["page"]))
    best = scored[0]
    if best["score"] >= 0.55 or (best["title_hit"] and best["chunk_hits"] >= 2):
        confidence = "high"
    elif best["score"] >= 0.30 or (best["title_hit"] and best["chunk_hits"] >= 1):
        confidence = "medium"
    elif best["score"] >= 0.14 or best["title_hit"]:
        confidence = "low"
    else:
        return None

    candidate_pages = [c for c in scored[:5] if c["score"] >= max(0.14, best["score"] * 0.45)]
    pages_sorted = sorted(c["page"] for c in candidate_pages)
    page_start = page_end = best["page"]
    if pages_sorted:
        page_start = min(pages_sorted)
        page_end = max(pages_sorted)

    return {
        "page_start": page_start,
        "page_end": page_end,
        "best_page": best["page"],
        "confidence": confidence,
        "score": best["score"],
        "candidates": candidate_pages,
    }


def load_entries():
    entries = []
    duplicate_ids = Counter()
    for fname in sorted(f for f in os.listdir(DATA_DIR) if f.endswith(".js")):
        path = os.path.join(DATA_DIR, fname)
        arr = read_json_array_from_register_data(path)
        for idx, entry in enumerate(arr):
            legacy_id = entry.get("id") or ""
            if legacy_id:
                duplicate_ids[legacy_id] += 1
            stable_id = legacy_id if legacy_id else "%s#%d" % (fname.replace(".js", ""), idx)
            content_raw = entry.get("content", "")
            content_text = content_to_text(content_raw)
            title = entry.get("title", "")
            plain_text = html_to_plain(content_text)
            full_text = (title + "\n" + plain_text).strip()
            entries.append(
                {
                    "id": stable_id,
                    "legacy_id": legacy_id,
                    "source_file": fname,
                    "index_in_file": idx,
                    "category": entry.get("category", ""),
                    "year": str(entry.get("year", "")) if entry.get("year") is not None else "",
                    "title": title,
                    "content": content_raw,
                    "plain_text": plain_text,
                    "full_text": full_text,
                    "source_company": entry.get("source_company"),
                    "source_category": entry.get("source_category"),
                    "source_pdf": entry.get("source_pdf"),
                    "related_tags": entry.get("related_tags") or [],
                }
            )
    duplicates = [k for k, v in duplicate_ids.items() if v > 1]
    return entries, duplicates


def build():
    entries, duplicate_ids = load_entries()
    pdf_files = list_pdf_files()
    pages_cache = {}

    out_entries = []
    status_counts = Counter()
    category_counts = Counter()
    document_counts = Counter()
    resolved_via_counts = Counter()
    missing_documents = Counter()
    low_confidence = []
    unmatched = []

    for entry in entries:
        category_counts[entry["category"]] += 1
        label = source_label(entry["category"], entry["year"], entry["source_company"])
        # entry별 검증된 source_pdf(2026-07 전수 대조)가 있으면 그 문서를 우선 사용.
        # 뷰어가 표시하는 출처와 쪽수의 문서가 어긋나지 않게 하기 위함.
        label_from_source_pdf = False
        sp = (entry.get("source_pdf") or "").strip()
        sp_match = re.match(r"^(.*?\.pdf)", sp) if sp else None
        if sp_match:
            sp_doc = sp_match.group(1)
            if "해설서" in sp_doc:
                sp_doc = "[해설서]전기통신사업 회계분리기준 해설서_2026.04.pdf"
            sp_section = sp[sp_match.end():].strip()
            sp_section = re.sub(r"^[\s—\-]*수록[\s—\-]*", "", sp_section).strip(" —-()")
            label = sp_doc + (" (%s)" % sp_section if sp_section else "")
            label_from_source_pdf = True
        pdf_rec, doc_name, section, doc_status = resolve_pdf(label, entry["category"], entry["year"], pdf_files)
        expected_doc_name = doc_name
        resolved_via = "direct" if pdf_rec else None

        if not pdf_rec and doc_status == "document_missing":
            fallback_rec = fallback_pdf(entry["category"], pdf_files)
            if fallback_rec:
                pdf_rec = fallback_rec
                doc_status = "document_resolved_fallback"
                doc_name = fallback_rec["name"]
                section = (section + "; " if section else "") + "fallback: 원본 PDF 누락, 2026 해설서에서 페이지 매칭"
                resolved_via = "fallback_2026_explainer"

        page_match = None
        status = doc_status
        if pdf_rec:
            # source_pdf로 문서가 확정된 entry는 대체 후보를 쓰지 않는다
            # (다른 문서에서 점수가 더 높아도 표시 출처와 쪽수가 어긋나면 안 됨)
            alternates = [] if label_from_source_pdf else alternate_pdf_candidates(
                entry["category"], entry["year"], pdf_files
            )
            candidates = unique_pdf_records([pdf_rec] + alternates)
            best_rec = pdf_rec
            best_match = None
            for candidate in candidates:
                candidate_match = match_entry_against_pdf(entry, candidate, pages_cache)
                if confidence_rank(candidate_match) > confidence_rank(best_match):
                    best_match = candidate_match
                    best_rec = candidate
            pdf_rec = best_rec
            document_path = pdf_rec["relative_path"]
            doc_name = pdf_rec["name"] if best_rec is not None else doc_name
            page_match = best_match
            if page_match:
                status = "page_matched_%s" % page_match["confidence"]
                if page_match["confidence"] == "low":
                    low_confidence.append(entry["id"])
            else:
                status = "page_unmatched"
                unmatched.append(entry["id"])
        elif doc_status == "document_missing":
            document_path = None
            missing_documents[doc_name or label] += 1

        document_path = pdf_rec["relative_path"] if pdf_rec else None
        document_counts[doc_name or "(unknown)"] += 1
        status_counts[status] += 1
        resolved_via_counts[resolved_via or "unresolved"] += 1
        out_entries.append(
            {
                "id": entry["id"],
                "legacy_id": entry["legacy_id"],
                "category": entry["category"],
                "year": entry["year"],
                "title": entry["title"],
                "source_company": entry["source_company"],
                "source_category": entry["source_category"],
                "document": {
                    "label": label,
                    "expected_name": expected_doc_name,
                    "name": doc_name,
                    "section_hint": section,
                    "path": document_path,
                    "resolved_via": resolved_via,
                    "page_start": page_match["page_start"] if page_match else None,
                    "page_end": page_match["page_end"] if page_match else None,
                    "best_page": page_match["best_page"] if page_match else None,
                    "page_type": "pdf_physical_page" if page_match else None,
                    "match_confidence": page_match["confidence"] if page_match else None,
                    "match_score": page_match["score"] if page_match else None,
                    "page_candidates": page_match["candidates"] if page_match else [],
                    "status": status,
                },
                "source": {
                    "data_file": entry["source_file"],
                    "index_in_file": entry["index_in_file"],
                    "embedded_in_html_via": "data/*.js -> build_offline.py",
                },
                "text": {
                    "plain": entry["plain_text"],
                    "full": entry["full_text"],
                    "content": entry["content"],
                },
                "related_tags": entry["related_tags"],
            }
        )

    meta = {
        "version": "0.1",
        "generated_at": _dt.datetime.now().isoformat(timespec="seconds"),
        "description": "Source-first ledger for embedded telecom accounting knowledge entries.",
        "entry_count": len(out_entries),
        "page_numbering": "PDF physical page numbers, 1-based.",
        "status_counts": dict(status_counts),
    }
    payload = {"_meta": meta, "entries": out_entries}

    report = {
        "_meta": meta,
        "category_counts": dict(category_counts),
        "document_counts": dict(document_counts),
        "resolved_via_counts": dict(resolved_via_counts),
        "missing_documents": dict(missing_documents),
        "duplicate_legacy_ids": duplicate_ids,
        "low_confidence_entry_ids": low_confidence[:200],
        "unmatched_entry_ids": unmatched[:300],
        "pdf_files_seen": [os.path.relpath(rec["path"], ROOT) for rec in pdf_files],
    }

    with io.open(OUT_PATH, "w", encoding="utf-8") as fp:
        json.dump(payload, fp, ensure_ascii=False, indent=1)
    with io.open(REPORT_PATH, "w", encoding="utf-8") as fp:
        json.dump(report, fp, ensure_ascii=False, indent=1)

    print("entries:", len(out_entries))
    print("status:", dict(status_counts))
    print("missing documents:", len(missing_documents), "labels /", sum(missing_documents.values()), "entries")
    print("output:", OUT_PATH)
    print("report:", REPORT_PATH)


if __name__ == "__main__":
    build()
