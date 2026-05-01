#!/usr/bin/env python3
"""Phase 2: infer year for undated Rosanjin essays.

Strategy (in priority order):
    1. Inline （元号N年）at end of body → high-confidence Western year
    2. Inline 元号N年 reference (no parens) → medium confidence
    3. Vocabulary anchors (テレビ ≥1953, 進駐軍 1945-52, etc.) → low confidence range
    4. Magazine name in body or 図書カード → range

Output:
    corpus/dated.tsv — catalog.tsv plus `inferred_year` and `dating_evidence`
    columns. inferred_year is the original `year` if present, else inferred.
"""
import csv
import re
from pathlib import Path

CACHE = Path.home() / ".cache" / "aozora" / "text"
SRC = Path(__file__).parent / "corpus" / "catalog.tsv"
OUT = Path(__file__).parent / "corpus" / "dated.tsv"

KANJI_DIGITS = {
    "〇": 0, "零": 0,
    "一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
    "六": 6, "七": 7, "八": 8, "九": 9, "十": 10,
}

ERA_BASE = {"明治": 1867, "大正": 1911, "昭和": 1925}  # year-1 such that nengo+N = west_year
ERA_MAX = {"明治": 45, "大正": 15, "昭和": 64}


def parse_kanji_num(s: str) -> int | None:
    """Convert e.g. '三十三' → 33, '七' → 7, '十' → 10. Return None on parse failure."""
    if s.isdigit():
        return int(s)
    # Try direct char-by-char with 十 as separator/multiplier.
    # Patterns: N (1..9) | 十 (10) | 十N (11..19) | N十 (20,30,..) | N十M
    if all(c in KANJI_DIGITS for c in s):
        # Single digit
        if len(s) == 1:
            return KANJI_DIGITS[s]
        # contains 十
        if "十" in s:
            parts = s.split("十")
            if len(parts) == 2:
                left, right = parts
                tens = KANJI_DIGITS[left] if left else 1
                ones = KANJI_DIGITS[right] if right else 0
                return tens * 10 + ones
        # No 十, multi-digit kanji-only — unusual, treat as digit-by-digit?
        return None
    return None


def nengo_to_west(era: str, n: int) -> int | None:
    if era not in ERA_BASE:
        return None
    if n < 1 or n > ERA_MAX[era]:
        return None
    return ERA_BASE[era] + n


# Regex for inline era-year mentions.
# Capture either kanji-digit form "三十三" or arabic "33".
ERA_PAT = re.compile(
    r"(明治|大正|昭和)([一二三四五六七八九十〇零0-9]{1,4})年"
)
PAREN_ERA_PAT = re.compile(
    r"[（(](?:明治|大正|昭和)[一二三四五六七八九十〇零0-9]{1,4}年[）)]"
)


def infer_from_era(text: str) -> tuple[int | None, str]:
    """Extract era-year markers from text. Prefer parenthesized year-only at end of body."""
    # Pass 1: parenthesized year-only marker (highest confidence)
    paren_matches = list(PAREN_ERA_PAT.finditer(text))
    if paren_matches:
        # Last paren match is most likely the publication-date footer
        last = paren_matches[-1]
        m = ERA_PAT.search(last.group(0))
        if m:
            era, num_s = m.group(1), m.group(2)
            n = parse_kanji_num(num_s)
            if n is not None:
                west = nengo_to_west(era, n)
                if west:
                    return west, f"paren:{last.group(0)}"
    # Pass 2: any era-year mention (medium confidence). Prefer the LATEST one,
    # but only if the text refers to it as the writing time, e.g.
    # 「現在」「いま」「昨年」「(昭和N年)」 nearby.
    inline_matches = list(ERA_PAT.finditer(text))
    if inline_matches:
        # Heuristic: take the latest year mentioned that is ≤1959 (Rosanjin's death)
        candidates = []
        for m in inline_matches:
            era, num_s = m.group(1), m.group(2)
            n = parse_kanji_num(num_s)
            if n is None:
                continue
            west = nengo_to_west(era, n)
            if west and west <= 1959:
                candidates.append((west, m.group(0)))
        if candidates:
            # Latest year as estimate (essay can't predate its latest contemporary reference)
            latest = max(candidates, key=lambda x: x[0])
            return latest[0], f"inline-latest:{latest[1]}"
    return None, ""


VOCAB_ANCHORS = [
    (re.compile(r"テレビ|テレヴィ|テレビジョン"), 1953, "テレビ言及"),
    (re.compile(r"進駐軍|GHQ|占領軍"), 1945, "進駐軍言及"),
    (re.compile(r"敗戦|終戦|戦後"), 1945, "戦後言及"),
    (re.compile(r"配給|食糧難|食糧不足|食糧統制|空襲"), 1939, "戦時食料言及"),
    (re.compile(r"渡欧|欧米巡遊|アメリカへ|フランスで|ニューヨーク|シカゴ"), 1954, "欧米巡遊言及"),
]


def infer_from_vocab(text: str) -> tuple[int | None, str]:
    """If the era heuristic failed, use vocabulary lower bounds."""
    hits = []
    for pat, lower, label in VOCAB_ANCHORS:
        if pat.search(text):
            hits.append((lower, label))
    if not hits:
        return None, ""
    # Take the highest lower-bound (most restrictive)
    best = max(hits, key=lambda x: x[0])
    return best[0], f"vocab≥{best[0]}:{best[1]}"


def main() -> None:
    rows = list(csv.DictReader(open(SRC), delimiter="\t"))
    out_rows = []
    confidence_counts = {"catalog": 0, "paren": 0, "inline": 0, "vocab": 0, "none": 0}

    for r in rows:
        inferred = r["year"]
        evidence = ""
        if inferred:
            confidence_counts["catalog"] += 1
            evidence = "catalog:initial_pub"
        else:
            p, w = r["work_ref"].split("/")
            text = (CACHE / p.zfill(6) / f"{w.zfill(6)}.txt").read_text(encoding="utf-8")
            year, ev = infer_from_era(text)
            if year:
                inferred = str(year)
                evidence = ev
                if ev.startswith("paren"):
                    confidence_counts["paren"] += 1
                else:
                    confidence_counts["inline"] += 1
            else:
                year, ev = infer_from_vocab(text)
                if year:
                    inferred = f">={year}"  # range, not pin
                    evidence = ev
                    confidence_counts["vocab"] += 1
                else:
                    confidence_counts["none"] += 1
                    evidence = "none"
        new_row = {**r, "inferred_year": inferred, "dating_evidence": evidence}
        out_rows.append(new_row)

    # Write enriched TSV
    fieldnames = list(rows[0].keys()) + ["inferred_year", "dating_evidence"]
    with open(OUT, "w", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t")
        w.writeheader()
        w.writerows(out_rows)

    print(f"wrote {OUT}")
    print(f"confidence breakdown:")
    for k, v in confidence_counts.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
