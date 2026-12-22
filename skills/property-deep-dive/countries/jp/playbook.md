# 日本 / Japan 🇯🇵 — Property Due-Diligence Playbook

ISO2: `jp`. Status: ✅ Fully populated (researched 2026-05).

## Country profile

- **郵便番号 (postcode)**: 7 digits in `〒NNN-NNNN` format (e.g., `〒100-0001` for 千代田区千代田 / Imperial Palace; `〒150-0002` for 渋谷区渋谷)
  - First 3 digits: 都道府県 + 市区町村 cluster
  - Last 4: chōme / banchi cluster
- **Admin levels**: 47 都道府県 (todōfuken — 1 都 Tokyo, 1 道 Hokkaidō, 2 府 Ōsaka/Kyōto, 43 県 ken) → 市町村 (shi/chō/son — cities, towns, villages); 23 特別区 (tokubetsu-ku — special wards) within Tokyo metro; 政令指定都市 (designated cities, e.g., Yokohama, Ōsaka, Nagoya) have ku sub-divisions
- **Currency**: JPY (¥). 1 EUR ≈ 165–175 JPY (variable Q1 2026)
- **Languages**: Japanese (de facto official; no statutory designation)
- **Cadastre**: **法務局 (Hōmukyoku — Legal Affairs Bureau)** maintains 不動産登記簿 (real-estate register); online query via **登記情報提供サービス** (paid, ~¥332/extract) and **登記・供託オンライン申請システム** for application
  - Ministry of Justice operates 法務局; municipalities maintain 固定資産課税台帳 (fixed-asset tax ledger) separately
