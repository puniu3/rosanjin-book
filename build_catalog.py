#!/usr/bin/env python3
"""Build a structured catalog of Rosanjin's 185 aozora works with first-pass axis tagging.

Output: corpus/catalog.tsv with columns:
    work_ref | title | year | source | length | tags | preview

Axis tags (multi-label, comma-separated):
    A_korea     植民地 (朝鮮/京城/釜山/馬山/台湾/満州/新京/内地/移住...)
    B_chemical  化学調味料・人工
    C_wartime   戦時・統制・配給 (1937-1946 cues)
    D_china     中国・支那・北京・上海
    E_west      欧米遭遇 (フランス/アメリカ/英国/パリ/NY...)
    F_pottery   陶磁・書道など食以外 (ノイズ識別用)
"""
import json
import re
import subprocess
from pathlib import Path

CACHE_TEXT = Path.home() / ".cache" / "aozora" / "text"
OUT = Path(__file__).parent / "corpus" / "catalog.tsv"

# Axis keyword patterns. Two-stage: must hit a "core" term, then optionally
# require a "context" term in the same essay so we don't pick up incidental
# pottery-context "朝鮮" when meaning 高麗青磁, etc.
#
# REQUIRE_CONTEXT axes: an essay only gets the tag if BOTH the core regex AND
# the context regex match somewhere in the body. The context regex is the food
# domain we actually care about.
FOOD_CTX = re.compile(
    r"料理|味|魚|刺身|鯛|鮎|鰻|河豚|蟹|鯖|鯵|鮪|寿司|蕎麦|肉|牛|豚|鶏|"
    r"野菜|大根|胡瓜|豆腐|出汁|だし|醤油|味噌|塩|砂糖|酢|酒|茶|食事|食材|"
    r"美味|食通|食道楽|食卓|献立|台所|調理|調味|割烹"
)

AXES_CORE = {
    "A_korea": re.compile(
        r"朝鮮|京城|釜山|馬山|順天|康津|玄海灘|内地人|植民地|台湾|満州|満洲|新京|奉天"
    ),
    # B: only the exact attack-targets, no fuzzy 人工.
    "B_chemical": re.compile(
        r"化学調味料|味の素|アヂノモト|アジノモト|グルタミン酸ソーダ|人造調味"
    ),
    # C: cues uniquely from wartime/occupation food economy. 戦争 alone too noisy.
    "C_wartime": re.compile(
        r"配給|食糧難|食糧不足|食糧統制|戦時|空襲|疎開|献納|報国会|決戦|大東亜|翼賛|国策"
    ),
    # D: keep narrow to food + Chinese place/cuisine words.
    "D_china": re.compile(
        r"中国料理|支那料理|北京|上海|南京|青島|中華料理|広東|四川"
    ),
    # E: travel/comparison words. exclude bare 西洋 because it is paired with 西洋料理 in
    # period cookbook discourse and floods.
    "E_west": re.compile(
        r"欧米|フランス|アメリカ|米国|英国|英吉利|ロンドン|パリ|ニューヨーク|シカゴ|"
        r"デンマーク|ドイツ|独逸|イタリヤ|イタリア|ハワイ|ヨーロッパ|欧州"
    ),
    # F: pottery / calligraphy noise filter (no context requirement; if the
    # essay is dominantly about pottery, we want to know).
    "F_pottery": re.compile(
        r"陶器|陶磁|焼物|磁器|書道|筆蹟|墨蹟|窯|備前|志野|乾山|九谷|織部|青磁"
    ),
}

# Axes that REQUIRE the food context regex to also match (otherwise drop).
REQUIRE_CONTEXT = {"A_korea", "D_china", "E_west"}


def aozora_search_rosanjin():
    """Get the 185-row catalog as JSON."""
    res = subprocess.run(
        ["aozora", "--json", "search", "--author", "北大路魯山人", "--limit", "500"],
        capture_output=True, text=True, check=True,
    )
    data = json.loads(res.stdout)
    if isinstance(data, list):
        return data
    return data.get("results", data.get("data", []))


def read_text(work_ref: str) -> str:
    """Read cached text. work_ref is like '1403/49952'."""
    person, work = work_ref.split("/")
    # work_ref already comes zero-padded ("001403/055105"); but be defensive
    p = CACHE_TEXT / person.zfill(6) / f"{work.zfill(6)}.txt"
    if p.exists():
        return p.read_text(encoding="utf-8")
    return ""


def extract_year(initial_pub: str, initial_year: str) -> str:
    if initial_year:
        return str(initial_year)
    if not initial_pub:
        return ""
    m = re.search(r"(1[89][0-9]{2}|20[0-9]{2})", str(initial_pub))
    return m.group(1) if m else ""


def extract_source(initial_pub: str) -> str:
    """Pull magazine/book name from things like '「星岡」1933（昭和8）年' → '星岡'."""
    if not initial_pub:
        return ""
    m = re.search(r"「([^」]+)」", initial_pub)
    return m.group(1) if m else ""


def tag_axes(text: str, title: str) -> list[str]:
    blob = title + "\n" + text
    has_food_ctx = bool(FOOD_CTX.search(blob))
    tags = []
    for name, pat in AXES_CORE.items():
        if not pat.search(blob):
            continue
        if name in REQUIRE_CONTEXT and not has_food_ctx:
            continue
        tags.append(name)
    # Suppress A_korea on pottery-dominant essays: if F_pottery hits AND
    # the food-keyword density is low (no specific dish/料理 word in title),
    # the 朝鮮 mention is almost certainly 高麗青磁 / 朝鮮陶器 context.
    if "A_korea" in tags and "F_pottery" in tags:
        # Title-level food signal
        if not re.search(r"魚|鯛|鮎|料理|味|食|肉", title):
            # Body-level: require BOTH a Korean place AND a fish/dish term in
            # close proximity (within 60 chars) to keep A_korea.
            korea_pat = re.compile(
                r"朝鮮|京城|釜山|馬山|順天|玄海灘|内地人(?!.{0,30}陶)"
            )
            food_pat = re.compile(r"鯛|鮎|魚|刺身|料理|味|食|肉|海産|漁")
            keep = False
            for m in korea_pat.finditer(blob):
                start = max(0, m.start() - 60)
                end = min(len(blob), m.end() + 60)
                if food_pat.search(blob[start:end]):
                    keep = True
                    break
            if not keep:
                tags.remove("A_korea")
    return tags


def main():
    rows = aozora_search_rosanjin()
    print(f"catalog rows: {len(rows)}")
    out_lines = ["\t".join([
        "work_ref", "title", "year", "source", "length", "tags", "preview"
    ])]
    counts = {k: 0 for k in AXES_CORE}
    no_tag = 0
    no_text = 0
    for r in rows:
        ref = r["work_ref"]
        title = r.get("title") or ""
        year = extract_year(r.get("initial_pub"), r.get("initial_year"))
        source = extract_source(r.get("initial_pub", ""))
        text = read_text(ref)
        if not text:
            no_text += 1
        tags = tag_axes(text, title)
        for t in tags:
            counts[t] += 1
        if not tags:
            no_tag += 1
        # Preview: first 120 chars, single line, strip whitespace
        preview = re.sub(r"\s+", " ", text[:200]).strip()[:120]
        out_lines.append("\t".join([
            ref, title, year, source, str(len(text)),
            ",".join(tags), preview
        ]))
    OUT.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")
    print(f"axis counts: {counts}")
    print(f"no_tag (food/general): {no_tag}")
    print(f"missing text: {no_text}")


if __name__ == "__main__":
    main()
