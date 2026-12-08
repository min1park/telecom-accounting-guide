# -*- coding: utf-8 -*-
"""data/*.js entry에 source_page(원본 PDF 물리 쪽 번호)를 주입한다.

입력: indexer/source_knowledge.json (build_source_knowledge.py 산출물)
반영 기준:
  - match_confidence == "high" 만 반영 (중·하 신뢰도는 반영하지 않음)
  - 매칭된 문서가 entry의 표시 출처(source_pdf 라벨)와 같은 문서일 때만 반영
    (다른 문서에서 찾은 쪽수를 표시 출처 옆에 붙이면 안 됨)
기존 본문은 바이트 단위로 보존한다: entry 객체의 여는 중괄호 바로 뒤에
"source_page" 한 줄만 끼워 넣는 방식이라 다른 줄의 diff가 생기지 않는다.
재실행하면 이전 주입분을 걷어내고 새로 주입한다(멱등).

Usage:
    python indexer/inject_source_pages.py           # 주입
    python indexer/inject_source_pages.py --dry-run # 건수만 확인
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
SK_PATH = os.path.join(ROOT, "indexer", "source_knowledge.json")

INJECT_RE = re.compile(r'\n[ ]{8}"source_page(?:_end)?": \d+,')


def doc_key(name):
    """PDF 파일명/출처 라벨을 문서 대응 키로 정규화."""
    n = name or ""
    if "해설서" in n:
        return "해설서"
    if "고시" in n or "제2025-23호" in n:
        return "고시"
    ver = re.search(r"(20\d{2}\.\d{2})", n)
    if "가이드라인" in n or "참고자료" in n:
        return "가이드_" + (ver.group(1) if ver else "?")
    if "설명자료" in n or "FY2024" in n:
        return "FY2024설명"
    if "3차" in n and "회계전문위" in n:
        return "2025전문위3차"
    if "4차" in n and "회계전문위" in n:
        return "2025전문위4차"
    if "배부기준수" in n and "MVNO" in n:
        return "MVNO배부기준수"
    return "기타:" + n[:30]


def best_cluster(doc):
    """후보 쪽들 중 best_page를 포함한 연속 구간만 취한다.
    멀리 떨어진 잡음 쪽이 섞여 범위가 수백 쪽으로 벌어지는 것을 막는다."""
    best = doc.get("best_page") or doc.get("page_start")
    pages = {c.get("page") for c in (doc.get("page_candidates") or []) if c.get("page")}
    pages.add(best)
    lo = best
    while (lo - 1) in pages:
        lo -= 1
    hi = best
    while (hi + 1) in pages:
        hi += 1
    return lo, hi


def collect_targets():
    sk = json.load(open(SK_PATH, encoding="utf-8"))
    targets = {}  # (data_file, index_in_file) -> (page_start, page_end)
    skipped_mismatch = 0
    for e in sk["entries"]:
        doc = e.get("document") or {}
        if doc.get("match_confidence") != "high" or not doc.get("page_start"):
            continue
        matched_name = os.path.basename(doc.get("path") or "")
        label = e.get("source_pdf") or doc.get("label") or ""
        if doc_key(matched_name) != doc_key(label):
            skipped_mismatch += 1
            continue
        key = (e["source"]["data_file"], e["source"]["index_in_file"])
        targets[key] = best_cluster(doc)
    return targets, skipped_mismatch


def entry_spans(inner):
    """배열 JSON 문자열에서 각 원소 객체의 (시작, 끝) 오프셋 목록."""
    decoder = json.JSONDecoder()
    spans = []
    pos = inner.index("[") + 1
    n = len(inner)
    while pos < n:
        while pos < n and inner[pos] in " \t\r\n,":
            pos += 1
        if pos >= n or inner[pos] == "]":
            break
        obj, end = decoder.raw_decode(inner, pos)
        spans.append((pos, end))
        pos = end
    return spans


def strip_keys(obj):
    return {k: v for k, v in obj.items() if k not in ("source_page", "source_page_end")}


def process_file(path, file_targets, dry_run):
    text = open(path, encoding="utf-8").read()
    i0, i1 = text.index("["), text.rindex("]")
    prefix, inner, suffix = text[:i0], text[i0:i1 + 1], text[i1 + 1:]

    old_arr = json.loads(inner)
    inner = INJECT_RE.sub("", inner)  # 이전 주입분 제거(멱등)
    assert json.loads(inner) is not None

    spans = entry_spans(inner)
    if len(spans) != len(old_arr):
        raise RuntimeError("span 수 불일치: %s" % path)

    inserts = []  # (offset, text)
    for idx, (start, _end) in enumerate(spans):
        if idx not in file_targets:
            continue
        p0, p1 = file_targets[idx]
        add = '\n        "source_page": %d,' % p0
        if p1 and p1 != p0:
            add += '\n        "source_page_end": %d,' % p1
        inserts.append((start + 1, add))

    if not inserts:
        return 0
    if dry_run:
        return len(inserts)

    for offset, add in sorted(inserts, reverse=True):
        inner = inner[:offset] + add + inner[offset:]

    # 검증: 추가 필드 외에 내용 변화가 없어야 한다
    new_arr = json.loads(inner)
    if len(new_arr) != len(old_arr):
        raise RuntimeError("entry 수 변화: %s" % path)
    for idx, (old, new) in enumerate(zip(old_arr, new_arr)):
        if strip_keys(new) != strip_keys(old):
            raise RuntimeError("내용 변화 감지: %s #%d" % (path, idx))
        if idx in file_targets:
            if new.get("source_page") != file_targets[idx][0]:
                raise RuntimeError("쪽수 주입 실패: %s #%d" % (path, idx))

    open(path, "w", encoding="utf-8", newline="").write(prefix + inner + suffix)
    return len(inserts)


def main():
    dry_run = "--dry-run" in sys.argv
    targets, skipped_mismatch = collect_targets()
    by_file = {}
    for (fname, idx), pages in targets.items():
        by_file.setdefault(fname, {})[idx] = pages

    total = 0
    for fname in sorted(by_file):
        path = os.path.join(DATA_DIR, fname)
        if not os.path.exists(path):
            print("!! 데이터 파일 없음:", fname)
            continue
        count = process_file(path, by_file[fname], dry_run)
        total += count
    mode = "(dry-run) " if dry_run else ""
    print("%s주입 %d건 / 문서 불일치 제외 %d건 / 대상 파일 %d개" % (mode, total, skipped_mismatch, len(by_file)))


if __name__ == "__main__":
    main()