- **Identifier**: 不動産番号 (13-digit real estate number) + 所在 (location) + 地番/家屋番号 (parcel/building number); 公図 (kōzu — cadastral map) and 地積測量図 (chiseki sokuryō-zu — survey diagram)
- **Title concept**: 所有権 (shoyūken — freehold) vs 借地権 (shakuchiken — leasehold) — confirm before any offer. Foreign owners can hold freehold with no nationality restriction. Since 2026-10-05 every ownership 保存 / 移転 registration must declare the new owner's 国籍等 with official evidence (住民票 copy, passport or residence card; owners living abroad included) — data capture held by the registry, not shown on the public register, not an approval gate (不動産登記規則 as amended by 令和8年法務省令第23号; 2026 data, source [MOJ 通達 法務省民二第872号](https://www.moj.go.jp/content/001470076.pdf)).
- **Recent reforms**:
  - **重要土地等調査法 2021** (Act No. 84 of 2021) — restricts land use within ~1 km of defense facilities, US bases, border islands. Enacted 2021-06-23; fully effective 2022-09-20. A 2026 amendment (令和8年法律第96号, promulgated 2026-12-18, not yet in force) adds prior-permit zones, see `--risks`. ([source](https://www.cao.go.jp/tochi-chosa/), [衆議院 議案審議経過](https://www.shugiin.go.jp/internet/itdb_gian.nsf/html/gian/keika/1DE36CA.htm))
  - **民法・不動産登記法改正 (Act 24/2021, 不動産登記法)** — **two limbs, phased**: (a) **inheritance registration mandatory since 2024-04-01** — within **3 years of knowing of the acquisition**, penalty **up to ¥100,000** (10万円以下の過料, 不登法164① — **not** ¥50,000); pre-2024 inheritances backstop **2027-03-31**. (b) **address-change registration IN FORCE only since 2026-04-01** (not 2024) — within **2 years of the change**, penalty **up to ¥50,000** (不登法164②); pre-2026 changes backstop **2028-03-31**. Aimed at solving 所有者不明土地 (unidentified-owner land, ~23 % of all JP land per gov't survey); both limbs are foreign-heir traps. ([法務省](https://www.moj.go.jp/MINJI/minji05_00599.html), 2026-08-07 verified · [MOJ 2024 reform overview](https://www.moj.go.jp/MINJI/minji05_00343.html))
  - **空家等対策特別措置法改正 2023** (effective 2023-12) — new category 管理不全空家 (mismanaged vacant home); removal of the fixed-asset tax residential-land special exemption (住宅用地特例) once the municipality issues a 勧告 (recommendation, after unheeded 指導). ([MLIT source](https://www.mlit.go.jp/jutakukentiku/house/jutakukentiku_house_tk3_000138.html))
  - **住宅宿泊事業法 2018** (Minpaku Law, effective 2018-06-15) — short-term rental national framework, 180 nights/year cap (Act not amended). Since a joint MHLW / MLIT / 観光庁 technical advice of 2026-07-15 (not legally binding), a prefectural, health-centre-city or Tokyo-ward 条例 under art.18 may set a zero-day rule for new filings, so the 180 nights is a ceiling, not an entitlement ([観光庁 報道発表 2026-07-15](https://www.mlit.go.jp/kankocho/news06_00067.html)).

## Section: `--price`

### Primary sources

- **国土交通省 不動産価格指数 (MLIT Real Estate Price Index)** — monthly composite index, residential land + condominium + commercial separate series
  - Portal: `https://www.mlit.go.jp/totikensangyo/totikensangyo_tk5_000085.html`
  - English summary: `https://www.mlit.go.jp/en/totikensangyo/totikensangyo_fr5_000014.html`
  - Latest cited series: residential composite (住宅総合, 原系列, 2010 avg = 100) 151.3 in Apr 2026 vs 143.9 in Apr 2025 = +5.1 % YoY (computed: 151.3 ÷ 143.9 − 1 = 5.14 %); condominiums (マンション（区分所有）, 原系列) 237.1 vs 214.2 = +10.7 % YoY (computed: 237.1 ÷ 214.2 − 1 = 10.69 %). Preliminary figures, revised for 3 months; released 30 Nov 2026 after a publication delay, with May 2026 onward due in early Dec 2026 (2026 data, source [MLIT 不動産価格指数 令和8年4月分](https://www.mlit.go.jp/totikensangyo/content/002048358.pdf))
- **国土交通省 不動産情報ライブラリ (Real Estate Information Library)** — actual recorded transaction prices, surveyed from real transaction parties (NOT listings or estimates); replaced the 土地総合情報システム, which MLIT abolished at the end of March 2024, and carries ~5.76M cumulative transaction records as at 31 Mar 2026 (2026 data, source [MLIT 不動産取引価格情報提供制度](https://www.mlit.go.jp/totikensangyo/totikensangyo_tk5_000069.html); 2026-12-01 verified)
  - Portal: `https://www.reinfolib.mlit.go.jp/realEstatePrices`
  - ⚠️ **No dedicated English site** — MLIT retired the English land-price service at the end of March 2024 and published no English replacement URL; the library's own in-page language control is the only English route (2026-09-18 verified)
  - Update cadence: quarterly with 3–6 month lag
- **公示地価 (kōji chika — Public Land Price)** — annual, MLIT, 1 January reference, published late March; ~26,000 standard sites (基準地)
  - Portal: `https://www.reinfolib.mlit.go.jp/landPrices`
- **路線価 (rosenka — Route Land Value)** — annual, **国税庁 (NTA — National Tax Agency)**, used for inheritance + gift tax base
  - Portal: `https://www.rosenka.nta.go.jp/`
  - Note: NTA sets 路線価 at about 80 % of a value based on 地価公示価格等, valued at 1 January (2026 data, source [NTA 令和8年分の路線価等について](https://www.nta.go.jp/information/release/kokuzeicho/2026/rosenka/index.htm))
- **REINS (不動産流通標準情報システム)** — closed agent-only system; agents must register listings (per 宅地建物取引業法). Buyer-side agents pull comps here. Public sees only aggregated REINS Market Information at `http://www.reins.or.jp/`.

### Listing platforms (consumer-facing)

- **SUUMO** — `https://suumo.jp/` — Recruit-owned, largest by inventory; URL pattern `https://suumo.jp/jj/bukken/ichiran/JJ010FJ001/?ar=030&bs=010&ta=13&jspIdFlg=patternShikugun&sc=13104` (ar=region, ta=todōfuken code, sc=ward code)
- **at home / アットホーム** — `https://www.athome.co.jp/`
- **HOME'S / LIFULL HOME'S** — `https://www.homes.co.jp/`
- **Yahoo!不動産** — `https://realestate.yahoo.co.jp/`
- **GaijinPot Apartments** + **Real Estate Japan / RealEstate.co.jp** — English-language, foreigner-friendly: `https://apartments.gaijinpot.com/en/rent` ❌ DEPRECATED — primary source removed; verify with GaijinPot Housing (commercial listings aggregator, not a government source) and `https://realestate.co.jp/`

### Premium-area benchmarks (基準地価 at 1 Jul 2026 + Oct 2026 condo data)

Ward and 23-ward rows: residential 基準地価 (都道府県地価調査, valued 1 Jul 2026), average change and average price per ward (2026 data, source [TMG 令和8年東京都基準地価格の概要](https://www.zaimu1.metro.tokyo.lg.jp/kijun/R8nen/01-01_r8gaiyou.pdf)); regional rows: [MLIT 令和8年都道府県地価調査の概要](https://www.mlit.go.jp/totikensangyo/content/002021832.pdf). A land price per m² of site is not a condo price per m² of floor — check condo sales in [不動産情報ライブラリ](https://www.reinfolib.mlit.go.jp/realEstatePrices).

| Ward / area | Residential land price change, YoY (基準地価 2026) | Price level |
|---|---|---:|
| 港区 (Minato) | +16.3 % (2025: +13.7 %), highest of the 23 wards | avg residential land ¥3,082,000/m² (10 sites, top ¥7,500,000) |
| 千代田区 (Chiyoda) | +11.4 % (central 5 wards avg +13.2 %) | avg residential land ¥4,302,500/m² (4 sites) |
| 中央区 (Chūō) | +10.5 % | avg residential land ¥1,855,000/m² (4 sites) |
| 渋谷区 (Shibuya) | +11.6 % | avg residential land ¥1,761,000/m² (10 sites) |
| 新宿区 (Shinjuku) | +13.5 % | avg residential land ¥1,125,800/m² (12 sites) |
| 23 区 average residential | +8.7 % (2025: +8.3 %); all 350 continuing ward sites rose | avg residential land ¥842,800/m² (354 sites) |
| 23 区 highest residential point | ¥7,500,000/m² (赤坂一丁目, 港区; +16.6 % from ¥6,430,000) | — |
| 首都圏 (1 都 3 県) new-build (Oct 2026) | — | avg ¥93.08M per unit, ¥1.377M/m² (−5.9 % / −10.5 % YoY, 998 units; industry data, source [不動産経済研究所](https://www.fudousankeizai.co.jp/share/mansion/693/g8GauCn1.pdf)) |
| Tokyo 23-ward new-build (Oct 2026) | — | avg ¥129.37M per unit, ¥1.944M/m² (−15.5 % / −23.0 % YoY, 377 units, 32.9 % first-month take-up; a monthly mix average, not a like-for-like price; industry data, source 不動産経済研究所) |
| Tokyo 23-ward used apt, closed sales (Oct 2026) | — | avg ¥73.16M, ¥1.2969M/m², 55.12 m², 27.37 yrs old (−5.2 % / −4.0 % YoY, 1,343 sales; source [REINS East 月例速報](http://www.reins.or.jp/mw_202610_summary.pdf)) |
| Hokkaidō (Sapporo, resort areas) | pref. residential −0.3 %, 札幌市 +0.7 %; the national top residential riser is a Hokkaidō site (富良野市北の峰町 +32.0 %) | 札幌市 used condo, closed sales Oct 2026: ¥366,000/m², avg ¥26.56M (+15.2 % / +9.7 % YoY, 225 sales, a small and volatile monthly sample; source [REINS East 月例速報](http://www.reins.or.jp/mw_202610_summary.pdf)); resort areas: verify at [不動産情報ライブラリ](https://www.reinfolib.mlit.go.jp/realEstatePrices) |
| 京都市 (Kyoto) | city residential +2.8 %, commercial +8.5 % | condo ¥/m²: not in this table — verify at 不動産情報ライブラリ; landmark/景観 zones restricted |
| 沖縄県 (Okinawa) | pref. residential +5.3 %, 那覇市 +5.3 % | condo ¥/m²: not in this table — verify at 不動産情報ライブラリ; **重要土地等調査法 注視区域 designated near US bases** |

### Compute

1. Listing ¥/m² = listing price ÷ 専有面積 (senyū menseki, exclusive floor area for condos) — clarify whether 専有面積 (Carrez-equivalent) or 壁芯 (wall-center, slightly larger) is quoted on the listing
2. Compare to 不動産情報ライブラリ (last 4 quarters, same 駅 station + 区 ward)
3. Compare to 路線価 (NTA) for inheritance-tax-equivalent valuation
4. Cross-check 公示地価 for 1 Jan reference benchmark on the same 区
5. **Trap**: 新築 (shinchiku — new) carries a premium over equivalent 築浅 (chiku-asa — recently built), est. 10–30 % — disappears within 5–10 years for wood-frame; persists longer for RC tower. No official series isolates this premium (model inference); for scale, Oct 2026 23-ward new-build launches averaged ¥1.944M/m² (不動産経済研究所) against ¥1.2969M/m² for closed used-condo sales averaging 27.37 years old (REINS East) (computed: 1.944 ÷ 1.2969 − 1 = 49.9 %), a gap that mixes age, location and spec, so it does not measure the 築浅 premium — compare same-station 築浅 sales in 不動産情報ライブラリ
6. **Trap**: 専有面積 vs 登記面積 (registered area, often smaller — net of internal walls, used for tax). Confirm both before per-m² math
7. **Trap**: 共用部分 (common-area share) charges 管理費 + 修繕積立金 are NOT in the listing price — sum monthly cost separately

### Trend Q4 2024 → Q1 2026

- BoJ rate normalization (NIRP exit Mar 2024 → 0.25 % Jul 2024 → 0.5 % Jan 2025 → 0.75 % Dec 2025, [BoJ MPM 251219](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2025/k251219a.pdf); held Jan–Apr 2026 → 1.0 % 16 Jun 2026 (31-yr high since 1995, 7-1 vote), [BoJ MPM 260616](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k260616a.pdf); held 31 Jul 2026 (8-1) → 1.25 % 18 Sep 2026 (7-2 vote, effective 24 Sep 2026; 2026 data, source [BoJ MPM 260918](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k260918a.pdf)); held at 1.25 % on 30 Oct 2026 (8-1; 2026 data, source [BoJ MPM 261030](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261030a.pdf)) → 1.5 % 18 Dec 2026 (7-2 vote, effective 21 Dec 2026; 2026 data, source [BoJ MPM 261218](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf)); next mtg 21–22 Jan 2027) is gradually feeding through to mortgage variable rates
- Tokyo central wards remain bull market (foreign + domestic flight-to-quality); rural Honshū/Shikoku/Kyūshū continue depopulation-led decline
- 円安 (weak yen) cycle Q4 2024 → 2025 sustained foreign-buyer interest in Tokyo + Niseko + Kyōto

---

## Section: `--traffic`

### Primary source

- **国土交通省 全国道路・街路交通情勢調査 (zenkoku dōro/gairo kōtsū jōsei chōsa) — "道路交通センサス" (Road Traffic Census)**:
  - 5-yearly nationwide survey, MLIT 道路局 (Road Bureau)
  - Latest published: 平成27年度 (FY2015) and partial 令和3年度 (FY2021) results
  - Portal: `https://www.mlit.go.jp/road/census/h27/`, FY2021: `https://www.mlit.go.jp/road/census/r3/`
  - English statistics index: `https://www.mlit.go.jp/road/road_e/statistics.html`
  - e-Stat (national stats portal): `https://www.e-stat.go.jp/en/statistics/00600580`
- **道路統計年報 (Annual Report of Road Statistics)** — yearly companion publication, MLIT
- **NEXCO 東日本 / 中日本 / 西日本** — expressway operators publish daily traffic on national expressway segments
- **都道府県 + 政令市 道路台帳** — prefectural/city road registers (variable digitization quality)

### Key term

**12時間 / 24時間 自動車類交通量** — 12-hour and 24-hour vehicle traffic volume, measured at 観測地点 (observation points). Functionally similar to AADT.

### Verdict bands (rough)

- 🟢 < 1,000 v/d (quiet residential street, non-arterial)
- 🟡 1,000–10,000 v/d (minor arterial, secondary urban)
- 🟠 10,000–40,000 v/d (major prefectural road, urban arterial)
- 🔴 > 40,000 v/d (national highway 国道 / urban core / 環状 ring road segment)

### Coarse fallback

OSM `highway` class:
- motorway = 高速道路 (expressway)
- trunk = 国道 (national highway)
- primary = 主要地方道
- secondary = 一般都道府県道
- tertiary = 市町村道 (main)
- residential = 生活道路

⚠️ Always cross-check sound-attenuation walls (防音壁), elevated structures, or 25-mph-equivalent (時速40km) limits — rural 国道 can be quieter than urban 市道.

---

## Section: `--tax`

### Annual property tax — 固定資産税 + 都市計画税

**Owner as of 1 January each year is liable.** Bills issued April–June, payable in 4 instalments (June, September, December, February of the following year).

**Standard rates** ([NTA / JETRO / multiple municipal sources](https://www.jetro.go.jp/en/invest/setting_up/section3/page8.html)):

| Tax | Standard rate (標準税率) | Cap (制限税率) | Base (課税標準額) |
|---|---|---|---|
| **固定資産税 (kotei shisanzei — fixed asset tax)** | **1.4 %** (2026 data, source [MLIT 土地の保有に係る税制](https://www.mlit.go.jp/totikensangyo/totikensangyo_tk5_000073.html)) | none — a municipality may set a higher rate by ordinance (e.g., 名張市, Mie: 1.7 % from FY2027, ordinance passed 2026-09-30; sources [名張市](https://www.city.nabari.lg.jp/s003/110/010/100/500/501/20260525185527.html) + [伊賀タウン情報 YOU](https://www.iga-younet.co.jp/2026/09/30/119830), news-only) | 固定資産税評価額 (assessed value; land is assessed at ~70 % of the 地価公示 level, 2026 data, source [MLIT 主な公的土地評価一覧](https://www.mlit.go.jp/totikensangyo/totikensangyo_fr4_000042.html)) |
| **都市計画税 (toshi keikaku zei — city planning tax)** | **0.3 %** in Tokyo's 23 wards (each municipality sets its own rate up to the cap) | 0.3 % (2026 data, source [MLIT 土地の保有に係る税制](https://www.mlit.go.jp/totikensangyo/totikensangyo_tk5_000073.html) + [東京都主税局](https://www.tax.metro.tokyo.lg.jp/kazei/real_estate/kotei_tosi)) | same base; only inside 市街化区域 (urbanization promotion zone) |

### Special land exemption (住宅用地特例)

- **小規模住宅用地** ≤ 200 m²: 課税標準額 reduced to **1/6** for 固定資産税 and **1/3** for 都市計画税
- **一般住宅用地** > 200 m²: 1/3 / 2/3 reduction

⚠️ **2023 反映**: revoked for 管理不全空家 (mismanaged vacant homes) once a municipal 勧告 (recommendation, after unheeded 指導) is issued under the 2023-amended 空家特措法 and not remedied by the 1 Jan 賦課期日 — the 固定資産税 land taxable base rises up to **4.2×** on the ≤200 m² portion (1/6 → the 70%-of-price cap for 住宅用地以外; up to 2.1× above 200 m²); the actual first-year rise is est. lower where 負担調整措置 phases it in — verify with the municipal 固定資産税 office. ([MLIT](https://www.mlit.go.jp/jutakukentiku/house/jutakukentiku_house_tk3_000138.html))

### Example calculations (worked, transparent inputs)

**Example A: 70 m² Tokyo Minato-ku condo, market price ¥150 M, 評価額 ¥90 M (60 % of market) — ¥80 M building / ¥10 M land share (20 m² land share via senshū-shoyū equivalent)** — hypothetical inputs for illustration (computed: ¥90 M ÷ ¥150 M = 60 %); the real 評価額 split is on the seller's 課税明細書 (tax statement)

- 固定資産税 building: ¥80 M × 1.4 % = **¥1,120,000/yr** before depreciation adjustments (computed)
- 固定資産税 land: ¥10 M × 1/6 (small-site exemption) × 1.4 % = **¥23,333/yr** (computed)
- 都市計画税 building: ¥80 M × 0.3 % = **¥240,000/yr** (computed)
- 都市計画税 land: ¥10 M × 1/3 × 0.3 % = ¥10,000, halved to **¥5,000/yr** by Tokyo's own 23-ward relief on 小規模住宅用地 (computed: ¥10,000 × 1/2 = ¥5,000; FY2026 relief, source [東京都主税局](https://www.tax.metro.tokyo.lg.jp/kazei/real_estate/kotei_tosi))
- **Total ~¥1.39 M/yr (€7,962/yr)** — computed: ¥1,120,000 + ¥23,333 + ¥240,000 + ¥5,000 = ¥1,388,333; ¥1,388,333 ÷ ¥174.37/€ = €7,962 (ECB reference rate 2026-12-01, [ECB](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml)); figures are illustrative; actual depends on 評価額 from local 課税課

**Example B: 100 m² akiya in rural 町, market ¥3 M (renovation needed), 評価額 ¥1.5 M (50 % of market) split ¥1 M building / ¥0.5 M land 250 m²** — hypothetical inputs for illustration (computed: ¥1.5 M ÷ ¥3 M = 50 %)

- 固定資産税 building: ¥1 M × 1.4 % = **¥14,000/yr** (computed)
- 固定資産税 land: ¥0.5 M × 1/3 (>200 m² portion partial) × 1.4 % ≈ **~¥2,500/yr**
- 都市計画税 typically not applicable in non-市街化区域 rural town
- **Total ~¥16,500/yr (~€100/yr)** — if a 管理不全空家 勧告 removes the 住宅用地特例, the land line rises to at most ¥0.5 M × 70 % × 1.4 % = ¥4,900/yr, total ≤ ~¥18,900/yr (computed; first-year est. lower where 負担調整措置 phases it in)

### Transaction taxes (one-time)

| Tax | Rate | Base |
|---|---|---|
| **不動産取得税 (real-estate acquisition tax)** | **3 %** land and residential buildings, **4 %** non-residential buildings (reduced rate effective until 2027-03-31; 2026 data, source [東京都主税局](https://www.tax.metro.tokyo.lg.jp/kazei/real_estate/fudosan)); the ruling parties' FY2027 tax outline (18 Dec 2026) extends the 3 % rate and the halved 宅地評価土地 base by 3 years, to 2030-03-31 (computed) — **NOT enacted, needs a Diet bill** ([令和9年度税制改正大綱](https://storage2.jimin.jp/pdf/news/policy/214884_1.pdf)) | 固定資産税評価額 |
| **登録免許税 (registration tax)** — land transfer | 2 % standard; **1.5 % reduced rate** until 2029-03-31 (extended 3 years by the FY2026 reform act promulgated 2026-03-31, 租税特別措置法 art.72; 2026 data, source [NTA No.7191](https://www.nta.go.jp/taxes/shiraberu/taxanswer/inshi/7191.htm) + [MLIT 令和8年度税制改正概要](https://www.mlit.go.jp/page/content/001975596.pdf)) | 評価額 |
| **登録免許税** — building (新築 owner-occupied) | 0.4 % standard; **0.15 %** reduced (residential, until 2027-03-31; the ruling parties' FY2027 tax outline of 18 Dec 2026 extends it by 3 years to 2030-03-31 (computed), with floor area 40–240 m² instead of 50 m² and up, and new builds in 災害危険区域等 excluded from 2028 — **NOT enacted**; 2026 data, source [NTA No.7191](https://www.nta.go.jp/taxes/shiraberu/taxanswer/inshi/7191.htm) + [令和9年度税制改正大綱](https://storage2.jimin.jp/pdf/news/policy/214884_1.pdf)) | 評価額 |
| **登録免許税** — building (中古 owner-occupied) | 0.3 % reduced (standard 2 %; residential, until 2027-03-31; same 3-year extension and 40–240 m² floor area in the FY2027 tax outline, NOT enacted; 2026 data, source [NTA No.7191](https://www.nta.go.jp/taxes/shiraberu/taxanswer/inshi/7191.htm) + [令和9年度税制改正大綱](https://storage2.jimin.jp/pdf/news/policy/214884_1.pdf)) | 評価額 |
| **印紙税 (stamp duty)** | flat ¥10,000–¥60,000 typical for residential contracts ¥10M–¥500M at the reduced rates for contracts made by 2027-03-31 (standard 2万円–10万円) (the FY2027 tax outline of 18 Dec 2026 extends the reduced 印紙税 on 不動産譲渡契約書 by 3 years, to 2030-03-31 (computed) — NOT enacted; 2026 data, source [NTA No.7108](https://www.nta.go.jp/taxes/shiraberu/taxanswer/inshi/7108.htm) + [NTA No.7140](https://www.nta.go.jp/taxes/shiraberu/taxanswer/inshi/7140.htm) + [令和9年度税制改正大綱](https://storage2.jimin.jp/pdf/news/policy/214884_1.pdf)) | contract face value |
| **司法書士 (judicial scrivener) fee** | ~¥50,000–¥150,000 typical residential (est.; 日司連 survey averages: 56,678円 for a sale transfer of land + building assessed at 1,000万円, 94,887円 when the scrivener also prepares an identity-verification report (本人確認情報) on a seller they have not met; 2024 data, source [日司連 報酬アンケート](https://www.shiho-shoshi.or.jp/cms/wp-content/uploads/2024/11/2a2e2c594bc4cd9ff2ca0f6d916db85e.pdf) — rates/figures may have changed since) | set by each office — ask for a quote |
| **仲介手数料 (agent commission, max)** | **3 % + ¥60,000 + 消費税 10 %** when sale price > ¥4 M; for 低廉な空家等 (物件価格 800万円以下) the cap is up to 30万円 × 1.1 (2024 data, source [MLIT](https://www.mlit.go.jp/tochi_fudousan_kensetsugyo/const/content/001749923.pdf) — rates/figures may have changed since) | sale price; statutory cap per 宅建業法 |

⚠️ Flat-rate ¥60,000 is the simplified equivalent of the tiered 5 %/4 %/3 % bands on the first ¥4 M (computed: ¥2 M × 5 % + ¥2 M × 4 % − ¥4 M × 3 % = ¥60,000; tax-inclusive bands 5.5 %/4.4 %/3.3 % set by ministerial notice under 宅建業法 第46条 (2024 data, source [MLIT](https://www.mlit.go.jp/tochi_fudousan_kensetsugyo/const/content/001749923.pdf) — rates/figures may have changed since); see also [Plaza Homes guide](https://www.realestate-tokyo.com/news/agents-commission/)).

### Capital gains (譲渡所得税)

| Holding period | Rate (national + local + reconstruction surtax) |
|---|---|
| **Short-term** (≤5 years as of 1 Jan of sale year) | **39.63 %** (30.63 % national = 30 % income tax incl. the 2.1 % 復興特別所得税 surtax, + 9 % 住民税; computed: 30 × 1.021 = 30.63, 30.63 + 9 = 39.63; 2026 data, source [NTA No.1440](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1440.htm) + [PwC](https://taxsummaries.pwc.com/japan/individual/income-determination)) |
| **Long-term** (> 5 years) | **20.315 %** (15.315 % national incl. the 2.1 % surtax + 5 % 住民税; computed: 15 × 1.021 = 15.315, 15.315 + 5 = 20.315; 2026 data, source [NTA No.1440](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1440.htm) + [PwC](https://taxsummaries.pwc.com/japan/individual/income-determination)) |
| **超長期** (>10 years, 自己居住用 with conditions) | **14.21 %** on the taxable gain up to 6,000万円 (10.21 % national + 4 % 住民税; computed: 10 × 1.021 = 10.21, 10.21 + 4 = 14.21; 2026 data, source [NTA No.3305](https://www.nta.go.jp/taxes/shiraberu/taxanswer/joto/3305.htm); 住民税 rate 2024 data, source [東京都主税局 guide](https://www.tax.metro.tokyo.lg.jp/book/fudosan/data/fudosan2024_03.pdf) — rates/figures may have changed since); the up to ¥30 M owner-occupied gain deduction (居住用財産特別控除) applies whatever the holding period ([NTA No.3302](https://www.nta.go.jp/taxes/shiraberu/taxanswer/joto/3302.htm)) |

Source: [PwC Worldwide Tax Summaries — Japan](https://taxsummaries.pwc.com/japan/individual/income-determination); [Housing Japan 2025](https://housingjapan.com/blog/property-taxes-in-japan-2025/). **Watch (NOT enacted)**: the ruling parties' FY2027 tax outline (18 Dec 2026, [令和9年度税制改正大綱](https://storage2.jimin.jp/pdf/news/policy/214884_1.pdf)) adds a 40 % income tax + 12 % resident tax on gains from reselling a new, never-lived-in condominium unit held 1 year or less (transfers 1 Jan 2028–31 Dec 2029; own or relatives' residence and unavoidable cases exempt), and 個人事業税 on non-residents without an office in Japan who earn 不動産所得 from Japanese property, from 2028 income. It names no change to the general short-term (≤5-year) rate. Both need a bill in the 2027 ordinary Diet.

### Inheritance tax (相続税) — significant exposure

Progressive **10 % → 55 %** on each statutory heir's allotted share. Basic exemption: **¥30 M + ¥6 M × number of statutory heirs** (2026 data, source [NTA No.4155](https://www.nta.go.jp/taxes/shiraberu/taxanswer/sozoku/4155.htm) + [NTA No.4152](https://www.nta.go.jp/taxes/shiraberu/taxanswer/sozoku/4152.htm)).

- **Non-resident heir of Japan-situs real estate**: always taxable on the JP property regardless of residency or visa status — among the world's strictest inheritance regimes for foreign heirs of JP assets ([NTA No.15001](https://www.nta.go.jp/english/taxes/others/02/15001.htm); [PwC Japan Other Taxes](https://taxsummaries.pwc.com/japan/individual/other-taxes))
- **路線価 (NTA route-land value)** is the inheritance-tax base, ~80 % of 公示地価 (2026 data, source [NTA 令和8年分路線価](https://www.nta.go.jp/information/release/kokuzeicho/2026/rosenka/01.pdf) + [MLIT 主な公的土地評価一覧](https://www.mlit.go.jp/totikensangyo/totikensangyo_fr4_000042.html)) — condo units are further adjusted by the 2024 区分所有補正率, and for inheritances and gifts from 2027-01-01 an adopted rule values rental property bought within 5 years at market ([NTA 通達](https://www.nta.go.jp/law/tsutatsu/kobetsu/hyoka/261200/index.htm), 2026-12-21; see Future risk below)
- Foreign heirs without Japan-resident statutory representative face procedural complications + possible Japanese-language notarized translation requirements

### Future risk

- **2024 相続登記義務化** (mandatory inheritance registration under the 民法等改正法 amending 不動産登記法; 3 years from **knowing of the acquisition**; penalty **up to ¥100,000** if unregistered without justification — 10万円以下の過料, 不登法164①, **not** ¥50,000; pre-2024 inheritances backstop **2027-03-31**) hits non-resident heirs hardest — easy to miss (2026 data, source [法務省](https://www.moj.go.jp/MINJI/minji05_00599.html))
- **Condo valuation already reformed (IN FORCE)**: for condo units acquired by inheritance, bequest or gift on or after 2024-01-01, the 路線価 / 固定資産税評価額 value is multiplied by a 区分所有補正率 (building age, total floors, unit floor, site-share); where the 評価水準 is below 0.6 it lifts the value to 60 % of the NTA's regression-predicted market level (NTA 個別通達 令和5年9月28日付課評2-74; 2026 data, source [NTA No.4667](https://www.nta.go.jp/taxes/shiraberu/taxanswer/hyoka/4667.htm))
- **Rental property bought within 5 years — FINAL, applies from 2027-01-01**: the NTA 法令解釈通達 「貸付用不動産の評価について」 (課評2-79 / 課資2-18, 2026-12-21) values let buildings and their sites acquired or newly built for consideration within 5 years before an inheritance or gift at normal transaction value, or at 80 % of a purchase-price-based figure where the price was a normal one (land × 地価変動率; building less straight-line depreciation), for inheritances and gifts on or after 2027-01-01; 特定小口化商品 (fractional real-estate products) at transaction value regardless of holding period, with 95 % / 90 % alternatives; buildings completed or under construction by 2026-12-21 on the owner's land acquired more than 5 years before that date are excluded — recently bought rentals lose the 路線価 discount (2026 data, source [NTA 通達](https://www.nta.go.jp/law/tsutatsu/kobetsu/hyoka/261200/index.htm))
- **管理不全空家 勧告** — extra annual fixed-asset tax = the land's 評価額 × 70% × 1.4% minus the current land bill (computed upper bound before 負担調整措置; Example B above: ≈ ¥4,900 − ¥2,500 = +¥2,400/yr) once a 勧告 is issued and not remedied by the 1 Jan 賦課期日 (applies from the following fiscal year's bill, not retroactively)

---

## Section: `--rental`

### Long-term residential (賃貸 / chintai)

- **借地借家法 (Land and Building Lease Act)** — strong tenant protection: standard 普通借家契約 makes refusing renewal nearly impossible without 正当事由 (valid cause); 定期借家契約 (fixed-term) allows clean exit
- **Customary tenant payments at signing** — of households that moved into a private rental in the three major metro areas, 51.9 % paid a 敷金/保証金 and 43.1 % paid 礼金, most often exactly 1 month (64.4 % and 73.4 % of payers) (2025 data, source [MLIT 令和7年度住宅市場動向調査](https://www.mlit.go.jp/report/press/content/002012180.pdf)):
  - **敷金 (shikikin — security deposit)**: 1–2 months
  - **礼金 (reikin — key money, gift to landlord)**: 0–2 months — falling fast in 2020s; many Tokyo 23-ward newbuilds zero-礼金
  - **更新料 (kōshinryō — renewal fee)**: ~1 month every 2 years (regional; uncommon in Kansai)
  - **保証会社費用 (guarantor company)**: 0.5–1 month + annual fee — replacing 連帯保証人 (personal guarantor) requirement
  - **Agent fee**: typically 1 month + 消費税 (statutory cap, 宅建業法)
- **Income tax on rental** — 不動産所得 (real-estate income) reported on 確定申告 (annual tax return); progressive 5 %–45 % national (7 brackets) + 復興特別所得税 at 2.1 % of the income tax + 10 % 住民税 (4 % prefectural + 6 % municipal; 2 % + 8 % in a 政令指定都市); from 2027 a new 防衛特別所得税 is added and the 復興 rate is cut, with the combined rate unchanged (2026 data, source [NTA No.2260](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2260.htm) + [総務省 個人住民税](https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/150790_06.html))
- Yields (Q1 2026, est. — inference: rent comps ÷ asking price; calibrated against investors' expected yields (期待利回り) on whole rental buildings in [JREI's 第55回 不動産投資家調査](https://www.reinet.or.jp/pdf/REIS/published-document_main_the-japanese-real-estate-investor-survey_202610.pdf), Oct 2026, industry survey — a different measure from the gross yield on a single unit):
  - **Central 5 ward (港・千代田・中央・渋谷・新宿)**: gross yield est. 3.0–4.0 % (JREI expected yield, one-room building, 東京・城南 — not a central-ward series: 3.6 %)
  - **Outer 23 ward**: est. 4.0–5.5 % (same JREI 東京・城南 reference: 3.6 %)
  - **Tokyo metro outside 23 ward**: est. 5.5–7.0 % (JREI expected yield, one-room building, 横浜: 4.2 %)
  - **Rural 政令市 (Sapporo, Sendai, Hiroshima, Fukuoka)**: est. 6.0–9.0 % (JREI expected yield, one-room building: 札幌 4.9 %, 仙台 5.0 %, 広島 5.0 %, 福岡 4.5 %)
  - **Akiya districts**: technically high yield but liquidity zero — exit risk dominant

### Short-term rentals (民泊 / minpaku)

**Three legal pathways**:

| Regime | Statute | Cap | Notes |
|---|---|---|---|
| **住宅宿泊事業 (jūtaku shukuhaku jigyō)** — Minpaku Law Type 1 | 住宅宿泊事業法 art.2(3) (2018-06-15) | **180 nights/year** (一年間で百八十日; Apr 1 → Apr 1, counted by nights) — **unchanged and in force**, re-checked against the e-Gov consolidated text, with the noon-to-noon count from 1 April set by 施行規則 art.3 (2026-12-01 verified); a ceiling — an art.18 条例 may cut it, to zero days for new filings since the 2026-07-15 technical advice | National regime; register with prefecture/政令市 health centre 保健所 |
| **国家戦略特区民泊 (tokku minpaku)** — Special Zone | 国家戦略特別区域法 | min 2-night stay; no annual cap in designated zones | Zones: Tokyo Ōta-ku, Ōsaka-shi/Ōsaka-fu, Niigata-shi, Kitakyūshū-shi, etc. **Ōsaka-shi ENDED new certification (and room-adding or floor-area changes) on 2026-05-29 — an end, not a pause; already-certified facilities keep operating; Ōsaka-fu also closed it in 29 municipalities and part of Kawachinagano, leaving Izumisano, Kaizuka, Habikino and the rest of Kawachinagano** (2026 data, source [大阪市 特区民泊](https://www.city.osaka.lg.jp/kenko/page/0000341012.html) + [大阪府 特区民泊](https://www.pref.osaka.lg.jp/o100090/kankyoeisei/minpaku/index.html)) |
| **旅館業法 (Ryokan Gyōhō)** — Hotel/Inn Business Act | 1948 + 2018 reform | no nightly cap | Full hotel/旅館 or 簡易宿所 (kani shukusho — simplified guesthouse) license; municipal 保健所 license; building must satisfy 旅館業法 facility standards (washbasins, fire systems) |

**Municipal-level overlay** — 住宅宿泊事業法 **art.18** lets 都道府県, or a 保健所設置市 / 特別区 that administers the Act (art.68(1)), cut the operating period below the national 180 nights by 条例, so the municipal layer can be stricter than the statute (2026-08-07 verified, source [観光庁 民泊制度ポータル](https://www.mlit.go.jp/kankocho/minpaku/)). **Since 2026-07-15** a joint MHLW / MLIT / 観光庁 technical advice (健生衛発0715第1号・国不動第129号・観観産第78号, under 地方自治法 art.245-4(1), not legally binding) says such a 条例 may impose a **ゼロ日規制 (zero-day rule)** within reasonably necessary limits — e.g. banning NEW 住宅宿泊事業 in defined residential or school-vicinity areas (or limiting it to 土日祝前日等), and restricting EXISTING 届出住宅 after a grace period where need is strong and no other remedy is adequate; a 条例 may also require ICT management (noise meters, entrance cameras, about one year of data kept). It supersedes guideline 2-4.(1)②, which had called zero-day rules 「適切ではない」; the Act is not amended. In a zero-day area a change of operator needs a new art.3 filing, so the business cannot be passed on with the property (2026 data, source [観光庁 報道発表 2026-07-15](https://www.mlit.go.jp/kankocho/news06_00067.html) + [notice text](https://www.mlit.go.jp/kankocho/content/002011734.pdf)):
- **東京都 (Tokyo)**: all 23 wards have adopted their own minpaku 条例 (Asahi 2026-10-07, secondary), not all in force yet — **台東区** ward-wide weekday bar (Mon noon–Sat noon, holidays and 30 Dec–4 Jan excepted) for filings from 2026-10-01, host-resident included, and zero days for filings from 2027-01-01 in 中高層住居専用地域 and 文教地区 (parts of 谷中, 上野桜木, 上野公園 and 池之端); filings to 2026-09-30 keep the old rule, where host-resident or manager-stationed facilities may run weekdays ([台東区 条例改正](https://www.city.taito.lg.jp/kenchiku/jutaku/eisei/jutakulaw/minpanku20180613_003.html), [新旧対照表 2027-01-01](https://www.city.taito.lg.jp/kenchiku/jutaku/eisei/jutakulaw/minpanku20180613_003.files/20270101sinkyutaishou.pdf), [改正の概要](https://www.city.taito.lg.jp/kenchiku/jutaku/eisei/jutakulaw/minpanku20180613_003.files/kaiseigaiyou.pdf), 2026-11-06 verified); **豊島区** in force since 2026-12-16: ward-wide windows only 15 Mar–10 Apr, 1 Jul–31 Aug and 15 Dec–14 Jan (120 days/yr, existing facilities included), new openings barred in residential, 準工業 and 文教 zones (about 70 % of the ward), 過料 up to ¥50,000 ([豊島区 条例改正](https://www.city.toshima.lg.jp/214/kurashi/ese/kankyoese/minpaku/kaisei.html)); **北区** from 2027-01-07: no new host-absent filings in any 住居系 zone or 地区計画 district restricting hotels, earlier filings not covered if formally complete by 2027-01-06 (corrections the ward asks for from 2026-12-24 may follow within 14 days) ([北区 条例](https://www.city.kita.lg.jp/socialcare-health/hygiene/1008979/1008980/1008989/1026707.html), 2026-12-22 verified); **文京区** from 2027-01-07: the weekday ban (Sunday noon–Friday noon) goes ward-wide for filings accepted from that date, earlier filings keep the current zones, and individual operators with no address in Japan, existing ones included, must appoint an agent with an address in Japan ([文京区 改正の概要](https://www.city.bunkyo.lg.jp/documents/13711/kaiseigaiyou2.pdf), 2026-11-06 verified); **新宿区** **PROPOSED** (not enacted): no new minpaku in 住居専用・住居・準工業 zones and 文教地区 except an owner-resident 特例住宅 limited to 120 days in spring, summer and winter windows, the same 120-day windows in 近隣商業・商業 zones, and **existing facilities covered 2 years after the amendment takes effect**; public comment closed 13 Nov 2026, results due around Feb 2027, bill to the 2027 第1回定例会, in force planned 2027-06-01, so existing facilities from 2029-06-01 (computed) ([新宿区 改正案（骨子）](https://www.city.shinjuku.lg.jp/content/000463511.pdf), [政策経営会議資料 2026-10-01](https://www.city.shinjuku.lg.jp/content/000468128.pdf), 2026-10-28 verified); **渋谷区** is a seasonal calendar, not weekends-only — barred 5 Apr–20 Jul, 29 Aug to the Wednesday of the week before the 2nd Monday of October, that week's Saturday to 25 Dec and 7 Jan–25 Mar, leaving 63 days/yr; for filings from 2026-07-01 the restricted zones add 第1種・第2種住居地域 and 準住居地域 and the 180-day exception is limited to present or resident individual hosts with ≤5 rooms ([渋谷区 改正の概要](https://files.city.shibuya.tokyo.jp/assets/12995aba8b194961be709ba879857f70/d06ba0466e004a5ca37f230da4c46e12/minpaku_kaisei_gaiyo.pdf)); **新宿区** currently bars Mon noon–Fri noon in all four 住居専用地域 types; **港区** restricts host-absent minpaku only (four 住居専用地域 types + 文教地区), barred 11 Jan–20 Mar, 11 Apr–10 Jul and 1 Sep–20 Dec (noon to noon); **中野区** bars Mon noon–Fri noon in 住居専用地域 with a host-cohabiting exception; amendment **ENACTED** 2026-10-16 (ward assembly, 第74号議案), in force **2027-04-01**: 第1種・第2種住居地域 and 準工業地域 join the restricted zones (about 80 % of the ward) and filings made there from that date may operate only as ward-permitted host-cohabiting (家主同居型) minpaku, with no host-absent days at all; earlier filings keep the current zones and weekday bar ([中野区議会 議案一覧](https://kugikai-nakano.jp/honkaigi.html) + [中野区長記者会見 2026-10-22](https://www.city.tokyo-nakano.lg.jp/kusei/public/houdou/2026/20261021kisyakaiken.files/261022kaikennhonntai.pdf), 2026-10-28 verified) (2026-10-21 verified; confirm with the ward 保健所)
- **京都市 (Kyoto)**: under the 2018 city ordinance, **host-absent (家主不在型)** minpaku in 住居専用地域 are permitted **only 15 Jan noon → 16 Mar noon** (off-season) — effectively non-viable for most host-absent addresses; host-resident (家主居住型) operations and certified 京町家 businesses (認定京町家事業: ≤9 guests in one group, a face-to-face explanation of the 京町家 and a 現地対応管理者 within a mayor-approved range) may run up to the national 180 days (Kyoto City FAQ A1-6). **Enforcement escalating**: a late 2-monthly report draws immediate 公表 / 過料 / 業務停止命令 / 廃止命令 from Feb 2026, and night + early-morning spot inspections expand from Apr 2026; a 条例改正 proposal targeted **within FY2026** (京都市会だより No.149, 2026-04-15) moved from the city's 31 Aug 2026 素案 to the **規制案 tabled at the 3rd 京都市にふさわしい民泊の在り方検討会議 on 2 Nov 2026**, a いわゆるゼロ日規制 of the kind the 2026-07-15 national technical advice allows: **zero days (or a 立地規制) for new 届出住宅 in 住居専用地域 and 工業地域** (existing facilities exempt; the zones hold about 14 % of current 届出住宅, city estimate; the 工業地域 limb still flagged as short of 立法事実) and **for new filings on plots reached only by a 路地 under 1.5 m wide** + staff presence (常駐) for every 届出住宅 and 簡易宿所 **in the facility or a building within 10 m** (existing facilities in principle after a substantial transition period; designated 重要京町家 keep the current 10-minute / 800 m attendance rule with ICT monitoring) + 長屋 party-wall sound insulation (建築基準法 art.30 level) when part of a 長屋 becomes a 簡易宿所 or 届出住宅; public comment 24 Nov–23 Dec 2026 ([京都市 市民意見募集](https://www.city.kyoto.lg.jp/templates/pubcomment/hokenfukushi/0000360169.html); its [overview](https://www.city.kyoto.lg.jp/templates/pubcomment/cmsfiles/contents/0000360/360169/pabukome26.pdf) drops the 工業地域 limb and adds a special measure keeping the 10-minute / 800 m rule for qualifying existing facilities), final draft Jan 2027, bill aimed at the Feb 2027 市会 — **proposed, NOT enacted**; a separate 共産 member bill for an all-year bar in the four 住居専用地域 (市会議第9号) was rejected on 2026-10-30 (2026-11-03 verified, source [京都市 規制案](https://www.city.kyoto.lg.jp/templates/shingikai_kekka/cmsfiles/contents/0000359/359859/03_shiryo2.pdf) + [9月市会 審議結果](https://www2.city.kyoto.lg.jp/shikai/honkaigi/R08/gian9.html) + [市会議第9号](https://www2.city.kyoto.lg.jp/shikai/img/honkaigi/gian/R8-9/shikaigi08-09.pdf) + [京都市 FAQ](https://www.city.kyoto.lg.jp/hokenfukushi/cmsfiles/contents/0000287/287839/12FAQ.pdf); enforcement limb per [京都市 市長記者会見 2026-01-29](https://www.city.kyoto.lg.jp/hokenfukushi/cmsfiles/contents/0000351/351332/04_2kisyakaiken.pdf))
- **大阪市 (Ōsaka)**: new 特区民泊 certification **ENDED 2026-05-29** (an end, not a pause; certified facilities keep operating; no resumption announced); the 住宅宿泊事業 条例 bars operation in all periods in 第1種・第2種低層 and 中高層住居専用地域 (except lots on a road at least 4 m wide) and Mon noon–Fri noon within 100 m of elementary and compulsory-education schools, not applied to host-present units with ≤5 guest rooms; the amended 旅館業 条例 (takes effect **2026-10-30**) tightens the 簡易宿所 route — RC/SRC construction or equivalent soundproofing for new permits or floor-area increases in buildings with residents, staff on site while guests use the facility, neighbour notification for facilities under 200 m² (2026-10-21 verified, source [大阪市 民泊](https://www.city.osaka.lg.jp/kenko/page/0000382418.html) + [大阪市 住宅宿泊事業](https://www.city.osaka.lg.jp/kenko/page/0000422269.html) + [大阪市 旅館業条例 改正案内](https://www.city.osaka.lg.jp/kenko/cmsfiles/contents/0000435/435704/kouhuannai3.pdf))
- **沖縄県** (some municipalities): seasonal restrictions

### Tax + reporting obligations (民泊)

- **Income**: 不動産所得 if passive minpaku-host operator only; **事業所得 (jigyō shotoku — business income)** if running multiple units / providing meals / employing staff (event-based test)
- **消費税 (consumption tax 10 %)**: 課税事業者 (mandatory) when taxable sales in the base period — for an individual, the year two years earlier — exceed ¥10 M, or exceed ¥10 M in the 特定期間; below that → 免税事業者 by default. The インボイス制度 (qualified invoice system, from 2023-10-01) raised pressure to register (2026 data, source [NTA No.6501](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6501.htm) + [No.6498](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6498.htm) + [No.6303](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6303.htm))
- **個人事業主開業届** at 税務署 (tax office) within 1 month of starting business
- **宿泊税 (lodging tax)**: Tokyo, Ōsaka, Kyoto, Fukuoka, Kanazawa. **Kyoto reform 1 March 2026** (top band ¥1,000 → ¥10,000 = 10×): tiers **¥200 (<¥6,000/night) / ¥400 / ¥1,000 / ¥4,000 / ¥10,000 (≥¥100,000/night)** (2026-05-27 verified, source [Kyoto City announcement](https://kyoto.travel/en/news/tax-change/) + [Japan Travel](https://en.japantravel.com/news/kyoto-lodging-taxes-to-increase-from-march-2026/71333)). **Tokyo reform ADOPTED, applies to stays from 1 Apr 2027**: the ¥100 (¥10,000–15,000) / ¥200 (¥15,000+) per person per night fixed bands become **3 % of the room-only charge** with no cap, the exemption threshold rises from under ¥10,000 to under ¥13,000/night, and 簡易宿所 plus 民泊 (特区民泊 / 新法民泊) stays become taxable — minpaku operators must register as 特別徴収義務者 (registration open since 1 Jul 2026). Ordinance passed 27 Mar 2026, 総務大臣 consent 30 Jun 2026, promulgated 1 Jul 2026 (2026 data, source [TMG press release 2026-06-30](https://www.metro.tokyo.lg.jp/information/press/2026/06/2026063004) + [主税局 宿泊税の見直し](https://www.tax.metro.tokyo.lg.jp/kazei/leisure/shuk/shuk_minaoshi)). Other cities: ¥100–¥1,000/night pre-reform. **Ōsaka 特区民泊 新規受付 ended 2026-05-29** (in Ōsaka-fu only Izumisano, Kaizuka, Habikino and part of Kawachinagano still accept; existing certified facilities may operate) (2026-10-21 verified, source [大阪市 民泊](https://www.city.osaka.lg.jp/kenko/page/0000382418.html) + [大阪府 特区民泊](https://www.pref.osaka.lg.jp/o100090/kankyoeisei/minpaku/index.html))
- **観光庁 民泊制度ポータルサイト**: `https://www.mlit.go.jp/kankocho/minpaku/`
- **届出番号 (notification number)**: issued on filing by the prefecture or the health-centre city / Tokyo ward that runs the Act (施行規則 art.4(7)); the host must give it to any booking platform or travel agency it entrusts (住宅宿泊仲介業者, 施行規則 art.10) and post the official 標識 sign at the property (Act art.13) (2026 data, source [e-Gov 住宅宿泊事業法施行規則](https://laws.e-gov.go.jp/law/429M60000900002) + [住宅宿泊事業法](https://laws.e-gov.go.jp/law/429AC0000000065))

### Strategic notes

- **Tokyo central + Kyoto + Niseko + Okinawa resort coast**: high gross yields but heaviest regulatory load
- **Ōsaka 特区 (closed to new entrants since 2026-05-29)**: was favored for having no annual cap; only already-certified facilities remain, and the 旅館業法 簡易宿所 fallback is tightened by Ōsaka City's 旅館業 条例 amendment taking effect 2026-10-30 (RC/SRC or equivalent soundproofing in buildings with residents, staff on site while guests are present)
- **Local "近隣説明" (neighbour notification)** required pre-launch — failure is the most common ground for license revocation

---

## Section: `--work=<profession>`

### Job platforms

- **doda** — `https://doda.jp/` (Persol-owned, broadest mid-career)
- **マイナビ転職** — `https://tenshoku.mynavi.jp/`
- **リクルートエージェント / リクナビNEXT** — `https://www.r-agent.com/`, `https://next.rikunabi.com/`
- **BizReach** — `https://www.bizreach.jp/` (executive and management roles; over half of its listed jobs pay ¥10M+/yr, as at end-Jan 2026 per BizReach's own site)
- **LinkedIn Japan** — strong for IT, finance, foreign companies, English-language
- **GaijinPot Jobs** — `https://jobs.gaijinpot.com/` (English-speaking foreigner-friendly)
- **ハローワーク (Hello Work)** — public job centre, `https://www.hellowork.mhlw.go.jp/`

### Self-employment regimes

- **個人事業主 (kojin jigyōnushi — sole proprietor)**: register 個人事業の開業・廃業等届出書 at 税務署 within 1 month
- **青色申告 (blue-form filing)**: best regime — ¥650,000 special deduction (double-entry books + e-Tax filing or 電子帳簿保存; otherwise ¥550,000 or ¥100,000); apply within 2 months of opening when the business starts on or after 16 Jan. NTA says the requirements and amounts change from the 2027 tax-year return (令和9年分) — check NTA before relying on them (2026 data, source [NTA No.2072](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2072.htm) + [No.2070](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2070.htm))
- **白色申告**: simpler bookkeeping, no special deduction
- **消費税 (10 %)**: 課税事業者 mandatory if taxable sales in the base period (the year two years earlier) exceed ¥10 M; voluntary registration possible to claim input credits; 免税事業者 default below threshold (2026 data, source [NTA No.6501](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6501.htm))
- **インボイス制度 (qualified invoice system, effective 2023-10-01)**: B2B clients increasingly require qualified-invoice issuer status → pushes small earners to register early (2026 data, source [NTA No.6498](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6498.htm))
- **国民健康保険 (kokuho — national health insurance)** + **国民年金 (kokumin nenkin — national pension)** mandatory. 国民年金 is a flat ¥17,920/month in FY2026 (computed: 17,920 × 12 = 215,040 a year), i.e. 5.4 % of a ¥4M income (computed: 215,040 ÷ 4,000,000 = 5.4 %) (2026 data, source [日本年金機構](https://www.nenkin.go.jp/service/kokunen/hokenryo/hokenryo.html)); 国保 is set by each 市区町村, so a combined share of income is data not publicly available as a national figure — verify at the 市区町村's 国保 page

### Foreign worker visa interface (cross-section to `--visa`)

- **Highly Skilled Professional (HSP, 高度専門職)** — 70-point system; fastest PR (1–3 years)
- **Engineer/Specialist in Humanities/International Services (技人国)** — most common white-collar
- **Business Manager (経営・管理)** — for self-employed / company owners; since 2025-10-16: ¥30 M+ capital (for a sole proprietor, ¥30 M invested in the business) + at least 1 full-time employee who is Japanese, a special permanent resident or a 別表第二 resident (PR, spouse or long-term resident) + B2-level Japanese (applicant or a full-time employee) + a doctorate, master's or professional degree in a relevant field or 3+ years' management experience + an office; current holders are not refused renewal for missing the new bar alone until 2028-10-16 (2026 data, source [ISA 「経営・管理」改正](https://www.moj.go.jp/isa/applications/resources/10_00237.html))
- **Skilled Worker (技能)** — trades, e.g., chef
- Applicable visa determines mortgage eligibility (banks demand PR or stable JP income history)

### Salaried benchmarks (average monthly scheduled earnings 所定内給与額, June 2025, MHLW 賃金構造基本統計調査 令和7年, published 24 Mar 2026)

- 東京都: ¥418,300, the highest prefecture (an average, not a median; full-time 一般労働者, all industries); national ¥340,600 (2025 data, source [MHLW 令和7年 賃金構造基本統計調査 — 都道府県別](https://www.mhlw.go.jp/toukei/itiran/roudou/chingin/kouzou/z2025/dl/11.pdf))
- 政令市: est. ~¥310,000–¥360,000 — MHLW publishes prefecture, not city, figures; calibration: only 東京都, 神奈川県, 愛知県 and 大阪府 are above the national ¥340,600, so most 政令市 sit in prefectures below it (2025 data, source MHLW, same table)
- 地方都市: est. ~¥260,000–¥310,000 — no city-level series; calibrate against the city's prefecture figure in the same MHLW table (43 of 47 prefectures are below the national ¥340,600; computed: 47 − 4 = 43)
- **最低賃金 (minimum hourly wage, FY2026 national weighted avg)**: ¥1,177/hr (FY2025: ¥1,121); 東京都: ¥1,280/hr from 2026-10-01 (FY2025: ¥1,226); prefectural rates take effect between 1 Oct and 2 Dec 2026 (2026 data, source [MHLW 令和8年度 地域別最低賃金 全国一覧](https://www.mhlw.go.jp/content/11200000/001753404.pdf), listed on the [MHLW minimum-wage page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/minimumichiran/))

### Catchment heuristics

- Within 60 min train of 東京駅: full white-collar catchment
- Within 60 min of 政令市 central station: regional employment access
- Beyond 60 min of nearest 政令市: thin labor market; remote-friendly + JP-language critical
- Hokkaidō, 東北 outside Sendai, 山陰: depopulation → very thin catchment

---

## Section: `--risks`

### Primary national sources

| Source | URL | What it gives |
|---|---|---|
| **国土交通省ハザードマップポータル** (consolidated MLIT hazard portal) | `https://disaportal.gsi.go.jp/` | Flood, landslide, tsunami, storm surge, volcano — overlay any address |
| **MLIT 重ねるハザードマップ** (overlay map) | `https://disaportal.gsi.go.jp/maps/?ll=35.681236,139.767125&z=12` | Multi-hazard layered visualization |
| **J-SHIS (Japan Seismic Hazard Information Station)** — 防災科学技術研究所 / 地震調査研究推進本部 (HERP) | `https://www.j-shis.bosai.go.jp/` | Probabilistic seismic hazard maps; 30-year probability of JMA seismic intensity 5+, 5-, 6-, 6+ |
| **気象庁 (JMA)** 緊急地震速報 + 過去地震データ | `https://www.jma.go.jp/` | Active hazard + historical |
| **気象庁 津波警報・注意報** + 海岸線図 | `https://www.data.jma.go.jp/eqev/data/en/tsunami/tsunami_warning.html` | Tsunami zones |
| **海上保安庁 海岸線地形図** | `https://www.jha.or.jp/` | Coastal elevation |
| **国土地理院 (GSI)** 活断層データベース | `https://gbank.gsj.jp/activefault/` | Active fault traces |
| **Land Bureau 河川局 浸水想定区域図** | `https://www.mlit.go.jp/river/bousai/bousai-portal/en/index.html` | Flood inundation zones (河川 + 内水 + 高潮) |

### J-SHIS verdict bands (30-year probability of JMA震度6弱以上, 確率論的地震動予測地図)

- 🟢 < 3 % (HERP's two lowest classes, under 0.1 % and 0.1–3 %; HERP still calls 0.1–3 % やや高い, "somewhat high". Nearby sites can differ sharply with ground conditions, so read the exact site on J-SHIS)
- 🟡 3–6 % (3 % ≈ once in ~1,000 years and 6 % ≈ once in ~500 years for 震度6弱 or stronger, HERP's rough equivalence; read the exact site on J-SHIS)
- 🟠 6–26 % (26 % ≈ once in ~100 years, HERP's rough equivalence; read the exact site on J-SHIS)
- 🔴 > 26 % (look first in the areas [HERP's 全国地震動予測地図2020年版](https://www.jishin.go.jp/evaluation/seismic_hazard_map/shm_report/shm_report_2020/) names as high-probability: 北海道南東部, parts of the 仙台平野, 首都圏, the Pacific side from 東海 to 四国, and around the 糸魚川–静岡構造線 fault zone; probabilities as of 2020-01-01, still the latest national edition — rates/figures may have changed since)

⚠️ Source: [J-SHIS portal](https://www.j-shis.bosai.go.jp/en/shm); 確率論的地震動予測地図 ("Probabilistic Seismic Hazard Maps") at the link.

### Build-era hazards (the watershed)

| Era | Code basis | Hazard rating |
|---|---|---|
| **Pre-1981 (旧耐震基準)** | 1950 建築基準法 (original) | 🔴 **Significant risk** — designed only to withstand JMA 5– without collapse; banks often refuse mortgage; ~25–40 % discount est. (inference: mortgage-refusal + collapse-risk depresses resale) |
| **1981–2000 (新耐震基準)** | 1981 amendment effective 1981-06-01 | 🟡 Acceptable — designed for almost no damage in a 震度5強 (JMA 5 Upper) quake and no life-threatening collapse in 震度6強–7 (JMA 6 Upper–7) (per [林野庁 summary of the 建築基準法 targets](https://www.rinya.maff.go.jp/j/mokusan/taishin.html), 2026) |
| **2000+ (改正新耐震 / for wood-frame: 平成12年改正)** | 2000 amendment, particularly tightened wood-frame foundation + connector requirements | 🟢 Modern; introduced 住宅性能表示制度 with 耐震等級 1/2/3 (1.0×/1.25×/1.5× legal min) |
| **2008+ tower 高層 RC** | 2007 改正 + JSCA-led base-isolation diffusion | 🟢 Many use 免震 (base isolation) or 制震 (damping) — outperform code |

⚠️ The **1981 watershed is the single most material datum** in JP building diligence. The test is the 建築確認 date: the 確認済証交付年月日 printed on the 確認済証 or 検査済証 (on or after 1981-06-01 = new code). Without either certificate, MLIT's 重要事項説明 guidance falls back to the 表題登記 date and treats houses registered on or before 1981-12-31 (condominiums and business buildings: on or before 1983-05-31) as pre-1981 for the 耐震診断 disclosure ([MLIT 宅地建物取引業法の解釈・運用の考え方](https://www.mlit.go.jp/totikensangyo/const/content/001855526.pdf), edition in force 2025-04-01). For 住宅ローン控除 on a used home, the NTA accepts a build date of 1982-01-01 or later shown on the 登記事項証明書 ([NTA No.1211-3](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1211-3.htm)). 完成 (kansei — completion) date alone misleads.

### Mandatory disclosures (at sale)

| Document | Required because | Source |
|---|---|---|
| **重要事項説明書 (jūyō jikō setsumeisho)** | 宅建業法 § 35 — a 宅地建物取引士 (takken-shi) must explain it and hand it over BEFORE the contract is concluded | covers registered rights (incl. mortgages), planning and zoning limits, water/power/gas supply and drainage, and recent building-inspection results; MLIT's rules add where the property sits on the flood hazard maps (水防法) |
| **物件状況等報告書** (property condition disclosure) | 宅建業法 standard practice | seller's known defects |
| **設備表 (setsubi-hyō — equipment table)** | standard | what's included / functional status |
| **建物状況調査 (既存住宅状況調査 — home inspection)** | 宅建業法 § 34-2 (1)(iv) — the brokerage contract must state whether the agent will arrange an inspector; § 35 then requires a recent inspection's results to be explained | not mandatory; MLIT gives about ¥60,000 and up as a guide, varying with property size and inspector ([MLIT 建物状況調査活用の手引き](https://www.mlit.go.jp/tochi_fudousan_kensetsugyo/const/content/001735147.pdf), April 2024 — rates/figures may have changed since) |
| **既存住宅瑕疵保険 (existing-home defect insurance)** | optional; cover runs 1, 2 or 5 years depending on the product | available once the house passes an inspection: by the insurer (保険法人) when a 宅建業者 sells; in a private sale, by the insurer when the broker takes out the policy (仲介事業者保証型) or by a 検査事業者 registered with an insurer (検査事業者保証型) ([MLIT](https://www.mlit.go.jp/jutakukentiku/jutaku-kentiku.files/kashitanpocorner/jigyousya/about_inspector_guarantee_type.html), 個人間売買タイプ; all three in [MLIT's overview](https://www.mlit.go.jp/common/001242825.pdf), 2018 — may have changed since) |
| **管理に係る重要事項調査報告書** (for condos) | required for 区分所有 | 管理組合 financials, 修繕積立金 status, 大規模修繕 history |

Source: [MLIT 既存住宅状況調査](https://www.mlit.go.jp/jutakukentiku/jutaku-kentiku.files/kashitanpocorner/jigyousya/inspection.html), [Plaza Homes guide](https://www.realestate-tokyo.com/news/use-of-home-inspection/).

### Earthquake insurance (地震保険)

- Run by JER (Japan Earthquake Reinsurance) — public-private scheme, government as ultimate backstop
- **Add-on to 火災保険 (fire insurance)** — cannot be standalone
- Coverage cap: 30–50 % of the fire-policy sum (chosen within that band); max ¥50 M building / ¥10 M contents ([MOF 地震保険制度の概要](https://www.mof.go.jp/policy/financial_system/earthquake_insurance/jisin.htm), 2026)
- Premiums vary up to ~3.8× by 都道府県 (computed: 27,500円 ÷ 7,300円 = 3.77 per 1,000万円 of cover on イ構造; highest rates in 千葉, 東京, 神奈川, 静岡, with 埼玉, 茨城, 徳島, 高知 close behind; 2026 data, source [MOF 基本料率](https://www.mof.go.jp/policy/financial_system/earthquake_insurance/standard_premiums.html))

### Climate change projections (JMA 気候変動監視レポート + IPCC AR6)

- JMA 気候予測情報 (Climate Change Projections) projects under RCP4.5: Tokyo annual mean temperature **+2.0–2.5 °C** by 2050 vs 1981–2010; under RCP8.5 +3.0–3.5 °C
- Heat-wave days (TX≥35°C 猛暑日): central Tokyo expected 2–3× increase by 2050
- 熱帯夜 (tropical nights TN≥25°C): Tokyo summer becomes near-continuous tropical-night
- Super-typhoons: intensity rise; track shift northward; Kyūshū, 紀伊半島, 関東 increasing exposure
- Sea-level rise: +0.3–0.6 m by 2100 RCP4.5; +0.5–1.0 m RCP8.5 — Tokyo Bay, Ōsaka Bay coastal land + Kanagawa湾岸 + 沖縄 low-lying atolls
- Precipitation: 1-hour 50 mm+ downpours are already about 1.5× as frequent (about 226 → 334 a year per 1,300 AMeDAS stations, 1976–85 vs 2015–24 averages); projected about 1.8× (2 °C scenario, RCP2.6) or 3.0× (4 °C, RCP8.5) for 2076–95 vs 1980–99, national averages ([JMA 日本の気候変動2025](https://www.data.jma.go.jp/cpdinfo/ccj/2025/html_honpen/cc2025_honpen_5.html))
- Source: JMA reports — `https://www.data.jma.go.jp/cpdinfo/monitor/index.html` and IPCC AR6 East Asia Atlas

---

## Section: `--mains`

### National database

- **公益社団法人 日本水道協会 (JWWA)**: `http://www.jwwa.or.jp/` — sector data
- **国土交通省 下水道統計**: `https://www.mlit.go.jp/mizukokudo/sewerage/index.html` — sewer coverage statistics

### Operators

- 上水道 (water supply): per **市町村 水道事業者** (municipal water utility) — ~1,300 entities. Major: 東京都水道局, 大阪市水道局, 横浜市水道局
- 下水道 (sewer): per 市町村 公共下水道; some 流域下水道 (basin-wide) operated by 都道府県
- Coverage:
  - **上水道 普及率 (water coverage)**: 98.3 % nationally (FY2024, as of 31 Mar 2025, [MLIT 水道普及率](https://www.mlit.go.jp/mizukokudo/watersupply/content/002007227.pdf))
  - **下水道 普及率 (sewer coverage)**: 82.2 % nationally (FY2025, as of 31 Mar 2026, [MLIT/MAFF/MoE 汚水処理人口普及状況](https://www.mlit.go.jp/report/press/content/002017551.pdf)) — **but heavily skewed**: 99.5 % in municipalities of 1 M+ people, 70.9 % at 50,000–100,000 and 55.6 % under 50,000; by prefecture 東京 99.7 % vs 徳島 19.8 % (computed: 14,058 ÷ 14,102 = 99.7 % and 136 ÷ 687 = 19.8 %, thousand people on sewer ÷ population); 浄化槽 serve 9.5 % of the population nationally
- Where mains sewer absent, individual treatment via **浄化槽 (jōkasō)** — combined-flow septic system, regulated by 浄化槽法 (1983); 5-人槽 to 50-人槽; annual maintenance contract with 保守点検業者 + 法定検査

### Verification

1. Listing language:
   - 公共下水 / 本下水 = mains sewer
   - 浄化槽 = individual treatment system
   - 汲み取り (kumitori) = pit toilet (rare; rural older)
   - 上水 公営 = mains water; 井戸 = well
2. Confirm via 市役所 / 町村役場 — 上下水道課 (Water/Sewer Bureau)
3. **重要事項説明書** § 上下水道整備状況 must specify

### Costs (typical 2026)

| Scenario | Cost (JPY) |
|---|---:|
| Connection where mains available | est. ¥300,000–¥800,000 (no national fee scale — connection charges are set by each 市町村 water/sewer utility and the plumbing by the contractor; range not from a price source, ask the 上下水道課 for its schedule and get quotes) |
| Mains sewer extension to property (if road has trunk) | est. ¥1,000,000–¥3,000,000 (contractor range, not from a price source; scales with pipe run and road works — get ≥2 quotes) |
| 浄化槽 install (5-人槽, new) | ¥837,000 (通常型) to ¥1,020,000 (高度処理型) standard installation cost ([環境省 浄化槽整備に係る予算制度](https://www.env.go.jp/recycle/jokaso/grant/pdf/yosanseido.pdf); same figures in its July 2024 briefing — rates/figures may have changed since); site conditions move actual quotes |
| 浄化槽 annual maintenance + 法定検査 | ¥51,343/yr average for a conventional (構造例示型) 5-人槽 in municipal 公共浄化槽 schemes (保守点検 + 清掃 + 11条検査), ¥66,992 with blower electricity; privately installed tanks of the same type averaged ¥44,717 for 保守点検 + 清掃 alone ([環境省 浄化槽の法定検査及び維持管理の実態把握 調査報告書](https://www.env.go.jp/recycle/jokaso/manual/report/hotei_seibi/pdf/r05_hotei_seibi.pdf), March 2024 — rates/figures may have changed since) |
| 浄化槽 → mains conversion (full demolish + reconnect) | est. ¥1,500,000–¥3,500,000 (contractor range, not from a price source; for scale, 環境省 subsidises up to ¥300,000 of in-house re-piping when a 単独 septic tank is replaced by a 合併処理浄化槽, a septic upgrade rather than a mains hookup — get ≥2 quotes) |
| 井戸 (well) → 上水 conversion | est. ¥500,000–¥1,500,000 (contractor range, not from a price source; depends on the distance to the water main and the utility's connection charge — get quotes) |

---

## Cost benchmarks (JP 2026)

| Item | Cost (JPY) |
|---|---:|
| 司法書士 (judicial scrivener, residential transfer; est.; 日司連 survey average 56,678円 for a sale transfer of land + building assessed at 1,000万円, 94,887円 when the scrivener also prepares an identity-verification report (本人確認情報) on a seller they have not met; 2024 data, source [日司連 報酬アンケート](https://www.shiho-shoshi.or.jp/cms/wp-content/uploads/2024/11/2a2e2c594bc4cd9ff2ca0f6d916db85e.pdf) — rates/figures may have changed since) | ¥50,000–¥150,000 |
| 仲介手数料 (agent commission, max statutory; 低廉な空家等 at 800万円 or less: up to 30万円 × 1.1 (2024 data, source [MLIT](https://www.mlit.go.jp/tochi_fudousan_kensetsugyo/const/content/001749923.pdf) — rates/figures may have changed since)) | 3 % + ¥60,000 + 消費税 |
| 印紙税 (stamp duty, ¥10M–¥100M sale contract; reduced rate for contracts made by 2027-03-31, standard ¥20,000–¥60,000; 3-year extension in the FY2027 tax outline, NOT enacted; 2026 data, source [NTA No.7108](https://www.nta.go.jp/taxes/shiraberu/taxanswer/inshi/7108.htm) + [NTA No.7140](https://www.nta.go.jp/taxes/shiraberu/taxanswer/inshi/7140.htm) + [令和9年度税制改正大綱](https://storage2.jimin.jp/pdf/news/policy/214884_1.pdf)) | ¥10,000–¥30,000 |
| 不動産取得税 (land + residential buildings, until 2027-03-31, 宅地等 on ½ 評価額; non-residential buildings 4 %; 3-year extension in the FY2027 tax outline, NOT enacted; 2026 data, source [東京都主税局](https://www.tax.metro.tokyo.lg.jp/kazei/real_estate/fudosan) + [令和9年度税制改正大綱](https://storage2.jimin.jp/pdf/news/policy/214884_1.pdf)) | 3 % × 評価額 |
| 登録免許税 (land 1.5 %; building 0.15–0.3 %; 2026 data, source [NTA No.7191](https://www.nta.go.jp/taxes/shiraberu/taxanswer/inshi/7191.htm)) | reduced rates until 2029-03-31 (land) / 2027-03-31 (building) |
| 建物状況調査 (既存住宅状況調査 — home inspection; the fee varies with property size and inspector — get quotes; inspectors can be found through the search pages listed by [MLIT](https://www.mlit.go.jp/jutakukentiku/house/kisonjutakuinspection.html)) | from about ¥60,000 (2024 data, source [MLIT 建物状況調査活用の手引き](https://www.mlit.go.jp/tochi_fudousan_kensetsugyo/const/content/001735147.pdf), April 2024 — rates/figures may have changed since) |
| 火災保険 (fire ins. 5-yr lump for ¥30M structure; est., not calibrated against published premiums: [GIROJ](https://www.giroj.or.jp/ratemaking/fire/) computes fire reference pure rates (参考純率) by building structure and location but does not publish them, and each insurer sets its own loading — compare quotes) | ¥30,000–¥80,000/yr equivalent |
| 地震保険 add-on (varies by 都道府県; computed for the maximum cover on a ¥30M structure, ¥30M × 50 % = ¥15 M: 7,300円–41,100円 per 1,000万円 × 1.5 = ¥10,950–¥61,650, before 10–50 % discounts; 2026 data, source [MOF 基本料率](https://www.mof.go.jp/policy/financial_system/earthquake_insurance/standard_premiums.html) + [MOF 地震保険](https://www.mof.go.jp/policy/financial_system/earthquake_insurance/jisin.htm)) | ¥10,950–¥61,650/yr |
| 管理費 (condo monthly admin fee; est. range; national average 11,503円 per unit excluding parking-fee transfers, 2023 data, source [MLIT 令和5年度マンション総合調査](https://www.mlit.go.jp/jutakukentiku/house/content/001750161.pdf) — rates/figures may have changed since) | ¥10,000–¥40,000/mo |
| 修繕積立金 (sinking fund, condo monthly; est. range; national average 13,054円 per unit, and 47.1 % of condos use a stepped-increase plan (段階増額積立方式); 2023 data, source [MLIT 令和5年度マンション総合調査](https://www.mlit.go.jp/jutakukentiku/house/content/001750161.pdf) — rates/figures may have changed since) | ¥10,000–¥30,000/mo (often stepped up over time) |
| Akiya renovation (interior+system, 100 m² wood; est., not calibrated against a published cost survey — get contractor quotes after a 既存住宅状況調査) | ¥5M–¥15M typical |
| Akiya full structural rebuild (est., not calibrated against a published cost survey — get contractor quotes) | ¥15M–¥30M |
| Demolition (100 m² wood; est., not calibrated against a published cost survey — get contractor quotes) | ¥1.5M–¥3M |
| **Total transaction cost (buyer side, residential; est.: the commission alone at ¥50 M is (¥50 M × 3 % + ¥60,000) × 1.1 = ¥1,716,000 = 3.4 % (computed); registration and acquisition taxes, 司法書士, stamp duty and loan fees make up the rest)** | **~6–10 % of price** |

## Active fiscal incentives (2025–26)

- **【フラット35】(Flat 35)** — JHF (住宅金融支援機構) long-term fixed-rate residential mortgage; **Flat 35 S(ZEH)** offers ~1.0 % rate reduction first 5 years for ZEH (zero-energy housing) certified properties combined with 長期優良住宅 (long-life housing). Q3 2025 applications +50.7 % YoY (14,223 vs 9,440; 2025 data, source [JHF release 28 Oct 2025](https://www.jhf.go.jp/files/topics/8314_ext_20_0.pdf)); Jul–Sep 2026 applications 8,619 (preliminary), 60.6 % of the Jul–Sep 2025 level (2026 data, source [JHF release 30 Oct 2026](https://www.jhf.go.jp/files/topics/8799_ext_20_0.pdf)). ([JHF flat35](https://www.flat35.com/), [JHF Flat35 S(ZEH)](https://www.flat35.com/loan/lineup/flat35s_zeh/index.html))
- **Flat 50** — JHF pilot 50-year fixed-rate; expanding nationwide 2026
- **住宅ローン控除 (mortgage tax deduction)** — 0.7 % of outstanding balance × 13 years (qualifying new ZEH/long-life), capped per category
- **子育てエコホーム支援事業** — household-with-children + young-couple grants for energy-efficient new build / renovation: up to ¥1M new, ¥600K renovation (FY2024 ongoing 2025–26 reapply)
- **空き家バンク (akiya bank)** — municipal-level akiya databases + grants. Discoverable via `https://www.akiya-athome.jp/` (LIFULL aggregator) and individual 自治体 sites
- **既存住宅 リフォーム補助金** — 都道府県 + 市町村 retrofit grants (耐震補強 ¥1M–¥1.5M typical; 省エネ retrofit ¥500K–¥1.2M)
- **耐震診断 + 耐震改修 補助金** — pre-1981 buildings: 耐震診断 ¥30K–¥60K cost, ~50–100 % subsidized; retrofit subsidy ~¥500K–¥1.5M depending on 自治体

## Common listing platforms

- **SUUMO** (Recruit) — broadest national coverage
- **at home / アットホーム**
- **HOME'S / LIFULL HOME'S**
- **Yahoo!不動産**
- **REINS Market Information** (aggregated public view of agent-only system) — `http://www.reins.or.jp/`
- **GaijinPot Apartments**, **RealEstate.co.jp** (English / foreigner-friendly)
- **空き家バンク** — municipal sites + LIFULL akiya aggregator

## Caveats unique to JP

- **The 1981 (新耐震) and 2000 (改正) seismic-standard watersheds are the single most material data points** in build-year diligence — confirm 建築確認 date, not 完成 date
- **Akiya cheapness is real, but liability + renovation cost + remoteness usually offset purchase savings** — verdict: only pursue with a local 工務店 (kōmuten) on side and confirmed end-use plan (residence vs minpaku vs demolition)
- **Condos lose 評価額 over decades** unlike European apartments — wood-frame accounting life 22 years (now 30 for new), RC 47 years; structural value approaches 0 by mid-life
- **Foreigner mortgages**: PR or 5+ years JP income history typical; some banks (Shinsei, SMBC Trust, Tokyo Star, Aozora) offer non-resident loans at 50–60 % LTV with JP guarantor
- **重要事項説明** is mandatory but reads as legalese; insist on written translation if not Japanese-fluent — agents are not required to translate
- **相続 (succession) for foreign heirs**: no English-language wills for JP property recognised by 法務局; use 公正証書遺言 (notarized JP will) prepared by 公証人; 2024 mandatory inheritance registration heightens stakes
- **Minpaku regulation is multi-layer**: national (180-day ceiling) + 特区 (closed to new entrants in Ōsaka since 2026-05-29) + municipal (art.18 条例, which may set zero days for new filings since the 2026-07-15 technical advice) — verify ALL three before buy
- **管理費 + 修繕積立金 trajectory**: older condos see 修繕積立金 rise sharply once 大規模修繕 cycle hits — request 長期修繕計画書 (long-term repair plan) for any condo > 10 years old
- **重要土地等調査法 注視区域**: residential ownership not blocked; in 特別注視区域 the contract parties must file a notification for an ownership transfer (art. 13, seller and buyer both file before the contract; only land per 筆 or buildings per 個 of 200 m² or more, 施行令 4条; non-filing up to 6 months 拘禁刑 or ¥1M fine, art. 26; 2026 data, source [e-Gov 503AC0000000084](https://laws.e-gov.go.jp/law/503AC0000000084) + [内閣府 届出について](https://www.cao.go.jp/tochi-chosa/todokede.html)); in 注視区域 the state investigates land use and can issue 勧告/命令 against 機能阻害行為 — check 内閣府 designated zones map. **Enacted, not yet in force**: 令和8年法律第96号, passed by the House of Councillors on 2026-12-11 and promulgated 2026-12-18. In new 規制区域 (特別注視区域 within about 1,000 m of defence facilities, SDF and US-forces alike, or 海上保安庁 facilities exposed to hard-to-detect drone attack, or on unmanned border islands) every ownership transfer will need the Prime Minister's prior permit, regardless of nationality and with no area minimum; an unpermitted transfer has no effect and cannot be registered; inheritance (which passes at death), bequests or 相続分 transfers to heirs and estate partitions fall outside the permit; leases and other use rights must be notified within 15 days; buyers tied to a foreign government or military are refused in principle; unpermitted deals up to 3 years 拘禁刑 or ¥3M fine; most provisions in force on a 政令 date within 1 year 6 months of promulgation, so by about 2028-06-18 (computed) (2026 data, source [内閣府 第222回 国会提出法案](https://www.cao.go.jp/houan/222/index.html) + [法案概要 PDF](https://www.cao.go.jp/houan/pdf/222/222_1gaiyou.pdf) + [新旧対照表 PDF](https://www.cao.go.jp/houan/pdf/222/222_1shinkyu.pdf); status checked 2026-12-22, [衆議院 議案審議経過](https://www.shugiin.go.jp/internet/itdb_gian.nsf/html/gian/keika/1DE36CA.htm)) ([提言 PDF](https://www.cas.go.jp/jp/seisaku/symbiotic_society/gaikokujin_tochishutoku/kaisai-jokyo/dai5/teigen.pdf))
- **国土利用計画法 事後届出 (Act 92/1974 — 昭和49年法律第92号)**: a buyer acquiring land ≥2,000 m² (市街化区域) / ≥5,000 m² (other 都市計画区域) / ≥10,000 m² (outside 都市計画区域) files the 利用目的 (use purpose) + price within 2 weeks of contract, **via the 市町村長 (municipality)** to the prefectural governor; the governor reviews the use purpose and may issue a **勧告 (recommendation)** if it conflicts with the land-use plan. Pre-acquisition notification (事前届出) applies only in designated 監視区域. **Applies to all buyers regardless of nationality — foreign buyers are not exempt and not specially gated**; a 2026-04-01 施行規則 amendment merely *records* a corporate acquirer's representative nationality (data capture, not an approval gate). Source: [e-Gov 法令検索 349AC1000000092](https://laws.e-gov.go.jp/law/349AC1000000092) · [MLIT 土地取引規制制度](https://www.mlit.go.jp/totikensangyo/totikensangyo_tk2_000019.html)
- **農地法 §3 (Act 229/1952 — 昭和27年法律第229号)**: acquiring ownership/lease of 農地 (farmland) requires **農業委員会 (agricultural committee) permission** — without it the contract is **void**; acquirer must farm essentially all the land (≥150 days/yr farming engagement). **Land-type-specific, not nationality-specific** — standards contain no nationality bar; a foreigner meeting the farming-utilisation conditions can be approved. Since 2023-09-01 the application form *records* nationality (data capture, not a foreigner-only gate). For rural plots also expect a 非法定 (non-statutory) **近隣説明会 (community-explanation meeting)** + local-consent practice under 都市計画法 §29/§33 + 市町村開発条例 — meetings are routine; a foreigner-only "justification hearing" is **not a statutory requirement** and would, if applied, be a discrimination concern, not a legal step. Source: [e-Gov 法令検索 327AC0000000229](https://laws.e-gov.go.jp/law/327AC0000000229) · [MAFF 農地をめぐる事情](https://www.maff.go.jp/j/keiei/koukai/wakariyasu.html)
- **借地権 (leasehold) vs 所有権 (freehold)**: 借地権 ~30–40 % est. price reduction vs 所有権 equivalent; 旧法借地権 (pre-1992) has stronger tenant protection but is muddier on inheritance
- **建ぺい率 (kenpeiritsu — building coverage)** + **容積率 (yōseki-ritsu — FAR)** zoning: rebuild rights may be smaller than current footprint if 既存不適格 (legally non-conforming) — material for plot-only / rebuild scenarios
- **円安 currency exposure**: foreign-denominated buyers riding a strong-USD/EUR wave should hedge purchase + ongoing tax bills

## Reddit / forum sources

- **r/japanlife** — most active expat community, real ownership posts
- **r/movingtojapan** — pre-relocation
- **r/JapanFinance** + wiki at `https://wiki.japanfinance.org/` — best English-language tax + mortgage primer; high-quality
- **Tokyo Cheapo** — `https://tokyocheapo.com/`
- **Real Estate Japan blog** — `https://resources.realestate.co.jp/`
- **Plaza Homes blog** — `https://www.realestate-tokyo.com/news/`
- **Housing Japan blog** — `https://housingjapan.com/blog/`

## Verification authorities

| Authority | When to call |
|---|---|
| **法務局 (Hōmukyoku — Legal Affairs Bureau)** | 不動産登記簿 verification, ownership + 抵当権 (mortgage liens) |
| **市役所 / 町村役場 — 課税課** | 固定資産税評価額, 固定資産税納税証明 |
| **市役所 / 町村役場 — 都市計画課** | 用途地域, 建ぺい率/容積率, 市街化区域/調整区域, 都市計画税 applicability |
| **市役所 / 町村役場 — 上下水道課** | Mains coverage, connection cost |
| **市役所 / 町村役場 — 建築指導課** | 建築確認 history (pre/post 1981), 既存不適格 status |
| **保健所 (hokenjō)** | 民泊 license verification + 旅館業 license |
| **国税庁 + 税務署** | 路線価, 確定申告, 譲渡所得 |
| **司法書士 (judicial scrivener)** | Final transfer, registration filing |
| **宅地建物取引士 (takken-shi)** | 重要事項説明 — must be explained by licensed agent in person |
| **全国宅地建物取引業協会連合会 (ハトマーク)** + **全日本不動産協会 (ウサギマーク)** | Agent licensing verification |
| **マンション管理組合** (for condos) | 修繕積立金 status, 長期修繕計画, 大規模修繕 history |
| **内閣府 — 重要土地等調査法担当** | 注視区域 / 特別注視区域 designation check |

## Quirks to know

- **木造 (mokuzō — wood-frame)** statutory accounting life: 22 yrs (legacy) / 30 yrs (post-1989 typical); **鉄筋コンクリート造 (RC)**: 47 yrs (residential); **重量鉄骨造 (heavy steel)**: 34 yrs — these are tax depreciation lives, NOT physical longevity
- **新築 (shinchiku — brand new)** vs **築浅 (chiku-asa — recently built)** vs **中古 (chūko — secondhand)**: language matters; new-build premium is real but evaporates in 5–10 years for wood
- **Three different value concepts** for the same parcel:
  - **公示地価 (kōji chika)** — MLIT official, 1 Jan reference, ~26,000 sites
  - **路線価 (rosenka)** — NTA, ~80 % of 公示地価, used for inheritance/gift
  - **固定資産税評価額 (kotei shisanzei hyōkagaku)** — municipal, ~70 % of 公示地価, used for fixed-asset tax (revalued every 3 years; latest cycle 2024)
  - **実勢価格 (jissei kakaku)** — actual market, sometimes 1.0–1.5× 公示地価 in hot Tokyo wards
- **借地権 (shakuchiken — land leasehold)** vs **所有権 (shoyūken — freehold)**: confirm on 登記簿; 借地権 has 30–60 yr typical original term; renewal may demand 更新料 ~5–10 % land value
- **建ぺい率 / 容積率 over-build (既存不適格)**: previously legal builds may exceed current zoning — rebuild allowed only at smaller footprint
- **マンション 大規模修繕 cycle**: every ~12–15 years; if 修繕積立金 fund inadequate at the time, owner-association levies 一時金 (one-time assessment) — material risk for older condos
- **隣地境界確認 (adjacent boundary confirmation)**: many JP parcels lack clean modern survey; 確定測量図 (definitive survey diagram) recommended pre-purchase, ~¥300K–¥800K
- **道路幅員 (road width) + 接道義務 (frontage obligation, 2 m on 4 m+ road)**: 既存不適格 frontage may block rebuild — checked at 建築指導課
- **民法・不動産登記法改正 (Act 24/2021) — two separate clocks**: new owners must register an inherited property within **3 yr** of knowing of the acquisition (mandatory since **2024-04-01**; penalty up to **¥100,000**, 不登法164①; pre-2024 inheritances backstop **2027-03-31**), and owners must register an **address change within 2 yr** — that limb is **IN FORCE only since 2026-04-01**, not 2024 (penalty up to **¥50,000**, 不登法164②; pre-2026 changes backstop **2028-03-31**) ([法務省](https://www.moj.go.jp/MINJI/minji05_00599.html), 2026-08-07 verified)

## Source URL templates

| Source | URL |
|---|---|
| MLIT 不動産価格指数 | `https://www.mlit.go.jp/totikensangyo/totikensangyo_tk5_000085.html` |
| MLIT 不動産情報ライブラリ (旧 不動産取引価格情報検索) | `https://www.reinfolib.mlit.go.jp/realEstatePrices` |
| MLIT 公示地価 | `https://www.reinfolib.mlit.go.jp/landPrices` |
| NTA 路線価 | `https://www.rosenka.nta.go.jp/` |
| REINS Market Information | `http://www.reins.or.jp/` |
| 国土交通省ハザードマップポータル | `https://disaportal.gsi.go.jp/` |
| J-SHIS 確率論的地震動予測地図 | `https://www.j-shis.bosai.go.jp/` |
| 気象庁 (JMA) | `https://www.jma.go.jp/` |
| 法務局 (Hōmukyoku) | `https://houmukyoku.moj.go.jp/homu/` |
| 登記情報提供サービス | `https://www1.touki.or.jp/` |
| 国税庁 (NTA) | `https://www.nta.go.jp/` |
| 観光庁 民泊制度ポータル | `https://www.mlit.go.jp/kankocho/minpaku/` |
| 内閣府 重要土地等調査法 | `https://www.cao.go.jp/tochi-chosa/` |
| 法務省 不動産登記法改正 | `https://www.moj.go.jp/MINJI/minji05_00343.html` |
| 法務省 相続登記・住所変更登記 義務化 | `https://www.moj.go.jp/MINJI/minji05_00599.html` |
| MLIT 空家特措法 | `https://www.mlit.go.jp/jutakukentiku/house/jutakukentiku_house_tk3_000035.html` |
| MLIT 道路交通センサス | `https://www.mlit.go.jp/road/census/r3/` |
| 住宅金融支援機構 / Flat 35 | `https://www.flat35.com/` |
| 住宅性能評価・表示協会 | `https://www.hyoukakyoukai.or.jp/` |
| Bank of Japan | `https://www.boj.or.jp/` |
| SUUMO | `https://suumo.jp/` |
| at home | `https://www.athome.co.jp/` |
| HOME'S / LIFULL | `https://www.homes.co.jp/` |
| Yahoo!不動産 | `https://realestate.yahoo.co.jp/` |
| GaijinPot Apartments | `https://apartments.gaijinpot.com/en/rent` ❌ DEPRECATED — primary source removed; verify with GaijinPot Housing (commercial listings aggregator, not a government source) |
| LIFULL 空き家バンク aggregator | `https://www.akiya-athome.jp/` |

## Status

✅ **Fully populated** as of 2026-05-01.
**Coverage check**: pricing, traffic, tax, rental, work, risks, mains all anchored in MLIT / NTA / 法務局 / 国税庁 / J-SHIS / JMA / BoJ primary sources with date-stamped numerics + transparent computations.
**Confidence**: **HIGH** for cadastre/seismic-standard/national-tax/transaction-cost (all 国税庁 + MLIT primary, multi-source corroborated). **MEDIUM** for current akiya market dynamics (highly local, 1,700+ municipalities — start with municipal akiya bank for parcel-level), municipal-level minpaku rules (per-ward overlay on top of the national 180-day cap, which an art.18 条例 may cut to zero days for new filings since the 2026-07-15 technical advice; Tokyo ward 条例 change between Oct 2026 and Jan 2027; verify via 保健所), and condominium 修繕積立金 trajectory (per-building, requires 管理組合 financials review).
**Last verified**: 2026-08-07 (the two `--price` MLIT primary-source bullets re-verified 2026-09-18 — 不動産情報ライブラリ replaced the 土地総合情報システム from 1 Apr 2024; the YoY figure was replaced on 2026-12-01 by MLIT's April 2026 index). BoJ policy-rate path and 重要土地等調査法 notification duty re-verified 2026-09-24 in the October regwatch wave; Flat 35 figures not re-checked. Finance / rental / tax tracker entries re-checked 2026-09-24 (November regwatch wave, run early; see shared/regulatory-watch.md). Finance / rental / risks / tax tracker entries re-checked 2026-10-21 (December regwatch wave, run early; see shared/regulatory-watch.md). `--rental` minpaku overlay (2026-07-15 zero-day advice, Kyoto, Ōsaka, Tokyo wards) and `--tax` transaction-tax rows plus the inheritance-valuation notes re-verified 2026-10-21 (sources inline; Tokyo-ward limbs partly secondary, flagged in place). `--rental` Tokyo-ward limbs for 渋谷区, 港区, 中野区 and 新宿区's current rule re-verified 2026-10-28 against ward and ward-assembly sources (中野区 amendment passed 2026-10-16, in force 2027-04-01).

### Per-section verification (overrides playbook-level date)

| Section | Last verified | Verifier | Notes |
|---|---|---|---|
| Cost benchmarks (JP 2026) | 2026-12-01 | 2026-12-01 maintenance run | Registration, stamp-duty and commission rows confirmed against 国税庁 and MLIT. The earthquake-insurance range is recomputed from the MOF rate table, condo fees are anchored to MLIT's 2023 マンション総合調査 averages, scrivener fees to the 2024 日司連 survey and the home-inspection cost to MLIT's April 2024 guide figure (about ¥60,000 and up); the renovation, demolition and fire-insurance ranges are marked as estimates. |

## Extension TODOs (deepen on first real run)

- [ ] Per-都道府県 路線価 extraction tooling (NTA publishes annual JSON-ish PDF maps July)
- [ ] 23-ward minpaku ordinance scrape (each Tokyo 区 has its own 条例; priority — ward rules change between Oct 2026 and Jan 2027, see the Tokyo entries in shared/regulatory-watch.md)
- [ ] 自治体 akiya bank aggregator (LIFULL covers ~700+; ~1,000 municipalities still self-host)
- [ ] 1981 vs 2000 build-era flag automation from the 確認済証交付年月日 (fallback: the registry's 表題登記 date with MLIT's 1981-12-31 / 1983-05-31 cut-offs)
- [ ] 重要土地等調査法 注視区域 polygon overlay (内閣府 publishes zone maps as PDF; geocoding TODO)
- [ ] 浄化槽 vs mains sewer signal extraction from listing 重要事項説明 boilerplate
- [ ] 旧法借地権 vs 新法借地権 inheritance complications playbook

## Update history

- **2026-12-01** — Maintenance run: closed Cost benchmarks (JP 2026); still open `--price`, `--tax`, `--rental`, `--work=<profession>`, `--risks`, `--mains`.
