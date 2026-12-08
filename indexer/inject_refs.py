# -*- coding: utf-8 -*-
"""검수 완료된 연혁 연결 검수표(xlsx)를 읽어 data/*.js entry에 refs 필드를 주입한다.

입력: D:\\전기통신\\00.가이드라인\\연혁연결_검수표_2026-12.xlsx
  - '승인(O/X)' 칸이 O인 행만 반영
  - 연결 대상 = '연결 대상 ID' 또는 '대상 ID 직접 입력'(후자 우선)
주입 형식: entry 여는 중괄호 뒤 "refs": [{"to": ..., "label": ...}] 한 줄.
원문은 바이트 단위로 보존하며, 재실행하면 이전 주입분을 걷어내고 새로 주입한다(멱등).

Usage:
    python indexer/inject_refs.py [검수표경로] [--dry-run]
    python indexer/inject_refs.py --sure-only [--dry-run]
      (검수표 없이 refs_candidates.json에서 '제목 포함' 매칭만 반영)
"""
import json
import os
import re
import sys

from openpyxl import load_workbook

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
DEFAULT_XLSX = os.path.join(os.path.dirname(ROOT), "연혁연결_검수표_2026-12.xlsx")

REFS_RE = re.compile(r'\n[ ]{8}"refs": \[[^\n]*\],')
PHRASE_RE = re.compile(r"^'(\d{2})\s*(질의회신|자문단|전문위|일원화)")


def load_data_arrays():
    files = {}
    for fname in sorted(f for f in os.listdir(DATA_DIR) if f.endswith(".js")):
        text = open(os.path.join(DATA_DIR, fname), encoding="utf-8").read()
        if "registerData" not in text:
            continue
        files[fname] = text
    return files


def entry_spans(inner):
    decoder = json.JSONDecoder()
    spans = []
    pos = inner.index("[") + 1
    n = len(inner)
    while pos < n:
        while pos < n and inner[pos] in " \t\r\n,":
            pos += 1
        if pos >= n or inner[pos] == "]":
            break
        _obj, end = decoder.raw_decode(inner, pos)
        spans.append((pos, end))
        pos = end
    return spans


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry_run = "--dry-run" in sys.argv
    sure_only = "--sure-only" in sys.argv
    xlsx_path = args[0] if args else DEFAULT_XLSX

    files = load_data_arrays()

    # 전체 entry 제목 색인 (라벨 생성용)
    title_by_id = {}
    for fname, text in files.items():
        arr = json.loads(text[text.index("["):text.rindex("]") + 1])
        for e in arr:
            if e.get("id"):
                title_by_id.setdefault(e["id"], str(e.get("title") or ""))

    targets = {}  # (src_file, src_idx) -> [ {to, label}, ... ]
    bad_ids = []

    if sure_only:
        cand_path = os.path.join(ROOT, "indexer", "refs_candidates.json")
        rows = json.load(open(cand_path, encoding="utf-8"))["rows"]
        for r in rows:
            if not r.get("to") or not str(r.get("method", "")).startswith("제목"):
                continue
            if r["to"] not in title_by_id:
                bad_ids.append((r.get("src_id"), r["to"]))
                continue
            if r["to"] == r.get("src_id"):
                continue
            lst = targets.setdefault((r["src_file"], int(r["src_idx"])), [])
            if all(x["to"] != r["to"] for x in lst):
                lst.append({"to": r["to"], "label": r["label"]})
        inject(files, targets, bad_ids, dry_run)
        return

    wb = load_workbook(xlsx_path, data_only=True)
    for ws in wb.worksheets:
        head = [c.value for c in ws[1]]
        if "승인(O/X)" not in head:
            continue
        col = {h: i for i, h in enumerate(head)}
        for row in ws.iter_rows(min_row=2, values_only=True):
            approve = str(row[col["승인(O/X)"]] or "").strip().upper()
            if approve != "O":
                continue
            to = str(row[col["대상 ID 직접 입력"]] or "").strip() or str(row[col["연결 대상 ID"]] or "").strip()
            if not to:
                continue
            if to not in title_by_id:
                bad_ids.append((row[col["원문 ID"]], to))
                continue
            src_file = str(row[col["src_file"]]).strip()
            src_idx = int(row[col["src_idx"]])
            src_id = str(row[col["원문 ID"]] or "").strip()
            if to == src_id:
                continue
            phrase = str(row[col["참조 문구"]] or "")
            m = PHRASE_RE.match(phrase)
            prefix = "'%s %s" % (m.group(1), m.group(2)) if m else "관련 선례"
            t = title_by_id[to]
            short = t if len(t) <= 30 else t[:29] + "…"
            ref = {"to": to, "label": "%s(%s)" % (prefix, short)}
            lst = targets.setdefault((src_file, src_idx), [])
            if all(r["to"] != to for r in lst):
                lst.append(ref)

    inject(files, targets, bad_ids, dry_run)


def inject(files, targets, bad_ids, dry_run):
    if bad_ids:
        print("!! 존재하지 않는 대상 ID %d건 (반영 제외):" % len(bad_ids))
        for s, t in bad_ids[:10]:
            print("   ", s, "->", t)

    by_file = {}
    for (fname, idx), refs in targets.items():
        by_file.setdefault(fname, {})[idx] = refs

    total = 0
    for fname in sorted(by_file):
        text = files.get(fname)
        if text is None:
            print("!! 데이터 파일 없음:", fname)
            continue
        path = os.path.join(DATA_DIR, fname)
        i0, i1 = text.index("["), text.rindex("]")
        prefix_t, inner, suffix_t = text[:i0], text[i0:i1 + 1], text[i1 + 1:]
        old_arr = json.loads(inner)
        inner = REFS_RE.sub("", inner)
        spans = entry_spans(inner)
        if len(spans) != len(old_arr):
            raise RuntimeError("span 수 불일치: %s" % fname)
        inserts = []
        for idx, (start, _end) in enumerate(spans):
            if idx not in by_file[fname]:
                continue
            refs_json = json.dumps(by_file[fname][idx], ensure_ascii=False)
            inserts.append((start + 1, '\n        "refs": %s,' % refs_json))
        if not inserts:
            continue
        total += len(inserts)
        if dry_run:
            continue
        for offset, add in sorted(inserts, reverse=True):
            inner = inner[:offset] + add + inner[offset:]
        new_arr = json.loads(inner)
        for idx, (old, new) in enumerate(zip(old_arr, new_arr)):
            o = {k: v for k, v in old.items() if k != "refs"}
            n = {k: v for k, v in new.items() if k != "refs"}
            if o != n:
                raise RuntimeError("내용 변화 감지: %s #%d" % (fname, idx))
        open(path, "w", encoding="utf-8", newline="").write(prefix_t + inner + suffix_t)

    mode = "(dry-run) " if dry_run else ""
    print("%srefs 주입 entry %d건 / 연결 %d개" % (mode, total, sum(len(v) for v in targets.values())))


if __name__ == "__main__":
    main()
