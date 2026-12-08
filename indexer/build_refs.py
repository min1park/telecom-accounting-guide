# -*- coding: utf-8 -*-
"""선례 연혁 연결(refs) 후보 생성기.

본문의 "'16회계연도 질의회신 결과(제목)" 식 참고 문구를 찾아
해당 연도·분류의 기존 entry와 제목으로 매칭한 연결 후보를 만든다.

출력:
  indexer/refs_candidates.json  — 주입기(inject_refs.py)의 입력
  (검수표 xlsx는 별도 스크립트/세션에서 이 json으로 만든다)

본문 텍스트는 건드리지 않는다. 실제 데이터 반영은 검수를 거쳐
inject_refs.py가 수행한다.
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
OUT_PATH = os.path.join(ROOT, "indexer", "refs_candidates.json")

REF = re.compile(
    r"['‘’]?(\d{2}|\d{4})\s*회계연도\s*"
    r"(질의\s*회신|자문단\s*회의\s*결과|자문단|회계처리\s*일원화\s*방안|회계전문위원회|전문위)"
    r"[^(\n]{0,12}"
    r"(?:\((\d{1,2})?\.?\s*([^)]{2,60})\))?"
)
CAT_MAP = {
    "질의": ("질의 회신", "질의회신"),
    "자문단": ("회계전문위원회 회의 결과", "자문단"),
    "회계전문": ("회계전문위원회 회의 결과", "전문위"),
    "전문위": ("회계전문위원회 회의 결과", "전문위"),
    "일원화": ("회계처리 일원화 방안", "일원화"),
}


def content_str(it):
    c = it.get("content")
    if isinstance(c, dict):
        return " ".join(str(v) for v in c.values())
    return str(c or "")


def norm(s):
    return re.sub(r"[^\w가-힣]", "", str(s or "")).lower()


def load_entries():
    out = []
    for fname in sorted(f for f in os.listdir(DATA_DIR) if f.endswith(".js")):
        text = open(os.path.join(DATA_DIR, fname), encoding="utf-8").read()
        if "registerData" not in text:
            continue
        arr = json.loads(text[text.index("["):text.rindex("]") + 1])
        for idx, e in enumerate(arr):
            e["_file"] = fname
            e["_idx"] = idx
            out.append(e)
    return out


def main():
    entries = load_entries()
    by_year_cat = {}
    for it in entries:
        by_year_cat.setdefault((str(it.get("year")), it.get("category")), []).append(it)

    rows = []
    seen = set()  # (src_file, src_idx, to_id) 중복 제거
    for it in entries:
        cs = content_str(it)
        for (yy, cat_raw, num, title) in REF.findall(cs):
            year = ("20" + yy) if len(yy) == 2 else yy
            mapped = next((v for k, v in CAT_MAP.items() if k in cat_raw.replace(" ", "")), None)
            if not mapped:
                continue
            cat, cat_short = mapped
            phrase = "'%s %s%s" % (yy[-2:], cat_short, "(%s)" % title if title else "")
            base = {
                "src_file": it["_file"],
                "src_idx": it["_idx"],
                "src_id": it.get("id") or "",
                "src_year": str(it.get("year")),
                "src_title": it.get("title") or "",
                "ref_year": year,
                "ref_cat": cat,
                "ref_num": num or "",
                "ref_title": title or "",
                "phrase": phrase,
            }
            cands = by_year_cat.get((year, cat), [])
            hit = None
            method = ""
            nt = norm(title)
            if nt:
                for c in cands:
                    nc = norm(c.get("title"))
                    if nc and (nt in nc or nc in nt):
                        hit = c
                        method = "제목 포함"
                        break
                if not hit:
                    toks = set(re.findall(r"[가-힣a-z0-9]{2,}", title.lower()))
                    best, bestsc = None, 0
                    for c in cands:
                        ct = str(c.get("title", "")).lower()
                        sc = sum(1 for t in toks if t in ct)
                        if sc > bestsc:
                            best, bestsc = c, sc
                    if toks and bestsc / len(toks) >= 0.6:
                        hit = best
                        method = "토큰 %d/%d" % (bestsc, len(toks))
            if hit is not None and (not hit.get("id") or hit is it or hit.get("id") == it.get("id")):
                hit = None  # 자기 자신이거나 대상에 id가 없으면 연결 불가
            key = (it["_file"], it["_idx"], hit.get("id") if hit else ("?" + phrase))
            if key in seen:
                continue
            seen.add(key)
            label = "'%s %s" % (yy[-2:], cat_short)
            to_title = str(hit.get("title")) if hit else ""
            if hit:
                short = to_title if len(to_title) <= 30 else to_title[:29] + "…"
                label += "(%s)" % short
            rows.append(dict(base, to=hit.get("id") if hit else "", to_title=to_title,
                             method=method if hit else "미연결", label=label,
                             approve="O" if hit else ""))

    auto = sum(1 for r in rows if r["to"])
    fail = len(rows) - auto
    json.dump({"rows": rows}, open(OUT_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("참조 표현 %d개: 자동 연결 %d / 미연결 %d" % (len(rows), auto, fail))
    print("출력:", OUT_PATH)


if __name__ == "__main__":
    main()
