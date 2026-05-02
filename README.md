# 北大路魯山人を軸に読む近代日本美食言説の越境史

> Steroid Research Suite を用いた一次資料横断調査の **実証実験 (proof-of-concept)** の一例.
> 着手日: 2026-05-02 (1日完走). 同 `~/steroid/research/` 配下の `great-depression/` `kimchi-japan/` と並列の位置付け.

A research project tracing the transformation of Rosanjin's gastronomic discourse 1930-1959, with triangulation from contemporary Japanese cookbooks (NDL), colonial Korean fishery records (NDL + kuksa), wartime food-control publications (NDL), Manchurian/Chinese cookbooks (NDL), and US press coverage (chronicling-america).

## 実証実験としての位置付け

通常の steroid suite の使い方は「研究テーマ → ツールで一次資料収集」 (順方向). 本プロジェクトはその **逆方向の実験**. 既に手元に cache されている aozora 全文 (1.7GB) から研究テーマを発掘するところから始めた. 北大路魯山人185編が「美食の越境」 という他では成立しにくい角度を支える単一作家コーパスとして抽出された.

実証された Steroid 利用パターン:

- **aozora cache の grep ベース close reading** (axis別タグ付け、二崖三峰の corpus shape 抽出)
- **ndl --json search / ndl ocr** (戦間期家庭料理書、戦時国民栄養書、1934公賣図録 PID 1118690 の発見)
- **kuksa 직원록자료の negative finding** (1907-08 韓国駐箚軍は標準DBに乗らないという発見も成果)
- **chronicling-america** (1944 Gila News-Courier 戦時収容所新聞、1954-02 Washington Star 駐米大使館特集、1957 sukiyaki ピーク3形態)
- **gallica の限界の確認** (cross-document 全文検索 CLI 不可 → 米国側 chronicling-america で間接補強)

最終成果物:
- 学術版: `drafts/synthesis_v3.md` (270行, 12セクション)
- 一般読者版 (新書化): `book/` (本文約 54,700字 + 典拠ノート約 7,300字, 12 commits)

## Thesis (revised after Phase 2 dating)

Rosanjin's 185 aozora-cached essays span two distinct "美食ナショナリズム" registers separated by an 11-year **food-discourse silence (1941-1951)** that — crucially — does NOT extend to his pottery writing. He processed the war and occupation through ceramics, not cuisine, then re-emerged with food essays in 1952 when he founded his own postwar magazine 「独歩」.

- **戦前 (1932-39, 星岡誌→朝日新聞)**: under the colonial extraction economy, his "Japan is materially blessed" doctrine assumes — but rarely acknowledges — peripheral inputs (朝鮮鯛, 満洲料理書).
- **戦後 (1952-59, 独歩・芸術新潮)**: after experiencing American/European industrial food directly in 1954, the doctrine reconfigures around the 「家畜食」 metaphor, attacking mass-prepared meals as livestock-feeding.

Both registers use the same "持ち味 = 自然" vocabulary, but:
- the named adversary shifts: 味の素 (1933) → カフェテリア食 (1954)
- references to wartime experience appear only **retrospectively** (C_wartime tags concentrate in 1952-54, never in 1937-45 itself)

Mapping that shift against contemporary food infrastructure — and showing why the silence was *food-specific*, not just topical avoidance — is the project's contribution.

## Five axes

| | Axis | Period | Anchor essays | External triangulation |
|---|---|---|---|---|
| A | 植民地朝鮮の食材抽出 | 1932 | 「明石鯛に優る朝鮮の鯛」 | NDL「朝鮮の水産業」(1927/31/33/36/40), 「朝鮮水産統計」(1937/40); kuksa 부산일보 (25 hits 鯛), 조선총독부관보 |
| B | 化学調味料と「和洋支那」三分法 | 1933 (戦後改訂?) | 「化学調味料」「日本料理の基礎観念」 | NDL 1920s-30s 料理書 in 「和洋支那」 frame (>20 titles confirmed) |
| C | 戦時の沈黙 | 1937-45 (4作のみ) | 不在そのもの | NDL「国民栄養を語る」(1941),「戦時国民栄養問題」(1944),「水産食糧新配給統制」(1943); 未probe: teikoku |
| D | 満洲・中華料理の内地流通 | 1933- | 「化学調味料」内の三分法言及など | NDL 1938「北京料理・西洋料理献立表」(新京中央飯店), 1940「冠珍酒楼食譜：支那料理」 |
| E | 欧米遭遇 | 1954 cluster | 「アメリカの牛豚」「欧米料理と日本」「フランス料理について」「ハワイの食用蛙」「デンマークのビール」「家畜食に甘んずる多くの人々」(1952) | chronicling-america: "sukiyaki" 1091 hits (peak 1957-63), "Japanese restaurant" 全期; 未probe: frus, dpla |

## Corpus shape (Phase 2 inferred dates applied)

