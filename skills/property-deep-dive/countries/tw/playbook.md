# 中華民國 / Taiwan 🇹🇼 — Property Due-Diligence Playbook

ISO2: `tw`. Status: ✅ Fully populated (researched 2026-05).

> Scope note: this playbook describes the legal-administrative framework as it operates from Taipei (中華民國 / Republic of China legal system). It does not take a position on cross-strait sovereignty.

## Country profile

- **郵遞區號 (postal code)**: 3+2 (or 3+3) digits. 3-digit base = 直轄市/縣市/鄉鎮市區 cluster (e.g., `100` 中正區 Taipei, `110` 信義區 Taipei, `220` 板橋區 New Taipei, `404` 北區 Taichung, `800` 新興區 Kaohsiung); the additional 2 digits (`100-01` etc.) refine to 里 (li) / 鄰 (lin). Format guide: 中華郵政 `https://www.post.gov.tw/post/internet/Postal/`
- **Admin levels**:
  - 6 直轄市 (special municipalities): 臺北市 / 新北市 / 桃園市 / 臺中市 / 臺南市 / 高雄市
  - 13 縣 (counties) + 3 市 (provincial cities — 基隆/新竹/嘉義)
  - Below: 鄉/鎮/縣轄市/區 (townships/districts) → 里 (li) → 鄰 (lin)
  - 福建省 (Lienchiang/Kinmen) and 連江縣 (Matsu) operate under same framework with frontier-zone overlays
- **Currency**: TWD (NT$). 1 EUR ≈ 33–35 TWD; 1 USD ≈ 31–33 TWD (variable Q1 2026)
- **Languages**: 國語 / 華語 (Mandarin Chinese) — official; 臺語 (Taiwanese Hokkien), 客語 (Hakka), 原住民族語 (Indigenous languages) recognised under 國家語言發展法 2019
- **Cadastre**: **內政部地政司 (Department of Land Administration, MOI)** — central authority. Per-county/city operations at **地政事務所 (Land Office)**. 32 land offices nationwide.
  - Online portal: **內政部不動產資訊平台** `https://pip.moi.gov.tw/`
  - Land registry: **地籍圖資網路便民服務系統** (cadastral map-and-data public service system, 內政部地政司 — free, no login; address/parcel/coordinate lookup, area, 公告土地現值 and 公告地價) `https://easymap.land.moi.gov.tw/Home`
  - Real-price disclosure: **不動產交易實價查詢服務網** `https://lvr.land.moi.gov.tw/`
- **Identifiers**:
  - 地號 (parcel number) — formatted as 鄉鎮市區 + 段 + 小段 + 地號 (e.g., 信義段三小段 0123-0000)
  - 建號 (building number) — separate from parcel; condos have 主建物 + 共有部分 + 附屬建物 split
  - **所有權狀** (ownership certificate) — paper title issued at 地政事務所 transfer
