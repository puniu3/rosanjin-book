# 北大路魯山人を軸に読む近代日本美食言説の越境史

A research project tracing the transformation of Rosanjin's gastronomic discourse 1930-1959, with triangulation from contemporary Japanese cookbooks (NDL), colonial Korean fishery records (NDL + kuksa), wartime food-control publications (NDL), Manchurian/Chinese cookbooks (NDL), and US press coverage (chronicling-america).

## Thesis

Rosanjin's 185 aozora-cached essays span two distinct "美食ナショナリズム" registers separated by the wartime silence (1937-45):

- **戦前 (1932-39, 星岡誌)**: under the colonial extraction economy, his "Japan is materially blessed" doctrine assumes — but rarely acknowledges — peripheral inputs (朝鮮鯛, 満洲料理書).
- **戦後 (1947-59, 独歩・芸術新潮)**: after experiencing American/European industrial food directly in 1954, the doctrine reconfigures around the 「家畜食」 metaphor, attacking mass-prepared meals as livestock-feeding.

Both registers use the same "持ち味 = 自然" vocabulary, but the named adversary shifts: 味の素 (1933) → カフェテリア食 (1954). Mapping that shift against contemporary food infrastructure is the project's contribution.

## Five axes

| | Axis | Period | Anchor essays | External triangulation |
|---|---|---|---|---|
| A | 植民地朝鮮の食材抽出 | 1932 | 「明石鯛に優る朝鮮の鯛」 | NDL「朝鮮の水産業」(1927/31/33/36/40), 「朝鮮水産統計」(1937/40); kuksa 부산일보 (25 hits 鯛), 조선총독부관보 |
| B | 化学調味料と「和洋支那」三分法 | 1933 (戦後改訂?) | 「化学調味料」「日本料理の基礎観念」 | NDL 1920s-30s 料理書 in 「和洋支那」 frame (>20 titles confirmed) |
| C | 戦時の沈黙 | 1937-45 (4作のみ) | 不在そのもの | NDL「国民栄養を語る」(1941),「戦時国民栄養問題」(1944),「水産食糧新配給統制」(1943); 未probe: teikoku |
| D | 満洲・中華料理の内地流通 | 1933- | 「化学調味料」内の三分法言及など | NDL 1938「北京料理・西洋料理献立表」(新京中央飯店), 1940「冠珍酒楼食譜：支那料理」 |
| E | 欧米遭遇 | 1954 cluster | 「アメリカの牛豚」「欧米料理と日本」「フランス料理について」「ハワイの食用蛙」「デンマークのビール」「家畜食に甘んずる多くの人々」(1952) | chronicling-america: "sukiyaki" 1091 hits (peak 1957-63), "Japanese restaurant" 全期; 未probe: frus, dpla |

## Corpus shape

Period × axis cross-tab (works with axis tag in cell):

| period | A | B | C | D | E | F_pottery | untagged | total works |
|---|---|---|---|---|---|---|---|---|
| <1932 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 2 |
| 1932-36 星岡前期 | 5 | 5 | 0 | 5 | 6 | 4 | 23 | 38 |
| 1937-45 戦時 | 0 | 0 | 0 | 1 | 0 | 0 | 3 | 4 |
| 1947-53 復帰 | 1 | 0 | 1 | 0 | 2 | 1 | 10 | 15 |
| 1954+ 欧米巡遊 | 0 | 0 | 1 | 0 | 5 | 0 | 4 | 9 |
| 未詳 | 15 | 9 | 1 | 11 | 14 | 60 | 36 | 117 |

**The 1937-45 row of 4 works is the empirical core of the silence hypothesis.**

## Bottleneck: 117 undated essays

Over half of Rosanjin's aozora-cached works carry no `初出` year in the catalog. They will need to be dated by internal evidence:
- Magazine name mentions (星岡 ≤1936, 独歩 ≥1952, 芸術新潮 ≥1954)
- Vocabulary anchors (「ラジオ」 ≥1925, 「テレビ」 ≥1953, 「進駐軍」 ≥1945)
- Personal-historical references (1928 朝鮮渡航, 1954 欧米巡遊, 1936 星岡茶寮解雇)
- Cross-reference 図書カード via `aozora cite <ref>` for底本 publication info

A dating pass over the 117 works is itself a discrete sub-project (2-3 sessions).

## Data quirks worth flagging

1. **「化学調味料」(本文奥付 1933) に「ラジオ・テレビ」言及** — テレビ言及は1953以降のはず。aozora メタデータが原刊年、本文は戦後改訂版という典拠混在の可能性。`aozora cite 1403/59642` で底本確認が必要。
2. **NDL「味の素」表題検索 0件**: 味の素関係書をどう拾うかは未解決。代替検索語 (「グルタミン酸」「鈴木商店」「アヂノモト」「化学調味料」) を試す必要。
3. **NDL「朝鮮料理」0件 vs「朝鮮 水産」51件**: 当時の出版業界は朝鮮を料理文化ではなく「水産資源」として扱っていた、というメタ発見。これ自体が論点。

## Layout

```
~/research/rosanjin/
├── README.md              ← this file
├── build_catalog.py       ← regenerates catalog.tsv from aozora cache
├── corpus/
│   └── catalog.tsv        ← 185 rows, axis-tagged
├── triangulation/
│   ├── A_korea/           ← NDL fishery + kuksa pulls (TODO)
│   ├── B_chemical/        ← NDL cookbooks 1920-40 (TODO)
│   ├── C_wartime/         ← NDL wartime food publications (TODO)
│   ├── D_china/           ← NDL Manchurian/Beijing cookbooks (TODO)
│   └── E_west/            ← chronicling-america sukiyaki run (TODO)
├── notes/                 ← per-essay close reading (TODO)
└── drafts/                ← chapter drafts (TODO)
```

## Phase plan

**Phase 1 — Catalog (DONE)**: `build_catalog.py` produces `corpus/catalog.tsv` with axis tags and period buckets. Cross-tab confirms structural shape.

**Phase 2 — Dating pass**: resolve the 117 undated essays via internal evidence. Output: enrich `catalog.tsv` with an `inferred_year` column.

**Phase 3 — Per-axis close reading**: read each axis's essays carefully, build per-axis quote logs in `notes/`. Order: A → B → E → C → D (A and B are densest in citable concrete claims; E follows Rosanjin's 1954 trajectory; C is essentially negative-space; D is thinnest).

**Phase 4 — External triangulation**: pull and read the NDL / kuksa / chronicling-america sources for each axis. Output: `triangulation/<axis>/<source>.md` notes.

**Phase 5 — Drafting**: write per-axis chapters, then a synthesizing introduction. Final form: ~50,000-80,000 character monograph.

## Re-running the catalog

```sh
cd ~/research/rosanjin && python3 build_catalog.py
```

Reads from `~/.cache/aozora/text/001403/`. Re-tag rules live in `build_catalog.py` `AXES_CORE` and `tag_axes()`. Edit and re-run if a tag is too noisy.