The aozora `初出` field was empty for 117/185 works, but **95** of those carry an explicit「（昭和N年）」 paren marker at the end of the body. After running `infer_dates.py`, only 9 essays remain truly undated. `corpus/dated.tsv` is the enriched catalog with `inferred_year` and `dating_evidence` columns.

### Per-year output (1925-1960)

```
1927:  1 | #
1930:  5 | #####
1931: 17 | #################
1932: 17 | #################  ← 朝鮮鯛
1933: 23 | #######################  ← 化学調味料
1934: 16 | ################
1935: 23 | #######################
1936:  2 | ##                     ← FIRST CLIFF: 星岡茶寮解雇
1937:  0 |
1938: 12 | ############          ← 朝日新聞 interlude
1939:  4 | ####
1940:  1 | #
1941:  0 |   ┐
1942:  0 |   │
1943:  0 |   │  TOTAL SILENCE
1944:  0 |   │  (太平洋戦争 → 占領期再建)
1945:  0 |   │
1946:  1 | # │
1947:  4 | ####│
1948:  1 | # │
1949:  1 | # │
1950:  0 |   │
1951:  0 |   ┘
1952: 11 | ###########           ← 「独歩」創刊で爆発的復帰
1953: 17 | #################
1954: 13 | #############         ← 欧米巡遊
1955:  1 | #
1957:  1 | #
1958:  1 | #
1959:  3 | ###
1960:  1 | # (遺稿)
```

The shape is **two-cliff, three-peak**, not the simple "pre-war / silence / post-war" hypothesized initially:

1. **1936 cliff (23→2)**: institutional, not political — Rosanjin was forcibly ejected from 星岡茶寮, his publication venue. Two years before wartime censorship even started.
2. **1938-40 朝日新聞 interlude**: between the institutional and wartime silences, mainstream newspapers carried him until the Pacific War.
3. **1941-1951 absolute silence (11 years, mean ~0.6 essays/yr)**: this is the actual "silence", and it bleeds 6 years past the 1945 surrender into postwar reconstruction.
4. **1952 explosive revival (0→11)**: tied to the founding of his own postwar magazine 「独歩」.
5. **1954+ 欧米巡遊以後**: post-trip cluster.

### Period × axis (revised)

| period | A | B | C | D | E | F_pot | untagged | works |
|---|---|---|---|---|---|---|---|---|
| 1927-31 助走 | 2 | 1 | 0 | 4 | 5 | 10 | 6 | 23 |
| 1932-35 星岡黄金期 | 12 | 7 | 0 | 9 | 9 | 27 | 37 | 79 |
| 1936 第一崖 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 2 |
| 1938-40 朝日新聞 interlude | 3 | 2 | 0 | 2 | 1 | 3 | 7 | 17 |
| 1941-51 沈黙 | 1 | 0 | 0 | 0 | 0 | 5 | 1 | 7 |
| 1952-53 独歩爆発 | 2 | 2 | 2 | 1 | 3 | 10 | 14 | 28 |
| 1954-60 晩期 | 0 | 2 | 1 | 2 | 10 | 4 | 6 | 20 |
| 未詳 | 1 | 0 | 0 | 0 | 0 | 4 | 5 | 9 |

(Cell counts use multi-label tags so column totals exceed the works column. Counts must be regenerated from `dated.tsv` after rule changes.)

Notable patterns:
- **A_korea peaks at 1932-35 (12 essays)**: matches Rosanjin's 1928 朝鮮渡航 + 5-7 year gestation before writing about it
- **E_west concentrates in 1954-60 (10 essays)**: the 欧米巡遊 cluster
- **C_wartime tags appear ONLY postwar (2/2/1 in 1952/53/54+)**: he never wrote *about* the war during the war — only retrospectively. The original "戦時の沈黙" axis becomes "戦後の戦時回顧"
- **1941-51 沈黙の 7 essays は 5/7 が陶器 (F_pottery)**: 戦中-占領期に書かれた数少ない文章は食ではなく陶磁。これは食の沈黙の側面: 食について書けなかったが陶磁については書けた

## Data quirks worth flagging

1. **「化学調味料」(本文奥付 1933) に「ラジオ・テレビ」言及** — テレビ言及は1953以降のはず。aozora メタデータが原刊年、本文は戦後改訂版という典拠混在の可能性。`aozora cite 1403/59642` で底本確認が必要。
2. **NDL「味の素」表題検索 0件**: 味の素関係書をどう拾うかは未解決。代替検索語 (「グルタミン酸」「鈴木商店」「アヂノモト」「化学調味料」) を試す必要。
3. **NDL「朝鮮料理」0件 vs「朝鮮 水産」51件**: 当時の出版業界は朝鮮を料理文化ではなく「水産資源」として扱っていた、というメタ発見。これ自体が論点。

## Layout

```
~/steroid/research/rosanjin/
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
cd ~/steroid/research/rosanjin && python3 build_catalog.py
```

Reads from `~/.cache/aozora/text/001403/`. Re-tag rules live in `build_catalog.py` `AXES_CORE` and `tag_axes()`. Edit and re-run if a tag is too noisy.