- **Title concept**: 所有權 (freehold) is the dominant form. 地上權 (superficies / surface right, typically 50–70 years) is used for some new BOT-style developments — material price discount and finite end-of-life value. 所有權 is what most listings advertise; 地上權 must be flagged separately on 不動產說明書.
- **Recent reforms**:
  - **房地合一稅 2.0** (Real-Estate Combined Tax 2.0) — effective 2021-07-01 (Income Tax Act §4-4, §14-4 to §14-8). Tightens short-term holding penalty (45 % <2 yrs / 35 % 2–5 yrs / 20 % 5–10 yrs / 15 % >10 yrs), closes profit-via-corporation loopholes, applies to land + building combined gain. ([MoF source](https://www.mof.gov.tw/multiplehtml/2074))
  - **房屋稅 2.0** (House Tax 2.0) — effective 2024-07-01 (taxable from FY2025, first bills May 2025). 多屋族 (multi-home owners) taxed 2.0–4.8 % on non-self-use, nationally aggregated (was 1.5–3.6 % with per-municipality counting). Self-use cap ≤3 homes nationwide at 1.0–1.2 %. ([MoF source](https://www.mof.gov.tw/house/multiplehtml/41e7424fa26e4d41905ed1800fd9fabc); [Act amendment 2024-01-03](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340102))
  - **平均地權條例修正** (Equalization of Land Rights Act amendment) — promulgated 2023-02-08; pre-sale and 私法人 provisions effective 2023-07-01 (Executive Yuan order of 2023-06-09). Tightens 預售屋 (pre-sale) contract transfer (§47-4: a pre-sale or new-build contract signed from 2023-07-01 may not be assigned or resold except to a spouse, lineal relatives or second-degree collateral relatives, or in MOI-announced special cases approved by the local authority — fine NT$500K–3M per unit, §81-3 ¶1), introduces 私法人 (private legal entity) residential-purchase approval requirement (§79-1), and bans speculation under §47-5 (spreading false price information, staged or colluding transactions, illegal sales or continuous buying / marked-up resale that disrupts market order) — fine NT$1M–50M per unit or parcel, repeatable if not corrected (§81-3 ¶2, in force from promulgation) (2026-10-23 verified). ([MOI source](https://www.moi.gov.tw/News_Content.aspx?n=4&s=281267); [§81-3 — MOJ law database](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=D0060009&flno=81-3))
  - **臺灣地區與大陸地區人民關係條例 §69** — PRC nationals' real-estate ownership: case-by-case 內政部 approval; max 1 residential per person; 5-year hold/sale lock; banned in defense-sensitive zones. Tightened review since 2024. ([MOI source](https://www.moi.gov.tw/News_Content.aspx?n=8&s=14670))
  - **氣候變遷因應法 (Climate Change Response Act)** — effective 2023-02-15, replacing 溫室氣體減量及管理法. Net Zero 2050 statutory goal; 碳費 (carbon fee) collection from 2024; relevant to building energy code (建築技術規則 has been progressively tightening insulation + façade requirements). ([Climate Change Response Act — MOJ law database](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=O0020098))

## Section: `--price`

### Primary sources

- **內政部不動產交易實價查詢服務網 (Real-Price Registration / Real Estate Information Platform)** — mandatory transaction-price disclosure since 2012-08, individual-address resolution since **2021-07** (Real-Price Registration 2.0). Surveys actual closed transactions (NOT listings).
  - Portal: `https://lvr.land.moi.gov.tw/`
  - Data download (open data): `https://plvr.land.moi.gov.tw/DownloadOpenData`
  - Update cadence: monthly batches; 30-day disclosure deadline post-transfer
  - Coverage: 買賣 (sale-purchase) + 租賃 (lease) + 預售屋 (pre-sale)
- **內政部不動產資訊平台 (MOI Real Estate Information Platform)** — index series, 房價負擔能力指標 (housing affordability index), regional price stats
  - Portal: `https://pip.moi.gov.tw/`
- **公告土地現值 / 公告地價 (announced land present value / announced land value)** — set by 直轄市/縣市 政府: 公告土地現值 every 1 January (平均地權條例 §46), 公告地價 re-set every 2 years (每二年, §14). 公告土地現值 is the 土地增值稅 base, 公告地價 the 地價稅 base. MOI targets 公告土地現值 at 90 % of market (市價9成); in Taichung the 2026 公告土地現值 average 91.05 % of market while 公告地價 sit at 10.04 % (2026 data, Taichung City Government) — other cities differ, check the local 地政局 release.
  - Portal: `https://lvr.land.moi.gov.tw/` → 公告現值/地價 search
- **房屋現值 (assessed house value)** — set by local 稅捐稽徵處 (local tax authority); base for 房屋稅 (house tax). est. ~20–40 % of market value (significant gap; varies materially by municipality and build era — verify the actual 評定現值 on the 房屋稅 bill / 稅捐稽徵處 for a specific unit; House Tax 2.0 reform did NOT raise the underlying 評定現值 directly — it raised the rate).
- **內政部營建署 (Construction and Planning Agency)** statistics on 住宅供需資訊 (housing supply/demand): `https://www.cpami.gov.tw/`

### Listing platforms (consumer-facing)

- **591房屋交易** — `https://www.591.com.tw/` — dominant: rentals, sale, pre-sale; URL pattern e.g. `https://sale.591.com.tw/home/house/detail/2/<id>.html`
- **樂屋網 (Rakuya)** — `https://www.rakuya.com.tw/`
- **好房網 (HouseFun)** — `https://www.housefun.com.tw/`
- **信義房屋 / 永慶房屋 / 住商不動產 / 太平洋房屋 / 21世紀** — major brokerage chains, each with own listings portal:
  - 信義房屋 `https://www.sinyi.com.tw/`
  - 永慶房屋 `https://buy.yungching.com.tw/`
  - 住商不動產 `https://www.hbhousing.com.tw/`
- **DDproperty Taiwan** — `https://www.ddproperty.com/zh-tw/` — English UI partial
- **Foreigner-friendly English platforms**: limited; main route is 591 + brokerage chains. **Sinyi Realty no longer operates an English front-end** — `en.sinyi.com.tw` no longer resolves and both `/en` and `/english` no longer exist on the live Chinese site [sinyi.com.tw](https://www.sinyi.com.tw/) (2026-09-18 verified). Budget for a Chinese-reading agent or translator.

### Premium-area benchmarks (Q1–Q2 2025 reference, MOI 實價登錄 + 信義/永慶 房價指標)

| District / area | 2025 trend | Sale price (TWD/坪 — 1 坪 ≈ 3.306 m²; ~per m² in parens) |
|---|---|---:|
| 臺北市 信義區 (Xinyi, Taipei) | ~+5–8 % YoY | est. 1.0–2.5 M TWD/坪 (≈ 302–756 K/m²) prime |
| 臺北市 大安區 (Daan) | ~+5–8 % | est. 1.1–2.4 M/坪 (≈ 333–726 K/m²) |
| 臺北市 中正區 (Zhongzheng) | ~+4–6 % | est. 0.9–1.8 M/坪 (≈ 272–544 K/m²) |
| 臺北市 中山區 (Zhongshan) | ~+4–6 % | est. 0.8–1.5 M/坪 (≈ 242–454 K/m²) |
| 臺北市 內湖區 (Neihu) | ~+5–7 % (tech corridor) | est. 0.7–1.2 M/坪 (≈ 212–363 K/m²) |
| 新北市 板橋區 (Banqiao) | ~+6–9 % | est. 0.55–0.95 M/坪 (≈ 166–287 K/m²) |
| 新北市 新莊區 / 三重區 | ~+7–10 % | est. 0.45–0.8 M/坪 (≈ 136–242 K/m²) |
| 桃園市 中壢區 / 桃園區 | ~+8–12 % (TSMC + AI corridor heat) | est. 0.30–0.55 M/坪 (≈ 91–166 K/m²) |
| 新竹市 / 新竹縣 竹北市 (Hsinchu Science Park) | ~+10–15 % YoY (highest national heat 2024–25) | est. 0.55–0.95 M/坪 竹北 (≈ 166–287 K/m²); est. 0.65–1.3 M/坪 新竹市 prime |
| 臺中市 西屯區 (七期) | ~+8–12 % | est. 0.55–1.0 M/坪 (≈ 166–302 K/m²) |
| 臺中市 北屯區 / 北區 | ~+7–10 % | est. 0.30–0.55 M/坪 |
| 臺南市 安平區 / 東區 | ~+6–9 % | est. 0.25–0.50 M/坪 (≈ 75–151 K/m²) |
| 高雄市 鼓山區 / 苓雅區 | ~+6–10 % (post-S-curve 半導體 corridor) | est. 0.30–0.65 M/坪 (≈ 91–196 K/m²) |
| 花蓮 / 臺東 (east coast) | mixed; post-2024 quake softness | est. 0.15–0.35 M/坪 (≈ 45–106 K/m²) |

⚠️ All per-坪 ranges above are **est.** ranges synthesized from 信義房價指標 + 永慶房屋市場分析 + 591 listing aggregates Q1–Q2 2025; verify any specific address against 實價登錄 last 12 months same 街/巷 + 大樓.

### Compute

1. Listing price → TWD/坪 = listing price ÷ 主建物坪數. **Critical**: distinguish 主建物 (main building, exclusive) vs 公設坪數 (common-area share, est. often 25–35 % of total registered area on 大樓 condos — a market rule of thumb, not an official statistic; the 建物登記謄本 shows the actual split). 雨遮 (eave) + 屋簷 (cornice) could be registered for buildings whose building permit was applied for before 2018-01-01; for permits applied for from 2018-01-01 (107年1月1日) they can no longer be surveyed or registered, and since 2011-05-01 (100年5月1日) pre-sale standard contracts may not price 雨遮 (Taipei City land administration).
2. Compare to 實價登錄 last 4 quarters, same 路段 / 大樓 / 同棟 → most reliable comp baseline.
3. Compare to 公告土地現值 for 土地增值稅 base (sets the LVIT floor).
4. Cross-check 房屋現值 (house tax base) at 稅捐稽徵處 — reveals official assessed value for House Tax 2.0 calculation.
5. **Trap**: 公設比 (common-area ratio) — older 公寓 (5-floor walk-ups, pre-1985) est. often 5–10 %; newer 大樓 with gym/pool/lobby est. 30–35 % (rules of thumb from listing practice, not an official statistic). A "30 坪" listing with 32 % 公設 = ~20 坪 actually exclusive (computed: 30 × (1 − 0.32) = 20.4). ALWAYS pull 不動產說明書 to see the breakdown.
6. **Trap**: 預售屋 (pre-sale, off-plan) prices est. average ~10–20 % above 新成屋 (new completed) and ~20–35 % above 中古 (resale) at same district (a broker rule of thumb; no official series compares the three) — partially because of forward-pricing build-cost inflation, partially developer margin. 房地合一稅 2.0 since 2021-07 + the 平均地權條例 amendment whose pre-sale transfer limits took effect 2023-07-01 (一百十二年七月一日) tightened pre-sale assignment to curb 紅單 flipping.
7. **Trap**: 違建 (illegal build) — rooftop additions (頂樓加蓋) and balcony enclosures common; in older buildings they are est. sometimes >50 % of the unit (field observation, not a published statistic). 違建 has zero registered value, may be priority demolition target, NOT mortgageable; insist on 建物登記謄本 cross-check vs site visit.

### Trend Q4 2024 → Q1 2026

- House Tax 2.0 took effect 2024-07-01 (113年7月1日); first bills issued 2025-05-01 (114年5月1日). The Ministry of Finance counts rented-out homes on the tax roll at 34.9萬 (349,000) in 2025 and 40.9萬 (409,000) in 2026, while vacant non-self-use homes taxed at the higher rates fell from 113.7萬 to 111.7萬 — the Ministry reads this as owners shifting idle units to the rental market (2026 data, Ministry of Finance)
- 央行 (CBC) successive macroprudential tightening rounds (Jun 2023, Jun 2024, Sep 2024) cooled investor leverage particularly in Taipei + New Taipei; the first easing step, effective 2026-03-20, raised the nationwide 2nd-home LTV cap 50 % → 60 % (CBC release 115年3月19日), followed by 60 % → 70 % from 2026-09-18 (CBC 2026-09-17)
- TSMC + 台積電 supply-chain expansion in 新竹 / 高雄 / 嘉義 / 桃園 → southern + northwest corridor outperforms Taipei core 2024–25
- 2024-04-03 Hualien earthquake (CWA local magnitude 7.1; USGS M7.4): est. localized softness on the east coast and minimal national-level price impact (an assessment, not a measured series)

---

## Section: `--traffic`

### Primary source

- **交通部統計處 (Department of Statistics, MOTC)** — annual + quarterly traffic data
  - Portal: `https://www.motc.gov.tw/en`
  - Statistical yearbook (交通統計要覽): `https://www.motc.gov.tw/ch/home.jsp?id=63&parentpath=0,6`
- **交通部公路局 (Highway Bureau, MOTC)** — provincial highway 省道 + national freeway 國道 traffic
  - Portal: `https://www.thb.gov.tw/`
  - Real-time + 12-hour averages: 公路防救災通報處置系統
- **臺灣高速公路局 (National Freeway Bureau)** — 國道 (national freeways: 國道1號 中山高 / 國道3號 福高 / 國道5號 蔣渭水 / 國道6號 水沙連 etc.)
  - Real-time portal: `https://1968.freeway.gov.tw/`
- **直轄市/縣市 交通局** — municipal road registers (Taipei 交通局 `https://www.dot.gov.taipei/`, Kaohsiung 交通局 `https://www.tbkc.gov.tw/`, etc.)

### Key term

**日交通量 (daily traffic volume)** — measured at 偵測器 (detector loops) on major roads. **小時交通量 (hourly volume)** for peak analysis. Functionally equivalent to AADT.

### Verdict bands (rough)

- 🟢 < 1,000 v/d (quiet 巷弄 / residential lane)
- 🟡 1,000–10,000 v/d (collector road / 次要幹道)
- 🟠 10,000–40,000 v/d (主要幹道 / 省道 inland)
- 🔴 > 40,000 v/d (urban arterial / 國道 / 快速道路 / 環河快速)

### Coarse fallback

OSM `highway` class:
- motorway = 國道 (national freeway)
- trunk = 省道 / 快速公路 (provincial highway / expressway)
- primary = 縣道 + urban arterial
- secondary = 鄉道 / 市區次幹道
- tertiary = 鄰里道路 main
- residential = 生活巷弄

⚠️ Apartment-on-arterial 噪音 is the primary mid-band concern. 二環 (Second Ring) and 高架橋 (elevated highway) noise carries 15–30 m beyond façade. 鼎泰豐-busy night-market lanes have low traffic count but high pedestrian/scooter noise — the count alone misses this.

---

## Section: `--tax`

### Annual property tax — three-layer system

**地價稅 is owed by the owner on the land register on 8/31 (土地稅法 §40); 房屋稅 by the owner on the tax roll at the end of February (房屋稅條例 §6-1, the base date since House Tax 2.0 took effect 2024-07-01).** Bills:

- **地價稅 (Land Value Tax)** — annual, billed November, payable by 11/30
- **房屋稅 (House Tax 2.0)** — annual, billed May (first 2.0 bills May 2025), payable by 5/31
- **地價稅 + 房屋稅** are SEPARATE; the building portion of a parcel is taxed by 房屋稅, the land portion by 地價稅

### 地價稅 (Land Value Tax — 土地稅法 §16-§22)

Base: 課稅地價 (taxable land value) = 公告地價 (re-set every 2 years — 平均地權條例 §14; latest re-set took effect 2026-01-01, the previous one 2024).

| Use | Rate |
|---|---|
| **自用住宅用地** (self-use residential land: ≤300 m² urban / ≤700 m² non-urban; owner, spouse or a lineal relative household-registered there; not rented or used for business; one site per owner + spouse + minor dependants) | **0.2 %** (2‰, 土地稅法 §17) |
| 一般用地 (non-self-use residential, base) | **1 %** progressive lower band |
| 一般用地 (累進稅率 progressive) | up to **5.5 %** at top band |
| 公共設施保留地 | 0.6 % |
| 工業用地 / 加油站 | 1 % |

Source: [財政部稅務入口網 — 地價稅](https://www.etax.nat.gov.tw/etwmain/web/ETW113W/), [土地稅法](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340096).

### 房屋稅 2.0 (House Tax 2.0 — 房屋稅條例, effective 2024-07-01)

Base: 房屋現值 (assessed house value) — set by 直轄市/縣市 不動產評價委員會 every 3 years; revaluation cycle currently being accelerated under House Tax 2.0 to push base toward market rate.

| Use | Rate (House Tax 2.0, post-2024-07-01) |
|---|---|
| **自用住宅 (self-use) — owner + spouse + minor children hold ≤3 homes nationwide; owner, spouse or a lineal relative lives and is household-registered there; not rented or used for business** | **1.2 %**; **1.0 %** if it is the household's only home nationwide and its 房屋現值 is under the local cap (2026 tax year: Taipei 267萬4,200 TWD, New Taipei 234萬8,900 TWD) |
| **4th home onwards (outside the self-use cap)** | **2.0–4.8 %** non-self-use band; each 縣市 sets rates by the owner's nationwide count and every home is taxed at that count's rate (Taipei and New Taipei: 3.2–4.8 %) |
| **公益出租人 (registered subsidized landlord)** | 1.2 % |
| **一般出租 (rented at or above the local standard rent and declared for income tax) or inherited co-owned homes** | **1.5–2.4 %** (was up to 3.6 % before 2.0; the lower band rewards declared rentals) |
| **多屋族 非自住** | **2.0–4.8 %** (was 1.5–3.6 %); aggregated NATIONALLY across all 縣市 (was per-municipality pre-2024) |
| **空置住宅** (vacant / undeclared) | no separate category: taxed in the non-self-use band by nationwide count — e.g. New Taipei 3.2 % (≤2 homes), 3.8 % (3–4), 4.2 % (5–6), 4.8 % (7+) |
| **營業用** (commercial) | 3–5 % statutory (Taipei levies 3 %) |
| **私人醫院/診所/事務所** | 3–5 %, same band as commercial (Taipei 3 %); non-profit 人民團體 use 1.5–2.5 % (Taipei 2 %) |
| **建商餘屋** (developer's unsold homes) | **2–3.6 %** for the first 2 years of house tax; after that the 2–4.8 % non-self-use band (meant to push developers to sell) |

Source: [財政部 — 房屋稅2.0 FAQ](https://www.mof.gov.tw/house/multiplehtml/41e7424fa26e4d41905ed1800fd9fabc), [房屋稅條例 (latest 2024-01-03)](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340102), [住家用房屋供自住及公益出租人出租使用認定標準](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340135), [臺北市稅捐稽徵處 — 2026 single-home cap](https://tpctax.gov.taipei/News_Content.aspx?n=F59FF484C69D07BF&s=615532124996D821), [臺北市稅捐稽徵處 — 2.0 ordinance](https://tpctax.gov.taipei/News_Content.aspx?n=F59FF484C69D07BF&sms=72544237BBE4C5F6&s=9F1BA745B2A79B0F), [新北市稅捐稽徵處 — non-self-use rates](https://www.tax.ntpc.gov.tw/cp-1024-1723-f565a-1.html), [新北市政府公報 — 2026 single-home cap](https://doc2-exthird.ntpc.gov.tw/NTPC_SODPUBLISH/FILE/0000000/PUBLISH/114/3/11436.pdf).

### Example calculations (worked, transparent inputs)

**Example A: 30-坪 (~99 m²) 信義區 condo, market price 30 M TWD, 房屋現值 5 M, 公告地價 of land share 1.5 M, single self-use first home**

- 地價稅 (self-use 0.2 %): 1.5 M × 0.2 % = **3,000 TWD/yr**
- 房屋稅 (self-use 1.2 % — 5 M is above Taipei's 267萬4,200 TWD single-home cap, so the 1.0 % rate does not apply): 5 M × 1.2 % = **60,000 TWD/yr**
- **Total ~63,000 TWD/yr (~1,800–1,910 EUR/yr at 33–35 TWD/EUR)** for self-use 1st home
- *If the same unit is a non-self-use home (e.g. the owner's 4th home)*: Taipei's non-self-use band is 3.2–4.8 % by nationwide count, so 房屋稅 becomes 5 M × 3.2 % = **160,000** to 5 M × 4.8 % = **240,000 TWD/yr**
- *Plus*: ground-rent equivalent in a 50-yr 地上權 product → additional monthly fee, not applicable for 所有權

**Example B: 25-坪 (~83 m²) 板橋區 公寓 (5-storey walkup, no elevator, 1985 build), market price 12 M TWD, 房屋現值 1.2 M, 公告地價 of land share 1.0 M, owner-occupied first home**

- 地價稅 (self-use): 1.0 M × 0.2 % = **2,000 TWD/yr**
- 房屋稅 (全國單一自住 1.0 % — the household's only home, and 1.2 M is under New Taipei's 234萬8,900 TWD cap for 2026): 1.2 M × 1.0 % = **12,000 TWD/yr** (1.2 M × 1.2 % = 14,400 if the household owns another home)
- **Total ~14,000 TWD/yr (~400–425 EUR/yr at 33–35 TWD/EUR)** — older buildings have low 房屋現值 (depreciated), driving low effective rate

### Transaction taxes (one-time)

| Tax | Rate | Base |
|---|---|---|
| **契稅 (Deed Tax — buildings only, paid by buyer)** | **6 %** sale (court-auction purchases included); 4 % 典權; 2 % exchange; 6 % gift; 2 % partition; 6 % adverse possession | 評定標準價格 (assessed building value, NOT market; a lower auction price is used instead) — e.g. Example A: 6 % × 5 M = 300,000 TWD, 1.0 % of the 30 M price |
| **印花稅 (Stamp Duty)** | **0.1 %** on contract value (公定契紙) | contract face |
| **登記費 (Land Registration Fee)** | **0.1 %** | 申報地價 + 房屋現值 |
| **書狀費 (certificate fee)** | NT$80 / certificate (土地或建築改良物權利書狀及申請應用地籍資料規費收費標準 §2, issued under 土地法 §67; [高雄市政府地政局](https://landp.kcg.gov.tw/CP/2673)) | flat |
| **代書費 (Land Administration Agent fee — 地政士)** | est. NT$15,000–NT$50,000 residential (no official fee scale; quotes vary with the work, so get a written quote) | per case, negotiated |
| **仲介服務報酬 (broker commission, max statutory)** | **buyer 1–2 %** + **seller 4 %** typical (market custom, est.), capped at **6 % combined** by the MOI fee standard issued under 不動產經紀業管理條例 §19 | sale price |

Source: [財政部稅務入口網 — 契稅](https://www.etax.nat.gov.tw/etwmain/tax-info/understanding/tax-saving-manual/local/deed-tax/YQZLEmg), [契稅條例](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340105), [印花稅法](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340091), [土地法 §67, §76](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0060001), [不動產經紀業管理條例](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0060066), [內政部 — broker fee cap](https://www.moi.gov.tw/News_toggle3.aspx?n=8362&sms=9015&_CSN=1634&page=2&PageSize=30).

### 土地增值稅 (Land Value Increment Tax — LVIT, paid by SELLER, on land portion only)

Triggered on every land transfer. Base: 漲價總數額 (total appreciation) = current 公告土地現值 − previous-transfer 公告現值 × CPI factor − qualified improvement costs.

| Holding bracket | Rate (general) | Rate (self-use 自用住宅 once-per-lifetime + repeat) |
|---|---|---|
| Tier 1 (≤100 % appreciation vs base) | **20 %** | 10 % (self-use) |
| Tier 2 (100–200 %) | **30 %** | 10 % (self-use) |
| Tier 3 (>200 %) | **40 %** | 10 % (self-use) |

⚠️ 自用住宅 LVIT 10 % rate (土地稅法 §34): land ≤300 m² urban / ≤700 m² non-urban; owner, spouse or a lineal relative household-registered on it; not rented or used for business in the year before sale; usable once per lifetime (一生一次). After that, a repeat sale (一生一屋) still gets 10 % if: ≤150 m² urban / ≤350 m² non-urban; owner + spouse + minor children own no other home; land held ≥6 yrs; owner, spouse or minor child household-registered there and owning the home for 6 continuous years; no rent or business use in the 5 years before sale.

Source: [土地稅法 §9, §28-§40](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340096).

### 房地合一稅 2.0 (Real-Estate Combined Tax 2.0, paid by SELLER, on building + land combined gain — effective 2021-07-01)

Applies to real estate acquired on or after **2016-01-01** (ie. mostly all current transactions). 2.0 reform (for sales from 2021-07-01) lengthened the holding periods that trigger the 45 % and 35 % rates (now ≤2 yrs and 2–5 yrs), taxed companies by holding period like individuals, and brought pre-sale units and certain share deals into scope.

| Holding period (residents — individual) | Rate |
|---|---|
| ≤2 years | **45 %** |
| 2–5 years | **35 %** |
| 5–10 years | **20 %** |
| > 10 years | **15 %** |
| Self-use 自住 (owner, spouse or minor child household-registered, owning and living there ≥6 continuous yrs; no rent/business use in those 6 yrs; once per 6 yrs) | first **4 M TWD** of gain exempt, excess **10 %** |

| Holding (FOREIGN individuals — non-residents) | Rate |
|---|---|
| ≤2 years | **45 %** |
| > 2 years | **35 %** flat (no further taper) |

| 私法人 (private legal entity) | Rate |
|---|---|
| ≤2 years | 45 % |
| 2–5 years | 35 % |
| > 5 years | 20 % (2.0 made companies pay by holding period like individuals; foreign-headquartered companies: 45 % ≤2 yrs, 35 % after) |

Source: [所得稅法 §4-4, §14-4 to §14-8](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340003), [財政部 — 房地合一稅2.0 summary](https://www.mof.gov.tw/singlehtml/127?cntId=68557), [財政部財政史料陳列室 — 房地合一](https://museum.mof.gov.tw/singlehtml/2646203fe1924614b3df4c43bbde02a2?cntId=b7e0a498b02e498c93abd809f6c5a981).

### Inheritance tax (遺產稅) — moderate exposure

Progressive **10 % → 15 % → 20 %** on net estate above exemption. Basic exemption: **13.33 M TWD (single)** + **spouse deduction 5.33 M (FY2025, raised from 4.93 M in FY2024)** + adult dependant 50 K each + minor child increments + funeral 1.38 M (indexed; verify yearly at 國稅局) (2026-05-27 verified, source: [eTax Portal MOF — Exemption and Deduction Table](https://www.etax.nat.gov.tw/etwmain/en/announcement/alien-individual-income-tax/exemption-deduction-table); [NTBT Estate and Gift Tax](https://www.ntbt.gov.tw/English/multiplehtml/a0c8c4ba5dbd4cc882bcc1bc1ef49ffa))

Source: [遺產及贈與稅法](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340072), [財政部國稅局 inheritance briefing](https://admin.taiwan.net.tw/english).

### Future risk

- **House Tax 2.0** roll-out: 房屋現值 (assessed base) revaluation cycles being accelerated 2025–2027 in some 縣市 (current base set in 2024 cycle for many municipalities) — owner can see effective bill jump 1.5–3× even at unchanged rate
- 房地合一稅 third-tier amendment under discussion to align 私法人 short-hold rate with individual; not yet enacted
- **Pre-sale market squeeze**: 平均地權條例 2023-07 reform effectively killed 紅單 (red-slip pre-sale flipping); ongoing enforcement strengthens
- **Foreigner CGT**: 35 % flat (>2 yrs) is significantly stiffer than resident long-term 15–20 % — non-trivial buyer-side consideration

---

## Section: `--rental`

### Long-term residential (出租住宅 / 租賃住宅)

- **租賃住宅市場發展及管理條例** (promulgated 2017-12-27, effective 2018-06-27 — six months after promulgation per §46) — modernized residential lease framework: defines 包租代管 (sub-lease/management) operators, requires registration, and gives income-tax relief to owners who let through a 代管業 or to a 包租業 (§17); the 公益出租人 tier comes from 住宅法 §15, not this act
- **民法 §421–§463-1** — civil-code base of 租賃 contract; a lease may not exceed 20 years (二十年, §449); 1–2 yr terms are est. the common practice (market custom, not a legal rule); the 2-month 押金 (deposit) cap comes from 土地法 §99, not 民法 (see below)
- **內政部不動產資訊平台 — 租金實價登錄** — brokers must report the leases they broker within 30 days of signing (不動產經紀業管理條例 §24-1), and since 2023-09-01 (一百十二年九月一日) a 包租業 must report its sub-leases within 30 days (租賃住宅市場發展及管理條例 §34); a lease signed directly between owner and tenant falls outside both duties, so rent records cover only part of the market. Portal `https://lvr.land.moi.gov.tw/`.
- **Customary tenant payments at signing**:
  - 押金 (deposit): 2 months — statutory cap is **土地法 §99** (Land Act Art. 99), mirrored by 租賃住宅市場發展及管理條例; 民法 §432 covers tenant's duty of care, NOT deposits (2026-05-27 verified, source: [law.moj.gov.tw — 土地法](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0060001), [民法 §432](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=B0000001&flno=432))
  - 仲介費 (agent fee): est. **half-month each side** is common (negotiable; market practice, not a rule); the MOI fee standard issued under 不動產經紀業管理條例 §19 caps the total from both sides at 1.5 months' rent
  - 保證人 (guarantor): often required — 連帶保證 (joint guarantor) or 履約保證金 (performance deposit) substitution
  - 公證費 (notarization): optional but increasingly used for high-rent leases; ~3,000–10,000 TWD
- **Income tax on rental** — personal **綜合所得稅** progressive 5–40 %; without receipts, 43 % of rent is deducted as standard expenses; a **公益出租人** letting to a tenant on a government rent subsidy pays no income tax on the first NT$1.5萬 (15,000) of rent per unit per month (住宅法 §15) (2026 data, Ministry of Finance)
- Yields (Q1 2026, gross — derived ratio of 實價登錄租金 ÷ 實價登錄買賣 price):
  - **臺北市 大安/信義/松山**: **est. 1.8–2.5 %** (yields among lowest in OECD-comparable markets)
  - **臺北市 outer + 新北市 板橋/中和/新莊**: **est. 2.5–3.2 %**
  - **桃園/新竹/竹北 (科技走廊)**: **est. 2.8–3.5 %**
  - **臺中 西屯/北屯**: **est. 3.0–4.0 %**
  - **臺南/高雄 prime**: **est. 3.5–4.5 %**
  - **東部 花蓮/臺東**: **est. 4.0–5.5 %** but illiquid
  - ⚠️ All yield bands above are **est.** rent-÷-price ratios; verify any specific address by pairing the same 街/巷/大樓 rent and sale 實價登錄 records (租金實價登錄 portal cited above) over the last 12 months.

### Short-term rentals (民宿 + 旅館業)

**Three legal pathways**:

| Regime | Statute | Cap | Notes |
|---|---|---|---|
| **民宿 (B&B-style, ≤8 rooms / ≤240 m² combined)** | 民宿管理辦法 (2017 amendment) under 發展觀光條例 | no nightly cap | OWNER-OCCUPIED requirement in many zones; strict zone/use restrictions — only in 風景特定區 / 觀光地區 / 原住民族地區 / 偏遠地區 / 離島地區 / 休閒農業區 / 國家公園 / 非都市土地使用分區. **Forbidden in pure 都市計畫住宅區** unless specific overlay. License at 觀光署 (formerly 觀光局) via 縣市政府觀光局 |
| **旅館業 (Hotel/Inn) + 一般旅館 / 觀光旅館** | 發展觀光條例 §24 + 旅館業管理規則 | no cap | Must register with the local government and hold a 登記證 + 專用標識 before opening (§24). Zoning that permits hotel use (e.g. 商業區/旅館用地) and the 旅館 facility code (fire, accessibility) also apply — check with the city's 都市計畫 and 建管 offices. Hard for residential conversion |
| **公寓大廈管理條例 §15 + 規約** override | n/a | n/a | Owners must use their units as the 使用執照 and the 規約 allow (§15); the 區分所有權人會議 can adopt a 規約 ban on commercial / minpaku-style use — by default with 2/3 (三分之二) attendance and 3/4 (四分之三) of those present (§31); if that quorum is not reached, a reconvened meeting can pass it with 1/5 (五分之一) attendance and a majority of those present unless more than half of all owners object in writing within 7 days (§32); check 規約 BEFORE buying intending STR |

⚠️ **KEY TRAP**: pure 都市計畫住宅區 condos in Taipei/New Taipei/Taichung/Kaohsiung **CANNOT legally operate Airbnb-style STRs**. Most listings on Airbnb in central Taipei marked "Apartment" are operating either (a) without license = illegal — since the 2025-04-02 amendment, fines NT$100K–2M plus a cease order for an unlicensed 旅館 business (發展觀光條例 §55 ¶4; was NT$100K–500K) or NT$100K–1M plus a cease order for an unlicensed 民宿 (§55 ¶5), with repeat fines per violation and water / power cut-off, sealing or demolition if operation continues after the cease order (§55 ¶7) (2026-10-23 verified, [發展觀光條例 §55 — MOJ law database](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=K0110001&flno=55)) + crackdown active 2023-2026 (b) under 民宿 license in zones that don't actually qualify (also illegal). Actually-legal urban STR generally requires 旅館業 license + commercial-zoned building — high barrier.

### Tax + reporting obligations (民宿)

- **Income**: 不動產租賃收入 if traditional lease; **執行業務 / 營業 income** if running 民宿 with services
- **營業稅 (5 % VAT)**: average monthly sales of NT$200K or more → 統一發票 and 5 %; below that the 國稅局 may assess you as a 小規模營業人 at 1 % with no invoices (2026 data, Ministry of Finance)
- **觀光旅館登記證 / 民宿登記證** must be displayed on every Airbnb/Booking/Agoda listing — observably enforced via platform takedowns since 2022 (display rule and takedown practice not confirmed against a primary source on 2026-12-01 — check with 觀光署 at `https://taiwanstay.net.tw/`); posting operating information online for lodging that has no 旅館業 or 民宿 certificate is a separate offence — NT$100K–1.5M plus an order to remove the listing, repeat fines if not removed by the deadline (發展觀光條例 §55-1 as amended 2025-04-02; maximum was NT$300K)
- **觀光署 民宿管理資訊系統**: `https://taiwanstay.net.tw/` — license verification

### Strategic notes

- **Airbnb in Taipei City limits**: assume regulatorily borderline; due-diligence MUST verify 規約 + zoning + license; treat any "passive STR yield" pitch as red flag
- **Legitimate STR routes**: 民宿 in 宜蘭/花蓮/臺東/南投/臺南安平/澎湖/金門/馬祖 destinations are well-trodden; permit timeline 2–6 months
- **Hualien/Taitung post-2024 quake**: tourism-driven recovery; STR pipeline is large but require seismic-retrofit verification

---

## Section: `--work=<profession>`

### Job platforms

- **104人力銀行** — `https://www.104.com.tw/` — dominant; broadest mid-career
- **1111人力銀行** — `https://www.1111.com.tw/`
- **518熊班** — `https://www.518.com.tw/` — entry-level + service sector strong
- **CakeResume / Cake** — `https://www.cake.me/` — tech-leaning, English-friendly, startup-tilt
- **Yourator** — `https://www.yourator.co/` — startup/digital
- **LinkedIn Taiwan** — strong for IT, finance, multinational, English-language
- **公部門徵才** — `https://web3.dgpa.gov.tw/want03front/AP/WANTF00001.ASPX` (civil service) + `https://www.taiwanjobs.gov.tw/` (台灣就業通, MoL public)

### Self-employment regimes

- **小規模營業人** (small-scale operator, average monthly sales under NT$200K): 1 % business tax assessed by the 國稅局 (查定課徵), no 統一發票 (2026 data, Ministry of Finance)
- **營業人** (general business person, average monthly sales of NT$200K or more): 5 % 營業稅 (VAT), 統一發票 (uniform invoice) requirement, double-entry bookkeeping (2026 data, Ministry of Finance)
- **執行業務所得 (professional practice income)**: 律師/會計師/醫師/建築師 etc. — 9305 expense rate by default
- **個人綜合所得稅** progressive **5/12/20/30/40 %** (所得稅法 §5); standard deduction NT$136,000 single for income year 2026, filed May 2027 (NT$131,000 for 2024–2025), itemised alternative (2026 data, Ministry of Finance)
- **勞健保 (Labor + National Health Insurance)**: self-employed enrol via 公會 (professional association) or 國民年金/國保 minimum tier; est. ~NT$1,000–NT$2,500/month at base for labour and health insurance together (a rough band, not a published figure; for calibration, the health-insurance part alone at the lowest 職業工會 grade is NT$915/month for a member without dependants, computed: 29,500 × 0.0517 × 0.6 = 915.09 — 2026 data, [NHIA](https://www.nhi.gov.tw/ch/cp-3277-6c895-2588-1.html); labour-insurance premiums come on top — verify the current grade tables at `https://www.bli.gov.tw/` and `https://www.nhi.gov.tw/`)
- **二代健保補充保費**: 2.11 % surcharge on certain non-salary income types

### Foreign worker visa interface (cross-section to `--visa`)

- **Employment Gold Card (就業金卡)** — 外國專業人才延攬及僱用法 §9: a 4-in-1 work permit + resident visa + ARC + re-entry permit, valid 1–3 years (一年至三年) and renewable; tax discount under §22 (half of salary income above NT$3M left out of taxable income for 5 years, once resident 183+ days in a year). The Gold Card office lists 12 talent fields: Architecture, Arts and Culture, Digital, Economy, Education, Finance, National Defense, Science and Technology, Law, Sports, Biotechnology, Environment (its page text still says "ten"). **No investment requirement.** ([NDC source](https://goldcard.nat.gov.tw/))
- **APRC (Alien Permanent Resident Certificate)** — 5 yrs continuous residence ≥183 d/yr; salary requirement (typically ~2× minimum wage); no investment needed on this route (the investment route is in the next bullet)
- **Investment resident visa (投資居留簽證)** — an investment of at least US$200,000 (20萬美元), backed by an investment approval letter from the central competent authority (BOCA visa requirements); the NT$6 M threshold applies to Hong Kong / Macau residents (NIA). Investment-route APRC (梅花卡): NT$15 M (一千五百萬元) in a business that creates 5+ local jobs for 3 years, or NT$30 M (三千萬元) of central-government bonds held for 3 years (NIA)
- **Plum Blossom Card / 紫梅花卡** — special-talent permanent residence for senior professionals (proof of contribution/recognition)
- **Entrepreneur Visa (創業家簽證)** — startup founders; lower capital threshold
- **就業金卡 Gold Card** is increasingly the favored route for tech/finance/professional foreign buyers

### Salaried benchmarks (DGBAS median annual total pay incl. bonuses, full-time nationals, by workplace city — 2024 data)

- 臺北市: median NT$73.5萬/yr (= NT$735,000; ≈ NT$61,250/month, computed: 735,000 ÷ 12) (2024 data, DGBAS) — rates/figures may have changed since; top quartile est. NT$80K–NT$120K/month (a rough band, not a DGBAS figure; for scale, DGBAS puts the 2024 third quartile of annual total pay for all employees nationwide at NT$84.2萬)
- 新北市: NT$55.7萬/yr (≈ NT$46,417/month, computed: 557,000 ÷ 12); 桃園市: NT$61.6萬 (≈ NT$51,333/month, computed: 616,000 ÷ 12); 新竹縣: NT$73.6萬 (≈ NT$61,333/month, computed: 736,000 ÷ 12); 新竹市: NT$90.2萬 (≈ NT$75,167/month, computed: 902,000 ÷ 12 — science-park pay) (2024 data, DGBAS) — rates/figures may have changed since
- 臺中: NT$51.7萬/yr (≈ NT$43,083/month, computed: 517,000 ÷ 12) (2024 data, DGBAS) — rates/figures may have changed since
- 高雄: NT$54.2萬/yr (≈ NT$45,167/month, computed: 542,000 ÷ 12); 臺南: NT$53.8萬 (≈ NT$44,833/month, computed: 538,000 ÷ 12) (2024 data, DGBAS) — rates/figures may have changed since
- 東部: 花蓮 NT$50.4萬/yr (≈ NT$42,000/month, computed: 504,000 ÷ 12); 臺東 NT$48.3萬 (≈ NT$40,250/month, computed: 483,000 ÷ 12) (2024 data, DGBAS) — rates/figures may have changed since
- **最低工資 (national minimum wage, formerly 基本工資; 2026-01-01)**: **NT$29,500/month, NT$196/hr** (+3.18 %; announced 2025-09-26 by Minimum Wage Deliberation Committee; the NT$28,590 / NT$190 figures applied through 2025) (2026-12-01 verified, source: [Ministry of Labor news release no. 84](https://english.mol.gov.tw/21139/40790/87087/)); **from 2027-01-01: NT$30,900/month, NT$205/hr** (+4.745 %; decided by the committee on 2026-09-24 and approved by the Executive Yuan) (2026-12-01 verified, source: [Executive Yuan](https://www.ey.gov.tw/Page/5A8A0CB5B41DA11E/f64a5c43-ba27-48fe-8827-150818b8b1b7), [MOL](https://www.mol.gov.tw/1607/1632/1633/99195))
- **TSMC + 半導體 corridor**: well above median; senior engineers est. NT$2M–NT$4M annual all-in incl. RSU (industry hearsay, not a published figure; for scale, DGBAS puts the 2024 median annual pay in 新竹市, the science-park city, at NT$90.2萬)

### Catchment heuristics

- Within 60 min HSR (高鐵) of 台北車站: full white-collar catchment (Taipei + New Taipei + 桃園 + 新竹 corridor)
- Within 60 min 捷運 (MRT) Taipei station: prime catchment, salary est. +20 % vs corridor (rough heuristic; for scale, DGBAS 2024 medians by workplace are NT$73.5萬 in 臺北市 vs NT$55.7萬 in 新北市)
- 臺中/臺南/高雄 metro 60 min: regional employment access; cost-of-living benefit
- East coast (花蓮/臺東) + outlying islands: thin labour market; remote-friendly + Mandarin critical

---

## Section: `--risks`

### Primary national sources

| Source | URL | What it gives |
|---|---|---|
| **內政部消防署 災害潛勢地圖** (NFA disaster-potential map) | `https://www.nfa.gov.tw/` | Earthquake / flood / landslide / debris-flow potential — overlay any address |
| **災害潛勢資料整合應用平台 (CDPP) — 國家災害防救科技中心** | `https://dmap.ncdr.nat.gov.tw/` | NCDR consolidated multi-hazard portal — primary one-stop tool |
| **中央氣象署 (CWA)** — 地震 + 颱風 + 即時氣象 | `https://www.cwa.gov.tw/` | Active hazard + historical typhoon track + real-time seismic |
| **國家地震工程研究中心 (NCREE)** — 土壤液化潛勢 (soil liquefaction potential) | `https://www.liquid.net.tw/` and `https://www.ncree.org/` | Soil liquefaction maps — critical post-2016 美濃地震 + 2018 花蓮地震 + 2024 花蓮地震 |
| **經濟部地質調查及礦業管理中心** (CGS-MMA) — 活動斷層 (active fault) | `https://www.geologycloud.tw/` | 36 documented active faults; nationwide 1:25,000 map |
| **農業部農村發展及水土保持署 (ARDSWC — Rural Development and Soil and Water Conservation Agency, Ministry of Agriculture)** — 山坡地 + 土石流 (slope land + debris flow) | `https://246.ardswc.gov.tw/` (土石流及大規模崩塌防災資訊網) | Debris-flow torrent identification; **1,753 土石流潛勢溪流** (debris-flow potential torrents) registered (2026 data, source 農業部農村發展及水土保持署; 2026-09-18 verified) |
| **經濟部水利署** — 淹水潛勢圖 (flood potential map) | `https://fhy.wra.gov.tw/` | Flood inundation depth/recurrence at 1:25,000 |
| **環境部 (MOENV)** — 土壤污染 (soil contamination) | `https://sgw.moenv.gov.tw/public` | Contaminated/listed-control sites + groundwater |
| **TCCIP (Taiwan Climate Change Information Platform)** — Academia Sinica + NCDR | `https://tccip.ncdr.nat.gov.tw/` | Climate projections, downscaled scenarios SSP1-2.6 / SSP5-8.5 |

### Earthquake — verdict bands (rough, by 中央氣象署 設計地震動 + Academia Sinica seismic-hazard mapping)

- 🟢 西部離島 (澎湖/金門/馬祖) — lowest historical seismicity
- 🟡 西部平原 (彰化/雲林/嘉義 inland, 桃園 north) — medium
- 🟠 北部 (Taipei Basin) — moderate but **soft-basin amplification** is the key concern (2024 Hualien-event shaking in Taipei amplified ~2× over rock outcrop)
- 🔴 東部 (花蓮/臺東) + 中央山脈西緣 (車籠埔 / 梅山 / 屯子腳) + 高雄 旗山-美濃 fault zone — high

### 2024-04-03 花蓮地震 (M7.4) — calibration

- Largest Taiwan event since 1999 集集 (M7.6, 921 quake)
- Epicentre: 花蓮縣 ~25 km offshore east coast
- Casualties: **19 deaths**, over 1,100 injured; 18 deaths were in the first count, then in Dec 2024 a Hualien court issued death certificates for the 2 missing AU/SG dual-national tourists and the remains of one were found in Jan 2025; all deaths were in 花蓮縣, most from rockfalls in 太魯閣 (Taroko) National Park, including 10 hikers; magnitude USGS Mw 7.4, CWA local ML 7.2 (2025 data, source: [Wikipedia: 2024 Hualien earthquake](https://en.wikipedia.org/wiki/2024_Hualien_earthquake) — tertiary, cross-references CWA + NFA + CNA; magnitude: [USGS us7000m9g4](https://earthquake.usgs.gov/earthquakes/eventpage/us7000m9g4))
- Damage: 花蓮市 several mid-rise tilt/collapse (建築物軟弱層 + soft-storey patterns); national signal that **pre-1997 + soft-storey + lateral-asymmetric ground floors remain leading collapse mode**
- ⚠️ Implication for buyers: building inspection report (耐震評估報告) for any pre-1999 building is now de-facto market standard; some banks have started conditioning on it

### Typhoon

- 1–2 direct strikes typical per year (May–Nov peak Aug–Sep); one in 5 years a Cat-4-equivalent landfall
- Coastal east + south + Hengchun Peninsula highest exposure; central mountain spine deflects west-coast urban centres
- 2024 typhoons: 凱米 Gaemi (Jul 2024) — first typhoon since 2016 to make landfall at 強烈 (severe) strength; the 愛河 overtopped its banks and flooded 高雄 (10 dead, 2 missing nationally); 山陀兒 Krathon (landfall 3 Oct 2024) — came ashore at 高雄 小港, the first severe typhoon to hit Kaohsiung in 47 years (4 dead, 1 missing, 43萬5,634 households lost power); 康芮 Kong-rey (31 Oct 2024) — landfall at 臺東 成功, the latest-season severe-typhoon landfall since 1958 (2024 data, source [NCDR 2024 disaster review](https://den.ncdr.nat.gov.tw/1386/1420/24529/25493), [CWA typhoon database: 山陀兒](https://rdc28.cwa.gov.tw/TDB/public/typhoon_detail?typhoon_id=202418) — rates/figures may have changed since)

### Build-era hazards (the watershed)

| Era | Code basis | Hazard rating |
|---|---|---|
| **Pre-1974 (no modern seismic code)** | first 建築技術規則 1974 onward | 🔴 **Significant risk** — no statutory seismic provision; many 公寓 walkups in central Taipei/Tainan/Kaohsiung urban cores |
| **1974–1989** | 1974 規則 + initial seismic provisions | 🟠 Old code; 1989 revision strengthened lateral resistance |
| **1989–1997** | post-1989 + post-1995 revision | 🟡 Improved but still **pre-921 code** |
| **1997–1999 boundary** | 1997 revision | 🟡 Last pre-921 revision |
| **Post-1999 (post-921, late 1999 emergency revision)** | post-1999 集集 quake emergency code amendment, 2003 code | 🟢 Modern; enforces capacity-design + ductile detailing; **THE 1999 watershed is the single most material datum** |
| **Post-2011** | 2011 + 2015 + 2019 progressive revisions | 🟢 Stricter near-fault zones, soft-storey checks |

⚠️ **Soft-storey 軟弱層 (loose ground floor with retail/parking)** is endemic to Taiwan condo design and the dominant pre-1999 collapse pattern; structural 牽引補強 retrofit required in many older buildings — public retrofit subsidy programs from 內政部 + 縣市政府 ongoing.

### Soil liquefaction

- After 2016 美濃 earthquake, 經濟部 published nationwide 土壤液化潛勢 map 2017
- High-potential zones: 南臺灣 (Tainan, Kaohsiung, Pingtung coastal alluvium); 東部 (Yilan plain, Hualien-Taitung valleys); 臺北 西區 (Wanhua, Datong — old riverbed); 嘉南平原 coastal
- Portal: `https://www.liquid.net.tw/` — address-level lookup
- ⚠️ Zone designation does NOT mean "will liquefy" — it indicates vulnerability under specific shaking + groundwater conditions; nonetheless material on disclosure

### Mandatory disclosures (at sale)

| Document | Required because | Source |
|---|---|---|
| **不動產說明書** | 不動產經紀業管理條例 §22–§24 — signed by the broker's licensed 經紀人 (§22); used to explain the property to the buyer, after the seller has signed it (§23); handed to the buyer at contract signing and deemed part of the contract (§24) | Contents set by 內政部 (§22) — typically ownership, mortgage, urban planning, 違建 status, 凶宅/事故宅, leak history, 嫌惡設施 within radius |
| **不動產現況確認書** (Current Condition Confirmation) | broker standard | seller's known defects, leaks, mortgages, neighbour disputes |
| **建物登記謄本 + 土地登記謄本** | 地政事務所 issued | ownership, encumbrances, area, area-vs-actual variance |
| **使用執照 + 建造執照** | 建築管理 | original use permit, last large reno permit |
| **土壤液化查詢報告** | optional but increasingly requested | liquefaction zone status |
| **耐震評估報告** | optional, increasingly demanded for pre-2000 | seismic assessment, often the basis of bank LTV decision |
| **公寓大廈規約 + 區分所有權人會議紀錄** (for condos) | 公寓大廈管理條例 | HOA rules, fund balance, recent meeting minutes |

Source: [不動產經紀業管理條例](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0060066), [公寓大廈管理條例](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0070118).

### Earthquake insurance (住宅地震保險)

- Run by **臺灣住宅地震保險基金 (TREIF)** — public-private scheme, government as ultimate backstop. Mandatory bundle with 火險 for mortgaged residential.
- Coverage: up to NT$150 萬 per dwelling for a total loss (rebuild-cost basis) + NT$20 萬 temporary accommodation; since 2025-07-15 a red-tagged (紅色危險標誌) home that is not a total loss also gets NT$10 萬 accommodation, capped at NT$20 萬 per policy period; premium NT$1,350/yr for the full NT$150 萬, one national rate regardless of location or structure (2026 data, source [TREIF 基金簡介](https://www.treif.org.tw/xmdoc/cont?xsmsid=0L302352058610611595), [TREIF 2026 briefing](https://www.treif.org.tw/files/file_pool/1/0q317473763243033029/115%E5%B9%B4%E5%BA%A6%E5%BB%BA%E7%AF%89%E5%B8%AB%E6%8A%80%E5%B8%AB%E4%BD%8F%E5%AE%85%E5%9C%B0%E9%9C%87%E4%BF%9D%E9%9A%AA%E8%AC%9B%E7%BF%92.pdf))
- Voluntary top-ups sold by commercial insurers on top of the basic policy: 超額地震險 (raises total-loss cover towards the rebuild cost) and 擴大地震險 (also pays partial damage and contents): est. ~NT$3,000–NT$15,000/yr for NT$200 萬–600 萬+ of cover (est. — no published tariff was found; insurers price by sum insured and may cap the cover they will write on an older building; calibration: a 2024 康健雜誌 article quoting an insurance adviser puts 超額 at about NT$1,300–1,400/yr per NT$100 萬 and 擴大 at NT$2,000+/yr per NT$100 萬, NT$5,000+ for NT$200 萬 — lower tier, rates/figures may have changed since, [康健雜誌 via LINE TODAY](https://today.line.me/tw/v3/article/GgprLy6); the band implies 3,000 ÷ 2,000,000 = 0.15 % to 15,000 ÷ 6,000,000 = 0.25 % of cover, against 1,350 ÷ 1,500,000 = 0.09 % for the basic policy; get 2–3 insurer quotes)
- Source: [TREIF](https://www.treif.org.tw/)

### Climate change projections (TCCIP + 氣候變遷因應法)

- TCCIP RCP4.5: Taiwan annual mean temperature **+1.0–1.5 °C** by 2050, **+1.5–2.0 °C** by 2100; RCP8.5: **+1.8–2.5 °C** by 2050, **+3.5–4.5 °C** by 2100
- Heat-wave days TX≥35 °C: Taipei expected 2–3× by 2050; Kaohsiung 1.5–2×
- Typhoon intensity: rising; track shift slightly northward; Cat-4-equivalent frequency rising
- Sea-level rise: +0.3–0.5 m by 2100 RCP4.5; +0.5–0.9 m RCP8.5 — Tainan-Kaohsiung coast + Yilan plain + west-coast estuaries most exposed
- Precipitation: annual maximum 1-day rainfall (Rx1day) intensity rises **+8 % / +10 % / +14.1 % / +28.6 %** at 1.5 / 2 / 3 / 4 °C of global warming (GWL 2 °C ≈ 2041–2060), up to +60 % in 中彰投 under SSP5-8.5; at GWL 4 °C the 10-year rainfall approaches today's 50-year rainfall; the longest annual dry spell lengthens, more in the south than the north (2024 data, source [國家氣候變遷科學報告2024, TCCIP data](https://www.nera.gov.tw/upload/cmNormalFile/2024-08-28/ba34cb61-5d7a-4305-b8bc-87e49a9d5fa4/%E5%9C%8B%E5%AE%B6%E6%B0%A3%E5%80%99%E8%AE%8A%E9%81%B7%E7%A7%91%E5%AD%B8%E5%A0%B1%E5%91%8A2024.pdf) — rates/figures may have changed since)
- Source: [TCCIP](https://tccip.ncdr.nat.gov.tw/), [國家氣候變遷調適行動計畫 2023-2026](https://www.cca.gov.tw/)

---

## Section: `--mains`

### National database

- **內政部營建署 — 公共設施管理資訊系統** + **經濟部水利署** + **公共給水普及率統計**: `https://www.cpami.gov.tw/`, `https://www.wra.gov.tw/`
- **臺灣自來水公司 (Taiwan Water Corporation)** — operates 自來水 in all of Taiwan EXCEPT Taipei City
  - Portal: `https://www.water.gov.tw/`
  - Coverage: **95.81 %** of the population on 自來水 nationwide; lowest county 屏東縣 at 71.53 % (2024 data, source [行政院 2024-12-19 press release](https://www.ey.gov.tw/File/CDA643FD44EB6B01?A=) — rates/figures may have changed since)
- **臺北自來水事業處 (Taipei Water Department)** — Taipei City only
  - Portal: `https://www.water.gov.taipei/`
- **下水道 (Sewer)**:
  - 直轄市 + 縣市 公共下水道系統 — most operated by city/county 工務/水利 局
  - **公共污水下水道普及率 (public-sewer connection rate, 內政部國土管理署)**: **42.82 %** nationwide, **heavily skewed** (2024 data, source [國土管理署 下水道統計](https://www.nlma.gov.tw/uploads/files/eccedbd4e430a9b81c355af3312bc1d7.pdf) — rates/figures may have changed since):
    - 臺北市: 88.20 %
    - 新北市: 72.23 %
    - 高雄: 50.93 %; 臺中: 27.01 %; 桃園: 26.23 %
    - 臺南: 28.97 %
    - 鄉村縣市: e.g. 宜蘭 35.60 %, 苗栗 28.62 %, 屏東 14.63 %, 南投 10.62 %, 嘉義縣 9.06 %, 雲林 5.13 %, 臺東 4.73 %, 彰化 4.40 %
- Where mains sewer absent: 化糞池 (septic tank, 三化糞池) — regulated by 建築技術規則 + 環境部; periodic clean-out required.

### Verification

1. Listing language:
   - 自來水 / 公水 = mains water
   - 山泉水 / 井水 = spring/well water (rural; verify potability + flow)
   - 公共下水道 / 接管 = mains sewer
   - 化糞池 / 自設化糞池 = septic tank (most non-Taipei older properties)
2. Confirm via 直轄市/縣市 工務局 / 自來水公司 営業所 / 衛生下水道工程處 — request 接管證明 (connection certificate) or 水費繳費紀錄 (water bill record)
3. **不動產說明書** § 給排水 must specify

### Costs (typical 2026)

| Scenario | Cost (TWD) |
|---|---:|
| 自來水 service connection where a 台水 main passes the lot (20 mm stainless pipe, first 4 m, sand backfill, flat meter; Taipei City's 北水處 has its own schedule) | computed NT$26,910 = 1,050 + 700 + 8,785 + 3,136 + 13,239 (service fee + 接水費 + 接水處 + 水表組 + first-4 m pipe); + NT$2,805 per extra metre; road-surface repair billed separately (2025 data, source [台水 用戶進水管新(改)裝工程費統一收費標準表](https://www.water.gov.tw/ch/ServerFile/Get/38bf1dd2-33e2-4855-bd33-5aa7a7058f61?nodeId=812), [台水 新裝申辦須知](https://www.water.gov.tw/ch/Notice/Detail/7912?nodeId=812)) |
| Public-sewer 用戶接管 (house connection) when the city's programme reaches the street | Usually free to the owner: 高雄市 says the connection, including breaking out the 化糞池, is built at government cost (2019 data, source [高雄市政府水利局 用戶接管說明](https://wrb.kcg.gov.tw/FileDownLoad/FileUpload/20191119172238763457.pdf) — rates/figures may have changed since); self-arranged later: est. ~NT$9 萬 for a 透天厝 (est. — calibration: a 2024 桃園 sewer-programme residents' briefing by its contractor values the free connection at about NT$9 萬 per house, [briefing](https://www.hdec-environment-puding.com/wp-content/uploads/2024/08/%E4%BB%81%E7%BE%8E%E9%87%8C%E6%B0%91%E8%AA%AA%E6%98%8E%E6%9C%83%E7%B0%A1%E5%A0%B11130816.pdf)) |
| 化糞池 install (5-人標準, new) | est. NT$60,000–NT$150,000 (est. — no public price list; contractor-quoted by tank material, size and excavation; calibration: a 2026 design-firm price guide puts a household FRP tank for a 透天 at several 萬 for the tank alone and from several 萬 to over NT$10 萬 installed, more where digging is by hand, groundwater is high or an old RC tank must be broken out — lower tier, [OPEN Design 化糞池價格](https://www.openworld.tv/blog/septic-tank-price-guide.html); get 2–3 local quotes) |
| 化糞池 annual clean-out + maintenance | est. NT$3,000–NT$10,000 every 1–3 yrs (est. — calibration: the 2024 桃園 sewer-programme briefing puts one 水肥 (septage) truckload at about NT$5 千, [briefing](https://www.hdec-environment-puding.com/wp-content/uploads/2024/08/%E4%BB%81%E7%BE%8E%E9%87%8C%E6%B0%91%E8%AA%AA%E6%98%8E%E6%9C%83%E7%B0%A1%E5%A0%B11130816.pdf)) |
| 化糞池 → mains sewer conversion | Usually NT$0 when done inside the city's free 用戶接管 (tank broken out at public cost — see above, [高雄市政府水利局](https://wrb.kcg.gov.tw/FileDownLoad/FileUpload/20191119172238763457.pdf)); est. NT$80,000–NT$250,000 if self-funded or the 後巷 must be cleared or rebuilt (est. — calibration: the 2024 桃園 briefing above values everything its programme gives a 透天厝 free or subsidised (connection, boundary survey, back-lane rework, septic fill-in, rain/sewage separation) at about NT$13 萬 per house, [briefing](https://www.hdec-environment-puding.com/wp-content/uploads/2024/08/%E4%BB%81%E7%BE%8E%E9%87%8C%E6%B0%91%E8%AA%AA%E6%98%8E%E6%9C%83%E7%B0%A1%E5%A0%B11130816.pdf); in-building re-plumbing comes on top) |
| 井水 / 山泉水 → 自來水 conversion (rural) | Service connection as in the first row once a main runs in the road; where none, apply through the 鄉鎮公所 for a subsidised 無自來水地區 extension — 台水 approves only projects costing under NT$80 萬 per household (NT$100 萬 in indigenous, reservoir or polluted-groundwater areas) and households prepay their share (2025 data, source [台水 延管及接水補助](https://www.water.gov.tw/ch/Contents?nodeId=4630)); est. owner outlay NT$30,000–NT$200,000 (est. — calibration: the computed NT$26,910 connection above is the floor; the top end assumes a share of a long extension) |

---

## Cost benchmarks (TW 2026)

| Item | Cost (TWD) |
|---|---:|
| 代書 (Land Administration Agent, residential transfer) | est. NT$15,000–NT$50,000 (no official fee scale; get a written quote) |
| 仲介服務報酬 (broker, max statutory combined) | up to **6 %** combined buyer+seller |
| 印花稅 (stamp duty) | 0.1 % × contract value |
| 契稅 (deed tax) | 6 % × 房屋現值 |
| 登記費 (registration) | 0.1 % × (申報地價 + 房屋現值) |
| 履約保證 (escrow / settlement guarantee) | ~0.06 % of price in total, usually split half each between buyer and seller — 10 M × 0.06 % = 6,000, 30 M × 0.06 % = 18,000 TWD (broker guide, secondary: [大家房屋](https://www.great-home.com.tw/News/Detail.aspx?Num=4224); each bank or escrow firm sets its own fee) |
| 火險 + 地震基本險 (mortgaged property; standard) | 地震基本險 NT$1,350/yr fixed for NT$150萬 cover (2026, 住宅地震保險基金); fire + earthquake together est. NT$3,000–NT$15,000/yr (fire premium scales with rebuild value — get insurer quotes) |
| 火險擴大條款 / 颱風洪水險 add-on | est. NT$5,000–NT$30,000/yr per coverage tier (no published benchmark; insurer quote) |
| 公寓大廈管理費 (HOA monthly) | est. NT$1,000–NT$5,000/mo (typical 大樓 NT$50–NT$120/坪/mo; 50 × 20 坪 = 1,000, 120 × 40 坪 = 4,800; set by each building's owners' meeting, no official statistic) |
| 公共基金 (sinking fund; 公寓大廈管理條例 §18 — amount set by the owners' meeting) | est. NT$200–NT$1,500/mo (no official statistic; read the building's 規約 and meeting minutes) |
| Light renovation (interior cosmetic, 30 坪) | est. NT$1.5M–NT$3M (NT$50K–NT$100K/坪 × 30 坪; no official cost index — get 3 itemised quotes) |
| Mid-renovation (replumb + rewire + finishes, 30 坪) | est. NT$3M–NT$6M (NT$100K–NT$200K/坪 × 30 坪; contractor quotes vary widely) |
| Full structural retrofit (耐震補強, pre-1999 condo) | est. NT$2M–NT$6M (per unit pro-rata of 整棟工程; no published per-unit benchmark — get the structural engineer's estimate) |
| **Total transaction cost (buyer side, residential)** | est. **~2–3.5 % of price** (Example A: buyer commission 1–2 % + deed tax 6 % × 5 M = 300,000 = 1.0 % of 30 M + stamp duty, registration, 代書 and escrow ~0.1–0.3 % = 2.1–3.3 %; commission paid by both sides splits load) |

## Active fiscal incentives (2025–26)

- **青年安心成家購屋優惠貸款 (First Home Loan for Young Households)** — 3 banks (土地銀行 / 中信房貸 etc.) under 內政部 program; up to NT$10M loan, 0.265–0.4 % below benchmark, 30-year term, max NT$10M loan, eligible 18–45 yrs first-home. ([內政部 source](https://www.moi.gov.tw/))
- **新青安貸款 (New Young Households Plan)** — 2023-08 launched; more aggressive subsidy: NT$10M cap, 40-yr term, 5-yr interest grace, 0.25–0.5 % rate cut. **Modified Aug 2024 + Jun 2025** to limit speculative use.
- **危老建築重建獎勵 (Aged + Hazardous Building Reconstruction Incentive)** — 都市危險及老舊建築物加速重建條例 (2017, amended 2020 + 2023): up to **30 % FAR bonus + 1.3× building bulk** for qualifying old-building rebuilds; faster permit; combined with 都更 (urban renewal). ([CPAMI source](https://www.cpami.gov.tw/最新訊息/危老重建專區/))
- **都市更新 (Urban Renewal)** — 都市更新條例; 容積獎勵 + 稅捐減免 for qualifying integrated rebuilds; lengthy 4–10+ yr timeline due to 100 % consent or 法定多數 thresholds
- **節能家電貨物稅退減** — energy-star A/C + fridge buyback NT$2,000/unit (rolling)
- **綠建築標章** — EEWH-RN (residential renovation) certified upgrades qualify for some 都更 / 危老 bonus calculations
- **房屋稅自住優惠** — House Tax 2.0 self-use rate 1.2 % for ≤3 homes nationwide (1.0 % for a household's only home under the local value cap) vs 2–4.8 % non-self-use — the single biggest standing incentive

## Common listing platforms

- **591房屋交易** (`https://www.591.com.tw/`) — dominant; sale + rental + pre-sale
- **樂屋網** (`https://www.rakuya.com.tw/`)
- **好房網** (`https://www.housefun.com.tw/`)
- **信義房屋** (`https://www.sinyi.com.tw/`)
- **永慶房屋** (`https://buy.yungching.com.tw/`)
- **住商不動產** (`https://www.hbhousing.com.tw/`)
- **DDproperty Taiwan** (`https://www.ddproperty.com/zh-tw/`) — partial English UI
- **內政部不動產交易實價查詢服務網** (`https://lvr.land.moi.gov.tw/`) — primary closed-deal source

## Caveats unique to TW

- **Foreign buyers face a reciprocity test** — 土地法 §17–§19 restricts foreign nationals to citizens of countries that grant Taiwan citizens reciprocal real-estate rights; 內政部 publishes the reciprocity list annually. Forbidden categories (regardless of reciprocity): 林地, 漁地, 狩獵地, 鹽地, 礦地, 水源地, 要塞軍備區, 邊境地. Confirm current reciprocity status for your nationality at 內政部 BEFORE offer. ([Land Act §17–§19 — law.moj.gov.tw](https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=D0060001))
- **PRC nationals**: 臺灣地區與大陸地區人民關係條例 §69 applies — case-by-case 內政部 approval, max 1 residential per individual, 5-yr hold/sale lock, banned in defense-sensitive areas. Tightened since 2024.
- **房地合一稅 2.0 35 % flat rate for foreigners holding >2 yrs** vs 15–20 % for residents long-term — material drag on foreign-buyer ROI; factor BEFORE offer
- **公設比 (common-area ratio)** is a Taiwan-specific quirk: a "30 坪" listing with 33 % 公設 = ~20 坪 actually exclusive; ALWAYS demand the breakdown on 不動產說明書
- **The 1999 (post-921, post-集集) seismic-code watershed is the single most material datum** in build-year diligence — confirm 建造執照 date NOT 完工 date
- **凶宅 (incident home / haunted house)** disclosure is contractually required (不動產說明書 §13) — non-disclosure is a common dispute basis; 凶宅查詢網 + 591 凶宅標記 for cross-check; pricing discount est. ~20–40 % (market-anecdotal — no central registry of 凶宅 discounts; figure varies widely by case severity, locality, and time since incident)
- **違建 (illegal additions)** are widespread — rooftop builds, balcony enclosures, pillared shop awnings; 違建 has zero registered area, may be priority demolition target; insist on 建物登記謄本 vs site visit cross-check
- **Pre-sale 預售屋 unit assignment heavily restricted post-2023-07** — 紅單 flipping effectively dead; buyers must hold to handover or qualify for 5 strict carve-outs
- **Mortgage CBC macroprudential** (selective credit controls as amended effective 2026-09-18): **natural-person 2nd-home LTV cap 70 %, no grace period** (raised from 60 % by the CBC board resolution of 2026-09-17; the 60 % level applied from 2026-03-20 per CBC release 115年3月19日, after the Sep 2024 7th round had set 50 % NATIONWIDE, previously 60 % in specific areas only); **3rd-home + high-value + corporate LTV 30 %, no grace period** (cut from 40 % in Sep 2024, unchanged in 2026); **no grace period (寬限期) on 1st-home loans if borrower already owns another property** (unchanged); tightening waves Jun 2023 + Jun 2024 + Sep 2024, easing steps Mar 2026 + Sep 2026 (2026-10-23 verified, source: [CBC 2026-09-17 release](https://www.cbc.gov.tw/tw/cp-971-192865-5f8ca-1.html); prior: [CBC 2024-09-19 7th-round release](https://www.cbc.gov.tw/dl-212229-22f1e175e8ca45d7949c8f29dd777ce4.html))
- **No real-estate-based golden visa** — the investment resident visa needs at least US$200,000 (20萬美元) invested in an approved business, NOT property; buying a NT$30M condo for visa does NOT work
- **No estate-based residency**: APRC requires **physical presence** ≥ 183 d/yr × 5 yrs continuous; Gold Card is the favored white-collar path
- **典型住宅貸款 "宽限期" 5-yr interest-only** is common but tightening; CBC moral suasion 2024+ has narrowed bank tolerance for 寬限期 stacking with multi-property buyers; the CBC no-grace-period rule on 2nd-home loans and on 1st-home loans to borrowers who already own property still stands after the Sep 2026 easing (CBC 2026-09-17), and the home-switch (換屋) deadline to sell the original home is 18 months (extended from 1 year by CBC release 114年9月8日) for 1st- or 2nd-home loans booked on or after 2024-09-20, high-value loans excluded
- **建商保固 (developer warranty)**: 1 yr structure-watertight + 5 yr structure standard; 預售屋 履約保證 required since 2007 reform — verify which of 5 mechanisms (價金信託/同業連帶/公會連帶/履約保證金/不動產開發信託) before signing
- **居住正義 (housing justice)** is an active political theme (2025–26); the CBC nonetheless eased the 2nd-home LTV cap twice in 2026 (50 % → 60 % from 2026-03-20, 60 % → 70 % from 2026-09-18) while keeping the 30 % caps on 3rd-home / high-value / corporate loans — the macroprudential direction can change at any quarterly CBC board meeting, so re-check the current rules before any leverage assumption

## Reddit / forum sources

- **r/Taiwan** + **r/taiwanese** — broad Taiwan expat
- **r/taiwan_living** — practical living, occasional housing
- **PTT 房屋板 (home-sale)** — `https://www.ptt.cc/bbs/home-sale/index.html` — most active TW housing forum (Mandarin); high signal-to-noise for buyer experiences + agent reviews
- **PTT Realestate 板** — `https://www.ptt.cc/bbs/home-sale/index.html` — investor-tilt
- **Mobile01 居家房事討論區** — `https://www.mobile01.com/topiclist.php?f=356` — broad consumer; renovation + dispute heavy
- **Forumosa.com** — `https://forumosa.com/` — long-running English expat forum
- **FB Group: Taiwan Foreign Real Estate Buyers / 在台外國人買房** — practical FB groups (verify activity)

## Verification authorities

| Authority | When to call |
|---|---|
| **內政部地政司** + **地政事務所** | 不動產登記 verification, ownership + 抵押權 (mortgage liens) + 地籍 query |
| **直轄市/縣市 稅捐稽徵處** | 房屋現值, 房屋稅 status, 地價稅 status |
| **直轄市/縣市 工務局 + 都市發展局** | 建造執照 / 使用執照 history, 違建 status, 都市計畫使用分區 |
| **建築管理工程處 / 都發局 違建查報隊** | 違建 enforcement queue priority |
| **直轄市/縣市 工務局 衛生下水道工程處** | Mains sewer coverage, connection certificate |
| **觀光署 (formerly 觀光局)** + 縣市觀光單位 | 民宿 / 旅館業登記 verification |
| **財政部國稅局** + **地方稅務局** | 房地合一稅, 土地增值稅, 契稅 |
| **代書 / 地政士** | Final transfer, registration filing — TW does NOT use notary system |
| **不動產經紀人 / 經紀營業員** (licensed) | 不動產說明書 — must be prepared and explained by licensed broker |
| **中華民國不動產仲介經紀商業同業公會全國聯合會** | Broker licensing verification |
| **公寓大廈管理委員會** (for condos) | 規約, 公共基金 status, 主任委員會 minutes, 整修紀錄 |
| **內政部 (大陸事務 office)** | PRC-national approval (Cross-Strait Act §69) |
| **中央銀行 (CBC) 業務局** | Foreign-exchange settlement procedures, FX bring-in declarations |

## Quirks to know

- **坪 (ping)** = 3.30579 m² — universal property-area unit; 1 坪 = ~6 榻榻米 (tatami) heritage unit. ALWAYS convert from 坪 to m² for cross-country comparison.
- **公設比 (common-area ratio)** is a TW invention — 主建物 + 附屬建物 + 公設 split on 建物登記; 公設 typically counted in price but not exclusive. Older 公寓 (5-flr walk-up): 5–10 % 公設; modern 大樓 with gym/pool/lobby: 30–35 %. **A 30-坪 listing with 33 % 公設 = ~20 坪 actually private.**
- **三種價值 / Three value concepts** for the same parcel:
  - **公告土地現值 (announced present value)** — annual, set by 直轄市/縣市, used for 土地增值稅 (LVIT) base
  - **公告地價** (announced land value) — re-set every 2 years (平均地權條例 §14), used for 地價稅 (Land Value Tax) base
  - **房屋現值** (assessed house value) — set by local 不動產評價委員會 every 3 years, used for 房屋稅 + 契稅 base
  - **市場價** (market price) — actual; 實價登錄 closes the gap between assessed and market
- **所有權 vs 地上權 (freehold vs surface right)** — 地上權 50–70 yr products on BOT-style developments traded at est. ~30–50 % discount vs 所有權 (discount depends heavily on remaining lease term — a 地上權 with ~20 yr left discounts far more than one with ~65 yr left); finite end-of-life; check 地上權契約 carefully before offer
- **預售屋 / 新成屋 / 中古屋** language: 預售屋 = pre-sale (off-plan, paid in instalments during construction); 新成屋 = new completed (≤2 yrs); 中古屋 = secondhand
- **都市更新 / 危老重建** ("urban renewal" / "aged + hazardous rebuild") — adjacent old buildings often combine into integrated rebuild for FAR bonus; participating units get larger replacement unit but timeline 4–10+ yrs and tens of thousands of consents to assemble
- **凶宅 (incident home)** disclosure: 不動產說明書 §13 requires disclosure of suicides/homicides/unnatural deaths; 凶宅查詢網 + 591 community markings can verify
- **建商保固** (developer warranty): 1 yr structure-watertight + 5 yr structure on 預售屋; demand 履約保證 evidence
- **房屋稅 + 地價稅** are 兩套單 different bills + different schedules; do not confuse — and remember they can be in name of different family member if 戶籍 is split
- **契約自簽 vs 履約保證** — TW historically had escrow gaps; current standard is 履約保證 (settlement guarantee) for purchase price flow via designated trustee; verify which of 5 mechanism types is used
- **戶籍 (household registration)** is critical — 自用住宅 tax preferential rates require 戶籍 of owner/spouse/minor-child registered at the address; one transfer of 戶籍 to claim self-use status is a common audit trigger
- **2024 央行 RMBS pull-back**: banks tightened LTV + scrutiny; some require dual income proof for second home; treat any "easy financing" pitch as red flag (2024 context — the CBC raised the 2nd-home LTV cap to 60 % from 2026-03-20 and to 70 % from 2026-09-18; the regulatory cap is a ceiling, each bank's own LTV and income checks still apply)

## Source URL templates

| Source | URL |
|---|---|
| 內政部不動產資訊平台 | `https://pip.moi.gov.tw/` |
| 實價登錄 (real-price) | `https://lvr.land.moi.gov.tw/` |
| 實價登錄 open data download | `https://plvr.land.moi.gov.tw/DownloadOpenData` |
| 內政部地政司 | `https://www.land.moi.gov.tw/` |
| 地籍圖資網路便民服務系統 | `https://easymap.land.moi.gov.tw/Home` |
| 財政部稅務入口網 | `https://www.etax.nat.gov.tw/` |
| 財政部 (MoF) | `https://www.mof.gov.tw/` |
| 全國法規資料庫 (laws) | `https://law.moj.gov.tw/` |
| 內政部 (MOI) | `https://www.moi.gov.tw/` |
| 中央氣象署 (CWA) | `https://www.cwa.gov.tw/` |
| 國家災害防救科技中心 (NCDR) | `https://www.ncdr.nat.gov.tw/` |
| CDPP 災害潛勢平台 | `https://dmap.ncdr.nat.gov.tw/` |
| 國家地震工程研究中心 (NCREE) 土壤液化 | `https://www.liquid.net.tw/` |
| 經濟部水利署 淹水潛勢 | `https://fhy.wra.gov.tw/` |
| TCCIP (climate) | `https://tccip.ncdr.nat.gov.tw/` |
| 觀光署 (民宿/旅館) | `https://taiwanstay.net.tw/` |
| 內政部營建署 (CPAMI) | `https://www.cpami.gov.tw/` |
| 中央銀行 (CBC) | `https://www.cbc.gov.tw/` |
| Employment Gold Card | `https://goldcard.nat.gov.tw/` |
| 國家發展委員會 (NDC) | `https://www.ndc.gov.tw/` |
| 591房屋交易 | `https://www.591.com.tw/` |
| 信義房屋 | `https://www.sinyi.com.tw/` |
| 永慶房屋 | `https://buy.yungching.com.tw/` |
| 住商不動產 | `https://www.hbhousing.com.tw/` |
| 樂屋網 | `https://www.rakuya.com.tw/` |
| 好房網 | `https://www.housefun.com.tw/` |
| DDproperty Taiwan | `https://www.ddproperty.com/zh-tw/` |
| TREIF (earthquake insurance) | `https://www.treif.org.tw/` |
| PTT home-sale | `https://www.ptt.cc/bbs/home-sale/index.html` |

## Status

**Confidence**: HIGH

**Last verified**: 2026-05-27 (debris-flow agency and torrent count, cadastral-portal name and Sinyi English front-end corrected 2026-09-18 per 246.ardswc.gov.tw + moi.gov.tw + sinyi.com.tw; CBC selective credit controls (--finance), 發展觀光條例 unlicensed-lodging fines (--rental) and 平均地權條例 §81-3 fine ranges re-verified and updated 2026-10-23 per cbc.gov.tw + law.moj.gov.tw — see shared/regulatory-watch.md)

**Researched by**: Sonnet 4.6 + Opus 4.7 (parallel-subagent batch, 2026-05)

**Notes**: All headline tax rates (房屋稅 2.0, 房地合一稅 2.0, 土地增值稅, 契稅), the 1999 (post-921) seismic-code watershed, the foreign-buyer reciprocity framework (土地法 §17-§19), Cross-Strait §69 PRC restrictions, the 平均地權條例 2023-07 pre-sale assignment reform, and 公設比 mechanics are anchored in 全國法規資料庫 + 財政部 + 內政部 + 央行 primary sources with date-stamped numerics. Per-district price benchmarks (信義/大安/竹北/西屯/苓雅 etc.) are 2025-Q1/Q2 estimates synthesized from 信義房價指標 + 永慶房屋 + 591 listings + 實價登錄 — flagged `est.` and bounded; verify any specific address against 實價登錄 last 12 months same 路段/大樓 before offer. STR (民宿) urban viability assessment treats apartment-zoned units as regulatorily borderline and recommends 規約 + zoning verification before any STR-yield assumption — pure 都市計畫住宅區 condos generally cannot legally operate Airbnb-style STR. Foreigner CGT 35 % flat rate for >2-yr holding is a non-trivial drag vs resident 15–20 % long-term; 6 M TWD Investment Visa is the property-adjacent (but NOT property-based) residency route, with Gold Card the favored white-collar alternative. 2024-04-03 花蓮 M7.4 earthquake (Taiwan's largest since 1999 集集) reinforced post-1999 build-era as the single most material seismic datum.

### Per-section verification (overrides playbook-level date)

| Section | Last verified | Verifier | Notes |
|---|---|---|---|
| `--mains` | 2026-12-01 | 2026-12-01 maintenance run | Mains-water coverage is 95.81 % (行政院, mid-2024), and public-sewer coverage is 42.82 % nationwide, from 88.20 % in Taipei down to under 5 % in some counties (國土管理署, end-2024). The 台水 service-connection cost is computed from its fee schedule; city sewer programmes usually connect homes free, and septic costs are labelled estimates. |
| Cost benchmarks (TW 2026) | 2026-12-01 | 2026-12-01 maintenance run | Stamp duty, deed tax, registration fee and the 6 % combined broker-fee cap rest on the law and the 內政部 fee standard; the earthquake basic premium (NT$1,350/yr) comes from the 住宅地震保險基金. Agent, insurance add-on, HOA, sinking-fund and renovation costs are marked est. because no authority publishes them; escrow rests on a broker guide (secondary). |

## Extension TODOs (deepen on first real run)

- [ ] Per-縣市 公告地價 + 公告現值 query tooling (內政部 publishes annual tables)
- [ ] 違建 priority-list scrape (each 直轄市 工務局 publishes 違建查報隊 priority queue separately)
- [ ] 凶宅查詢網 + 591 凶宅 cross-reference automation for 不動產說明書 §13 verification
- [ ] 公寓大廈規約 standard-clause extraction (STR ban / pet ban / renovation rule patterns)
- [ ] 危老重建 + 都更 eligibility flag from 建造執照 date + 結構安全評估 result
- [ ] 土壤液化潛勢 polygon overlay (NCREE publishes 1:25,000 zone maps as web service; address-level lookup TODO)
- [ ] 實價登錄 open-data delta watcher (monthly batches → comp-list refresh per address)
- [ ] Foreign-buyer reciprocity-list change watcher (內政部 annual update)
- [ ] CBC macroprudential round tracker (tightening Jun 2023 / Jun 2024 / Sep 2024; easing Mar 2026 / Sep 2026)

## Update history

- **2026-12-01** — Maintenance run: closed `--mains`, Cost benchmarks (TW 2026); still open `--price`, `--tax`, `--rental`, `--work=<profession>`, `--risks`.
