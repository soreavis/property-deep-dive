# Hungary 🇭🇺 — Property Due-Diligence Playbook

ISO2: `hu`. Status: ✅ Fully populated (researched 2026-04).

## Country profile

- **Postcode**: 4 digits (`1011` Budapest I, `1051` Budapest V Belváros, `4024` Debrecen, `6720` Szeged)
- **Admin levels**: 19 vármegye (counties) + Budapest (capital) + 23 districts in Budapest + **3,155 települések** (settlements) on 1 Jan 2026 — 26 county-rank cities incl. Budapest, 322 other towns, 133 nagyközségek, 2,674 községek (2026 data, source KSH STADAT 8.1.2.2, `https://www.ksh.hu/stadat_files/fol/hu/fol0007.csv`)
- **Currency**: **HUF** (Hungarian forint); 1 EUR = 366.43 HUF on 22 Oct 2026; ECB reference-rate range over the 12 months to 22 Oct 2026: 349.53–396.38 HUF (volatile) (2026 data, source ECB euro foreign exchange reference rates, `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.xml`)
- **Languages**: Hungarian (official); German, Slovak (regional minorities)
- **Cadastre**: **Földhivatal Online** (citizen) + **E-ING** (elektronikus ingatlan-nyilvántartás, phased rollout) + **TAKARNET** (B2B professional)
  - Földhivatal Online: `https://www.foldhivatal.hu/` — citizen login via KAÜ (central government identification); E-ING procedures via `https://landing.eing.foldhivatal.hu` (KAÜ login)
  - TAKARNET: `https://www.takarnet.hu/` — registered users (banks, notaries, law firms, municipalities, tax authority); live since 14 Apr 2003; since 1 Sep 2025 title-sheet (tulajdoni lap) copies are issued through E-ING, while TakarNet serves e-certified map copies and land-use sheets (2026 data, source takarnet.hu + foldhivatal.hu)
- **Identifier**: **helyrajzi szám (HRSZ)** — topographical lot number; unique parcel ID
- **Tulajdoni lap** = title deed extract (the document buyers/lawyers always pull)
- **Unified cadastre + legal data since 1971** (egységes ingatlan-nyilvántartási rendszer)
- **Ownership types**: tulajdon (full), közös tulajdon (co-ownership), albérlet (sublet)
- **EU member since 2004**; **HUF currency** (NOT in eurozone)

## Section: `--price`

### Primary sources

- **KSH (Központi Statisztikai Hivatal)**: `https://www.ksh.hu/` — official price index (STADAT 18.2.1.1 quarterly index; 18.1.2.9 average price per m² by region and settlement type)
- **KSH Ingatlanadattár**: `https://www.ksh.hu/s/ingatlanadattar/` — average price per m² of used homes sold, by county, settlement, Budapest district and street, from NAV duty records (2015–2025 online; older years in its archive)
- **KSH–ingatlan.com lakbérindex** — rent index developed jointly by KSH and ingatlan.com from ingatlan.com asking rents, launched in 2020 (source privatbankar.hu, 27 Aug 2020, secondary); it tracks asking rents, not contract rents
- **MNB (Magyar Nemzeti Bank)** Housing Market Report (Lakáspiaci jelentés), May and November editions: `https://www.mnb.hu/en/publications/reports/housing-market-report` — the May 2026 edition puts nominal house-price growth in 2025 at 23.5% nationwide and Q4 2025 prices 22.5% above the level fundamentals justify (2025 data, source MNB Housing Market Report, May 2026)
- **OTP Lakóingatlan Értéktérkép** (OTP Jelzálogbank) — district, postcode and county-seat averages from a filtered NAV transaction extract (bank analysis, secondary ⚠️)
- **Pannonland** (cross-border magazine) and **Investropa** (property-abroad blog) — blog tier 🟡, never a basis for a figure

### Listing platforms

- **Ingatlan.com** — the largest Hungarian listing portal per secondary press (privatbankar.hu, 27 Aug 2020 — a ranking that may have changed since; no audience-share figure sourced); it shows asking prices, so the benchmarks below use KSH transaction data
- **Otthonterkep.hu**, **Ingatlannet** — other national portals (relative size not measured — wisdom, not data)
- **Otthonajánló** — showed a maintenance page on 2026-11-03 that points to its Facebook listings

### 2025 price benchmarks (KSH annual averages, 2025)

| Region | HUF/m² (2025 avg) | EUR-equivalent (366.43 HUF/EUR) |
|---|---:|---:|
| **Budapest — used homes, all types** | 1,207,000 | ~€3,294 |
| **Budapest — used, multi-unit buildings (többlakásos)** | 1,270,000 | ~€3,466 |
| **Budapest — used, housing estates (lakótelep)** | 1,118,000 | ~€3,051 |
| **Budapest — new homes** | 1,629,000 | ~€4,446 |
| **County seats, Észak-Alföld (incl. Debrecen) — used** | 740,000 | ~€2,019 |
| **County seats, Dél-Alföld (incl. Szeged) — used** | 708,000 | ~€1,932 |
| **County seats, Nyugat-Dunántúl (incl. Győr) — used** | 747,000 | ~€2,039 |
| **County seats, Dél-Dunántúl (incl. Pécs) — used** | 659,000 | ~€1,798 |
| **All county seats — used** | 691,000 | ~€1,886 |
| **National avg** | 634,000 (used) / 1,302,000 (new) | ~€1,730 / ~€3,553 |

(2025 data, source KSH STADAT 18.1.2.9 + 18.1.2.12 + 18.1.1.14, `https://www.ksh.hu/stadat_files/lak/hu/lak0025.csv`, 18.1.2.9 and 18.1.2.12 updated 16 Nov 2026; EUR computed at the ECB reference rate of 22 Oct 2026.) The county-seat rows are regional aggregates of three county seats each, not city-level prices. KSH combined house-price index, latest quarter published: 106.7 in Q2 2026 against 96.5 in Q2 2025 (2025 = 100), computed +10.6% y/y (2026 data, source KSH STADAT 18.2.1.1, `https://www.ksh.hu/stadat_files/lak/hu/lak0029.csv`).

District and city levels come from KSH's Ingatlanadattár: the average price per m² of used homes sold in 2025, the latest year it publishes, counting only sales with a recorded floor area (74.0% of 2025 used-home sales). From 2025 KSH also uses the B400 purchase notification where the duty procedure has not yet closed (source KSH Ingatlanadattár methodology, `https://www.ksh.hu/s/ingatlanadattar/modszertan`). Prices rose sharply in 2025: KSH's Budapest used-home average went from 977,000 to 1,207,000 HUF/m², computed +23.5% (STADAT 18.1.2.9 above). The OTP column quotes OTP Jelzálogbank's OTP Lakóingatlan Értéktérkép 2026/1, a bank analysis of a filtered NAV transaction extract that keeps only full-ownership (1/1) sales. It is a secondary source with a different sample from KSH: its Budapest average of 1,242,000 sits 2.4% above the Ingatlanadattár's 1,213,000 (computed). "Not stated" means the report text gives no figure for that area.

| Area | HUF/m², 2025 (KSH, used homes) | HUF/m², 2025 (OTP ⚠️) | EUR-equivalent of the KSH value (366.43 HUF/EUR) |
|---|---:|---:|---:|
| **Budapest I (Budavár)** | 1,485,000 | above 1,500,000 | ~€4,053 |
| **Buda Hills: II / XII** | 1,560,000 / 1,484,000 | II above 1,500,000; XII not stated | ~€4,257 / ~€4,050 |
| **Budapest III (Óbuda)** | 1,242,000 | not stated | ~€3,389 |
| **Other Buda: XI / XXII** | 1,388,000 / 1,124,000 | not stated | ~€3,788 / ~€3,067 |
| **Budapest V (Belváros-Lipótváros)** | 1,663,000 | 1,665,000 (dearest district) | ~€4,538 |
| **Budapest VI (Terézváros)** | 1,306,000 | not stated | ~€3,564 |
| **Pest inner: VII / VIII / IX** | 1,236,000 / 1,168,000 / 1,263,000 | not stated | ~€3,373 / ~€3,188 / ~€3,447 |
| **Lowest-priced: XX / XXIII** | 906,000 / 799,000 | XX 845,000 (cheapest district); XXIII below 900,000 | ~€2,473 / ~€2,180 |
| **Budapest, all districts** | 1,213,000 | 1,242,000 | ~€3,310 |
| **Debrecen** | 973,000 | 988,000 | ~€2,655 |
| **Szeged** | 856,000 | 833,000–880,000 (band shared with Győr, Veszprém, Székesfehérvár) | ~€2,336 |
| **Győr** | 865,000 | 833,000–880,000 (same band) | ~€2,361 |
| **Pécs** | 757,000 | not stated (+34% in 2025) | ~€2,066 |

(2025 data, source KSH Ingatlanadattár, `https://www.ksh.hu/s/ingatlanadattar/`; 2025 data, source OTP Lakóingatlan Értéktérkép 2026/1, `https://www.otpbank.hu/static/otpjelzalogbank/sw/file/OTP_Lakoingatlan_Ertekterkep_2026_1.pdf`, secondary ⚠️, which also puts the dearest postcode area, 1014 Budai Vár, at 2,173,000 in 2025; EUR computed at the ECB reference rate of 22 Oct 2026.)

### Compute

1. HUF/m² = price / **alapterület** (floor area; KSH's per-m² prices use the area recorded in the sale contract and cover only sales whose contract records it, source KSH Ingatlanadattár methodology, `https://www.ksh.hu/s/ingatlanadattar/modszertan`)
2. **Convert HUF to EUR** at current FX (HUF volatile)
3. **Cross-check** Ingatlan.com asking prices + KSH transaction data
4. **Buda Hills premium**: computed 1.52× over outer Pest. Inputs: II 1,560,000 (1,286 sales) and XII 1,484,000 (985 sales), weighted by sales = 1,527,000 HUF/m²; outer-Pest districts IV 1,094,000, X 1,047,000, XV 1,042,000, XVI 1,058,000, XVII 963,000, XVIII 957,000, XIX 1,010,000, XX 906,000, XXI 923,000 and XXIII 799,000, weighted by their 9,489 sales = 1,002,000. Single district pairs run from 1.36× (XII vs IV) to 1.95× (II vs XXIII) (2025 data, source KSH Ingatlanadattár)

### Key terms

- HRSZ = helyrajzi szám (topographical lot number)
- Tulajdoni lap = title deed extract
- Társasház = condominium / multi-unit residential
- Kataszter = cadastre
- Energetikai tanúsítvány = energy certificate

---

## Section: `--traffic`

### Sources

- **Magyar Közút (NIF Zrt.)**: `https://kozut.hu/` — state roads
- **Önkormányzati közlekedési adatok**: per local authority
- **BKK** (Budapesti Közlekedési Központ — Budapest transit organiser): `https://bkk.hu/`
- **Budapest Közút Zrt.**: `https://budapestkozut.hu/` — operates and maintains the capital-owned roads and handles traffic engineering across all of Budapest (nearly 5,000 km city road network), incl. traffic-counting cameras (2026 data, source budapestkozut.hu; 2026-10-23 verified)

### Key term

**ÁNF (Átlagos napi forgalom)** = AADT-equivalent.

### Verdict bands

- 🟢 < 1,500 v/d (residential, rural)
- 🟡 1,500–10,000 v/d (regional roads, urban side streets)
- 🟠 10,000–30,000 v/d (Budapest arterials, M-roads)
- 🔴 > 30,000 v/d (M0 ring, Üllői út, Hungária körút)

---

## Section: `--tax`

### Annual property taxes — local

#### Építményadó (Building tax)

- **Local — set per municipality**
- Statutory maximum 2026: **3,059 HUF/m²/yr** (Htv. cap valorised by CPI; 2025 maximum 2,950) (2026 data, source Budapest IV district tax-rate proposal pkb-2025-11-27 + Budapest XIII decree 22/2025 (XI.11.) justification)
- Budapest XIII 2026: **3,059 HUF/m²** (2025: 2,950) — but a flat owned by a private individual is exempt except for floor area used for business (e.g. short-term letting), and any building of a private owner over 65 is exempt (decree 52/2011 (XII.16.) § 2, text in force from 1 Jan 2026, net.jogtar.hu)
- **Home exemptions come from each municipality's own decree** (granted on top of the Htv. 13. § list). Budapest IV, V, VII, XII, XIII and XIV and Debrecen exempt a flat owned by a private individual, on different conditions: IV with no use condition (private owners' shares only); XIII except floor area used for business (e.g. short-term letting); XII and Debrecen while it is used as a dwelling (XII not if it is on the district's accommodation register, carries a registered property right of a non-individual or serves as a company seat in the cases the decree lists); XIV while it is used only as a home and the owner, a usufructuary or a registered or statutory use-right holder lives there; V while it is used only as a home and is neither let nor registered for accommodation; VII while the owner or a close relative lives there and the owner had a district residence on 1 Jan, excluding parts let, used for accommodation or used for business (2026 data, source decrees in force in 2026 on net.jogtar.hu önkormányzati rendelettár: IV 34/2011 § 3, V 46/2007 § 4, VII 12/1996 § 7, XII 34/2019 § 5, XIII 52/2011 § 2, XIV 20/2019 § 2, Debrecen 45/2013 § 1) — other municipalities may tax homes; check the local decree

#### Telekadó (Land tax)

- **Local — set per municipality**
- Budapest XIII 2026: **556 HUF/m²** (decree 53/2011 (XII.16.) § 2 (3) a), text in force from 1 Jan 2026, net.jogtar.hu); a plot with a building on it is exempt when the owner is a private individual, unless the building serves the business of a vállalkozó (sole trader, company — Htv. 52. § 26.) (decree § 2 (1)); otherwise the plot part equal in size to the useful floor area of the building on it is exempt (Htv. 19. § a), net.jogtar.hu). The district's tax-office page deducts more: the ground-floor footprint of the buildings, walls included, **and** the summed useful floor area of all their levels (budapest13.hu, `https://www.budapest13.hu/ugy/telekado/`); neither the decree nor Htv. 19. § mentions the footprint, so ask the district's Adóügyi Osztály which basis it applies
- Statutory maximum 2026: **556 HUF/m²/yr** (556.2) (2026 data, source Budapest IV district tax-rate proposal pkb-2025-11-27)
- Wide variance by district / municipality

#### Other local taxes on property

- **Magánszemélyek kommunális adója** (communal tax on private owners, per property): set per municipality; statutory maximum 2026 **HUF 47,279 per property (adótárgy)** (2026 data, source Budapest IV district tax-rate proposal pkb-2025-11-27)
- **Települési adó** (settlement tax that some municipalities levied): **abolished from 1 Jan 2027** by Act XXXV of 2026 (2026 data, source NAV notice 2026-07-31, `https://nav.gov.hu/sajtoszoba/hirek/Matol_tobb_ado-_es_vamszabaly_valtozik`)

#### Typical annual tax bills

| Property | Annual (HUF) | EUR |
|---|---:|---:|
| Budapest XIII 80m² flat, private owner, own home (2026) | 0 (exempt) | 0 |
| Budapest XIII 80m² flat, private owner, floor area used for business (üzleti célú tevékenység); the district counts use as accommodation, e.g. a short-term let, as business (source budapest13.hu, `https://www.budapest13.hu/ugy/idegenforgalmi-ado/`) (80 × 3,059, 2026) | 244,720 | ~€668 |
| Budapest XIII 80m² single-storey house owned by a company or sole trader (vállalkozó) + 250m² plot (building 80 × 3,059; land (250 − 80) × 556 under Htv. 19. § a), 2026; on the district page's basis, which also deducts the footprint, land is at most (250 − 80 − 80) × 556 = 50,040 and the bill at most 244,720 + 50,040 = 294,760, ~€804) | 244,720 + 94,520 = 339,240 | ~€926 |
| Debrecen 100m² flat, private owner, used as a home (2026) | 0 (exempt) | 0 |
| Debrecen 100m² flat owned by a company, or a private owner's flat not used as a dwelling (100 × 1,250, 2026) | 125,000 | ~€341 |

*Budapest XIII rows: rates from the district decrees in force in 2026, EUR at the ECB reference rate 366.43 HUF/EUR (22 Oct 2026). Debrecen rows: decree 45/2013 (XI.28.) §§ 1–2 — building tax 1,250 HUF/m² (garages 750), text in force from 1 Jan 2025 and still current in 2026, net.jogtar.hu; the decree levies no land or communal tax; EUR at the same ECB rate.*

### Transaction taxes

#### Visszterhes vagyonátruházási illeték (transfer tax)

- **4%** of market value (standard)
- **2%** on the part of the market value above HUF 1bn per property
- Capped: HUF **200M per property**
- **First-home reduction**: a buyer under 35 acquiring a first home gets **up to 50%** off if the whole property is worth ≤ HUF 15M; first home = never owned a dwelling, a share of 50% or more in one, or a registered right over one (Itv. 26. § (6), (9))
- **New home bought from the developer**: exempt up to HUF 15M market value; up to HUF 30M only the duty on the part above HUF 15M is payable where the buyer does not prove the sale of another home (Itv. 26. § (1) f))
- **Home swap**: an individual who sells another home within 5 years before or 1 year after the purchase pays duty only on the difference in market values (Itv. 21. § (2) b))
- **Exempt**: home purchases made with the family home-creation allowance (CSOK) or a CSOK Plusz loan (Itv. 26. § (1a) f))
- *(2026 data, source Itv. (Act XCIII of 1990) consolidated text in force from 1 Oct 2026, net.jogtar.hu)*

### VAT (ÁFA)

- **27% standard** (Áfa tv. 82. § (1)) — the highest standard rate in the EU; next Finland 25.5%, then Croatia, Denmark and Sweden 25% (2026 data, source European Commission TEDB VAT rates, situation on 3 Nov 2026, `https://ec.europa.eu/taxation_customs/tedb/`)
- **Reduced 5% on new homes** (new flat ≤150 m² in a multi-unit building / new single-dwelling house ≤300 m², Áfa tv. 82. § (2) and Annex 3 Part I rows 50–51) — **no end date**: Act LXXX of 2026 § 122 stops the 2024 amendment (Act LV of 2024 § 53 and § 57 points 1 and 8) from entering into force, which would have ended the rate on 31 Dec 2026 and kept it in 2027–2030 only for projects whose building permit became final or whose simple notification was acknowledged by then; the Áfa tv. text in force from 1 Jan 2027 keeps rows 50–51 (2026 data, source Magyar Közlöny 2026/183 of 30 Nov 2026, `https://magyarkozlony.hu/hivatalos-lapok/rxBwAVK3uWx1nZev87gM6b05d4785aee9/dokumentumok/30e8e8c2ca778b496b2092fb6e8ac5b0b5538606/letoltes`, and Áfa tv. consolidated text in force from 1 Jan 2027, net.jogtar.hu; what the 2024 provisions did per epitesijog.hu, 30 Nov 2026, secondary)
- **ENACTED**: Act LXXX of 2026 on amending tax and related acts (egyes adózási tárgyú és más kapcsolódó törvények módosításáról), promulgated in Magyar Közlöny 2026/183 on 30 Nov 2026; § 122 is in force from 1 Dec 2026 (computed: § 128 (1), the day after promulgation). Earlier stages: announced in the 2027 budget speech on 19 Oct 2026 (secondary: telex.hu 19 Oct 2026); bill T/927, submitted 27 Oct 2026 (secondary: RSM Hungary, `https://www.rsm.hu/blog/adotanacsadas/oszi-adocsomag-2026-a-legjelentosebb-vallalati-adovaltozasok`), adopted by the Országgyűlés on 24 Nov 2026 (secondary: epitesijog.hu, 30 Nov 2026, `https://epitesijog.hu/14115-mar-az-orszaggyules-is-elfogadta-2027-evben-is-maradhat-az-5-os-lakasafa`)

### Capital gains (PIT)

- **15%** flat (Szja tv. 8. § (1))
- **5-year holding schedule** — one schedule for all real estate (Szja tv. 62. § (4)); taxable share of the computed gain: **100%** in the year of acquisition and the following year, **90%** in the 2nd year after the year of acquisition, **60%** in the 3rd, **30%** in the 4th, **0%** from the 5th; if the acquisition cost cannot be established, taxable income = 25% of the proceeds (62. § (3)) (2026 data, source Szja tv. (Act CXVII of 1995) consolidated text in force from 1 Oct 2026, net.jogtar.hu)

### Rental income — private accommodation (STR)

- **Fizetővendéglátó tételes átalányadó** (Szja tv. 57/A. § (4)): **HUF 150,000/habitable room/yr** in Budapest — the only settlement over the 2m guest-night trigger — and **HUF 38,400/room/yr** in every other settlement; raised from 38,400 on 1 Jan 2025, both rates unchanged for tax year 2026. Full conditions + NAV list timing in `--rental` (2026-11-04 verified, source: NAV information booklet 10 published 2026-02-03)

### Total transaction cost (buyer side)

- Standard resale: est. ~4.5–6% (computed: 4% transfer duty + lawyer fee est. 0.5–2% of price)
- First-home (under-35, ≤15M HUF): est. ~2.5–4% with the full reduction (computed: duty halved to 2% + lawyer fee est. 0.5–2%); Itv. 26. § (6) grants a reduction of up to 50%
- New build from the developer: price includes VAT (5% while the reduced rate applies); transfer duty 0 up to HUF 15M, reduced up to HUF 30M, full 4% above — est. ~0.5–2% (lawyer fee only) below HUF 15M, ~4.5–6% in total above HUF 30M (computed from the rates above)
- Lawyer fee: freely agreed between client and lawyer (Üttv. (Act LXXVIII of 2017) 30. § (1), text in force from 1 Oct 2026, net.jogtar.hu); there is no statutory scale, and 0.5–2% of price is an unsourced indicative range — get a written quote

### Future risk

- 5% new-home VAT: the 31 Dec 2026 end date is gone — Act LXXX of 2026 § 122 (Magyar Közlöny 2026/183, 30 Nov 2026) stopped the phase-out, so the rate runs with no end date (see the VAT lines above); only a new act can change it
- **Wealth tax (vagyonadó) — ENACTED: 2026. évi LXXV. törvény, promulgated 30 Nov 2026, in force 31 Dec 2026**: annual tax on a person's net wealth above **HUF 1bn** (one allowance per person, spouses separately) at **1%** on the tax base up to HUF 99bn and **1.5%** above (§ 9, § 12(1)); status taken on 31 Dec, self-assessed return and payment by 31 Aug of the following year, with a return only where tax is due (§ 8(2), § 29(1)). **Non-residents** are taxed only on Hungarian real estate, rights over or linked to it, shares in companies formed under Hungarian law and shares in foreign-registered companies holding Hungarian real estate as defined in the duty act (§ 7(2)), deducting only debts tied to those assets; for such a company the share is pro-rated on its Hungarian properties less debts directly tied to acquiring, building, maintaining or improving them (§ 18). Hungarian property is valued in a fixed order: a transaction value from the last 12 months, else one up to 10 years old indexed with NAV's calculator, else NAV's national mass-valuation model (flats, holiday homes, plots); an independent valuer's market value may replace an indexed or model value, and a recent transaction value only exceptionally, and a valuer's figure of HUF 500m or more must come from a court-registered expert (§§ 19, 21, 23). Where the model value was used lawfully, NAV can depart from it only if it proves the property's real parameters were not entered (§ 31(5)); a valuer whose breach yields under 70% of real value is fined HUF 100,000 (§ 36(10)). No main-residence exemption. NAV may grant deferral or instalments for liquidity hardship — up to 12 months, exceptionally up to 24 months, especially for housing property or company shares (§ 30). The act enters into force on the 31st day after promulgation (§ 39), 31 Dec 2026 (computed); for 2026 the tax year runs from that day (§ 42(1)), so the first status date is 31 Dec 2026 and the first return and payment are due by 31 Aug 2027 (2026 data, source Magyar Közlöny 2026/183, `https://magyarkozlony.hu/hivatalos-lapok/rxBwAVK3uWx1nZev87gM6b05d4785aee9/dokumentumok/30e8e8c2ca778b496b2092fb6e8ac5b0b5538606/letoltes`). Earlier stages: draft for public consultation 6–14 Oct 2026; bill T/930 submitted 27 Oct 2026 (bill number per Index 29 Oct 2026, secondary, `not verified to a primary source — 2026-12-01`); adopted by the Országgyűlés on 24 Nov 2026 (source kormany.hu, `https://kormany.hu/hirek/megszavazta-az-orszaggyules-megduplazott-csaladi-potlek-adojovairas-az-alacsonyabb-keresetueknek-kibovitett-kata-vagyonado-nyugdijemeles`; its summary puts the 1% band on the first HUF 100bn, the promulgated act on HUF 99bn); tracked in `shared/regulatory-watch.md`
- Currency volatility: EUR/HUF ranged 349.53–396.38 over the 12 months to 3 Nov 2026 (a 13.4% swing, computed as (high − low) / low; low 16 Jun 2026, high 9 Mar 2026) and 349.53–430.65 over five years (a 23.2% swing; high 13 Oct 2022) (computed from ECB euro reference rates, `https://data-api.ecb.europa.eu/service/data/EXR/D.HUF.EUR.SP00.A`)

---

## Section: `--rental`

### Long-term residential

- **Lakástörvény** (Lakástv., Act LXXVIII of 1993) covers every flat; the Ptk. (Civil Code) applies where the Act is silent (1. § (1), (3))
- A lease is valid only in writing (2. § (5)); the Act sets no notarisation requirement
- A fixed-term lease, or one running until a stated condition, ends when the term expires or the condition occurs (23. § (2)); 1–3 yr fixed terms are common (wisdom, not data — no statistic sourced)
- Unpaid rent: the landlord must first demand payment in writing; if the tenant has not paid within 8 days, the landlord may terminate in writing within a further 8 days (25. § (1)) (2026 data, source Act LXXVIII of 1993 consolidated text in force from 1 Oct 2026, net.jogtar.hu)

### Short-let (Airbnb, Booking)

- **Registration**: a private host notifies the local **jegyző** (kereskedelmi hatóság), who registers the unit and issues a certificate showing the accommodation type; the host requests a tax number from NAV on form T101 (co-owners: T201), because commercial accommodation is a VAT-taxable service (2026 data, source NAV information booklet 10, published 2026-02-03)
- **Budapest VI District (Terézváros)**: **BAN on STRs from 1 January 2026** (decree 26/2024 (X.31.) after a two-week resident vote from 2 Sep 2024, held online or in person : 20.52% turnout, 54% for the ban (hvg.hu, secondary, `https://hvg.hu/kkv/20240916_Terezvaros-2026-tol-betiltja-az-Airbnb-t`); the Kúria rejected the government office's challenge in Köf.5.023/2025/4, 11 Nov 2025 (source kuria-birosag.hu, `https://kuria-birosag.hu/hu/onkugy/kof502320254-szamu-hatarozat`); two constitutional complaints against § 2, received by the Alkotmánybíróság on 5 Mar 2026 (IV/801/2026) and 25 Mar 2026 (IV/1038/2026), were admitted on 16 Nov 2026 and are pending (no decision text on the case pages read 2026-12-22, source alkotmanybirosag.hu, `https://alkotmanybirosag.hu/ugyadatlap/?id=FAD4170B3A7E27A9C1258DB60061E4B4` and `https://alkotmanybirosag.hu/ugyadatlap/?id=3418AD363FAFC26FC1258DCA005C2639`); a separate complaint against the same § 2 (IV/836/2026, filed 9 Mar 2026) was rejected on 16 Nov 2026 without a ruling on the merits, because the operator did not prove the decree affected it, and the court said it would examine the points raised in other cases (source alkotmanybirosag.hu, `https://media.alkotmanybirosag.hu/2026/11/sz_iv_836_2026.pdf`)) — the decree sets the yearly usable days of magánszálláshely and egyéb szálláshely units at 0 (2. §), adopted under the Kertv. 12. § (5a) a)–b) authorisation (substantive rule Kertv. 6/D. § (3)–(5), which covers only these two accommodation types; consolidated text in force from 1 Oct 2026, net.jogtar.hu). The district jegyző enforces it with a fixed administrative fine of HUF 200,000 for a natural-person or sole-trader operator or HUF 2,000,000 for a legal person or other organisation, no on-the-spot fine, plus a 45-day temporary closure, both applied without discretion (3.–6. §) (2026 data, source decree 26/2024 (X.31.) text, `https://njt.jog.gov.hu/jogszabaly/2024-26-SP-5Y255`). Per the mayor, the district has inspected with NAV and the police since the first week of January 2026 and reported 633 on-site inspections, 57 proceedings (33 closed) and HUF 28M in fines in total (Népszava 19 May 2026, secondary, `https://nepszava.hu/3322830_airbnb-terezvaros-betiltas-lakaskiadas-birsag`); that article's 'up to several million HUF' fine wording is superseded by the decree's fixed amounts; only hotels, guesthouses, and community accommodations may operate legally
- **Budapest VII District (Erzsébetváros)** — stage 1: building decree **33/2025 (IX.24)** (amends 25/2018 XII.21), in force **25 Sept 2025**, caps NEW commercial accommodation at **10% of a building's residential floor area**, ground-floor only, rooms min 8 m² single / 12 m² double / +4 m² per extra bed, en-suite bathroom (WC, washbasin, shower) per room, panzió only with ≥6 rooms + breakfast room (building code 25/2018 (XII.21.) § 6 (6) a)–e), text in force from 25 Sep 2025, net.jogtar.hu); the decree has no transitional clause — per THT (secondary) it applies to new authorisation procedures, so operating units may continue
- **Budapest VII District** — stage 2: decree **46/2025 (XII.10)** sets STR usable days/yr to **ZERO from 1 Jan 2026** unless a **társasház** (condominium) agreement exists (then 365) — units registered by 31 Dec 2025 must file the agreement by 31 Dec 2026 (same zero-day mechanism as District VI, with a condo-consent carve-out)
- **Budapest city-wide STR/NTAK registration moratorium 1 Jan 2025 – 31 Dec 2026** (a national Act whose scope is limited to Budapest's administrative area — not a municipal decree) — the commercial authority may not register any new magánszálláshely or egyéb szálláshely (Kertv. 11/H (1), inserted by Act LVI of 2024, in force 1 Jan 2025), except where the classification request was filed by 31 Dec 2024 (11/H (2)); for units registered by 31 Dec 2024 a change of operator cannot be registered until 31 Dec 2026 (11/H (3)), so a buyer of a registered Budapest STR unit cannot be registered as its operator before 1 Jan 2027; **expires 31 Dec 2026 — the consolidated Kertv. text on net.jogtar.hu still says 31 Dec 2026 (read 2026-11-04, `https://net.jogtar.hu/jogszabaly?docid=a0500164.tv`); unless Parliament amends 11/H, registrations reopen 1 Jan 2027 subject to district rules. Host associations asked for an extension: MAKE for one year, reported 11 Sep 2026, when the MTÜ said its review is ongoing (turizmus.com, secondary, `https://turizmus.com/cikk/szabalyozas/meghosszabbitanak-airbnb-moratoriumot-maganszallasadok-mtu-felmeres`), then MAKE, FATOSZ, FMKE and FSZKSZ jointly on 14 Oct 2026, to 31 Dec 2027; no bill or government decision was reported by then (jogihirek.hu 27 Oct 2026, secondary, `https://jogihirek.hu/ingatlan/lejar-az-airbnb-moratorium-mi-valtozik-januar-1-jetol-budapesten`). The government's 2027 budget-foundation bill, submitted 10 Nov 2026 as T/1018, would move the end date to 31 Mar 2027 and was not yet adopted, per the Józsefváros council proposal published 19 Nov 2026 (`https://jozsefvaros.hu/downloads/2026/11/3-rovidtavu-szallashelyek-szabalyozasa-pdf.pdf?ver=20261119160812`); the bill text was not read (not verified to a primary source — 2026-11-25) — watch**
- **Other districts (checked 2026-10-23; VIII, XIII and I re-checked 2026-11-25)**: District I adopted a zero-day decree on 19 Nov 2026, in force 1 Jan 2027; no other zero-day rule adopted outside VI and VII. A 27 Oct 2026 round-up knew of no new restriction in District XI or the outer districts and, citing Adózóna's May summary, named IX as the only inner district that had not tabled one (jogihirek.hu, secondary, `https://jogihirek.hu/ingatlan/lejar-az-airbnb-moratorium-mi-valtozik-januar-1-jetol-budapesten`); for any other district, verify with its jegyző or in its decrees at `https://njt.jog.gov.hu/`.
  - **District V (Belváros-Lipótváros)**: building code 6/2020 (I.30.) §75(3) and §76(4) cap accommodation units in existing residential buildings at **5% of the building's independent units** in the mixed city-centre zones. This is a cap, not a ban (source belvaros-lipotvaros.hu).
  - **District VIII (Józsefváros)**: ADOPTED — decrees **29/2026 (XI. 26.)** (amending the JÓKÉSZ building code 45/2023 (XII. 14.)) and **30/2026 (XI. 26.)**, adopted and promulgated 26 Nov 2026, in force **1 Jan 2027**, on the concept adopted 25 Jun 2026 and after partnership consultation on the JÓKÉSZ amendment 9–19 Sep 2026. A new STR unit (magánszálláshely, egyéb szálláshely or közösségi szálláshely) may open only while the district count stays within **3.5% of the district's flats** (counted on 1 January of the previous year); the district paper puts the current share at 3.52%, so in practice there would be no net new units. Sub-district caps run from 1% to 5% (5% in Palotanegyed and Corvin). The per-building cap is **15%**, measured as the STR units' share of the net floor area of the building's flats and accommodation units. In existing buildings a new unit also needs the condominium's indefinite consent (decree 30/2026, which the JÓKÉSZ applies to flats in condominiums and cooperative houses and to other properties and their owners); a refusal must give reasons. Consent is presumed for units registered before 1 Jan 2027, but the condominium may withdraw it with reasons (damage or danger to the building or harm to its appearance, conflict with other commercial uses in the building, disturbance of residents) from the first day of the fourth month after its decision. Operators must post an information sign with the NTAK number and a phone line answered at all times (source [26 Nov 2026 meeting page](https://jozsefvaros.hu/otthon/onkormanyzat/ules/kepviselo-testulet-rendes-ulese-2026-november-26/) + [proposal](https://jozsefvaros.hu/downloads/2026/11/3-rovidtavu-szallashelyek-szabalyozasa-pdf.pdf?ver=20261119160812) + decree texts [29/2026](https://njt.jog.gov.hu/jogszabaly/2026-29-SP-5Y257) and [30/2026](https://njt.jog.gov.hu/jogszabaly/2026-30-SP-5Y257), read 2026-11-27; concept notice `https://jozsefvaros.hu/otthon/hirdetotabla/hirek/2026/07/elfogadtuk-a-rovidtavu-szallaskiadas-jozsefvarosi-szabalyozasi-koncepciojat/`, consultation notice `https://jozsefvaros.hu/otthon/hirdetotabla/hirek/2026/09/partnersegi-egyeztetes-a-keruleti-epitesi-szabalyzat-eseti-modositasarol-mondja-el-velemenyet-es-vegyen-reszt-online-forumunkon/` + Józsefvárosi Újság `https://jozsefvarosujsag.hu/kis-novekedest-sem-engednek-egyelore-nem-letesulhet-tobb-airbnb-a-keruletben/`).
  - **District XIII**: PROPOSED, adoption not confirmed. The consultation draft would have allowed STRs only where the condominium or cooperative general assembly consents by resolution; a revised decree, recommended by the Legal and Public Safety Committee on 18 Nov 2026, was item 4 on the agenda of the 3 Dec 2026 council meeting. The council met that day, but no outcome for item 4 was published by 5 Dec 2026 (the district's decree list and njt.jog.gov.hu end at decree 22/2026 (XI. 10.)). Units registered by 31 Dec 2026 keep **365 days** unless the condominium's founding deed or SZMSZ (or the cooperative's statutes) bans the use, or the general assembly bans it for the flat under them; the limit then drops to 0 once 180 days have passed after the jegyző learns of the ban. Units registered from 1 Jan 2027 get **0 days** unless the general assembly has consented for the flat by resolution and those documents do not ban it (then 365). Fines HUF 200,000 (natural person / sole trader) or HUF 2,000,000 (legal person or other organisation); in force 1 Jan 2027 if adopted. The district counts 1,100–1,200 STR flats (source budapest13.hu `https://www.budapest13.hu/hirdetmenyek/rovid-tavu-lakaskiadas`, [council meetings page](https://www.budapest13.hu/kepviselo-testuleti-ulesek/), [proposal](https://www.budapest13.hu/wp-admin/admin-ajax.php?action=omtr_download&group=ulesek&item=eloterjesztes_szallashelyrendelet_2026_IGO.pdf&id=261203-1&name=eloterjesztes_szallashelyrendelet_2026_IGO.pdf&hash=1) and [draft decree](https://www.budapest13.hu/wp-admin/admin-ajax.php?action=omtr_download&group=ulesek&item=melleklet_szallashelyrendelet_2026_IGO.pdf&id=261203-1&name=melleklet_szallashelyrendelet_2026_IGO.pdf&hash=1), read 2026-12-03; [3 Dec 2026 council news](https://www.budapest13.hu/hirek/uj-tamogatas-a-tarsashazak-biztonsaganak-noveleseert/), [district decree list](https://www.budapest13.hu/rendeletek/feed/) and [njt.jog.gov.hu decree 22/2026](https://njt.jog.gov.hu/jogszabaly/2026-22-SP-5Y262)).
  - **District I (Budavár)**: ADOPTED — decree **37/2026 (XI. 19.)**, adopted and promulgated 19 Nov 2026, in force **1 Jan 2027**, after a non-binding online poll (58.6% of 4,503 respondents for a full ban) and a draft put to consultation on 22 Oct 2026. STR usable days are **0** district-wide, with exceptions: Várnegyed (Castle District) units registered by 31 Dec 2026 keep 365 days until 31 Dec 2027 only; outside the Várnegyed, units in non-condominium buildings keep 365 days, and units in condominium-type buildings registered by 31 Dec 2026 keep 365 days until 31 Dec 2027 and from 1 Jan 2028 only once condominium consent is filed with the jegyző (0 days from the day that consent lapses or is withdrawn). Units registered from 2027 in condominium-type buildings get no exception. Fines up to HUF 200,000 (natural person / sole trader) or HUF 2,000,000 (legal person) and a 45-day ban on the activity; where the limit is 0 days a repeatable fine may replace the ban (source [budavar.hu notice, 23 Nov 2026](https://budavar.hu/itt-a-rendelet-2028-tol-a-varon-belul-tiltott-a-rovid-tavu-lakaskiadas/) + [decree text](https://doc.budavar.hu/view.php?id=3243955); poll result `https://budavar.hu/budavari-onkormanyzat-megvan-a-rovid-tavu-lakaskiadasrol-szolo-keruleti-szavazas-eredmenye/`).
  - Revisit 2027-01-01 for the XIII decree: tabled for the 3 Dec 2026 council meeting, no outcome published by 5 Dec 2026.
- **Budapest STR stock and its growth**: data not publicly available — verify with NTAK (run under MTÜ supervision) at `https://info.ntak.hu/` or the district jegyző. For scale, Budapest's hotels and similar establishments had 23,629 bedrooms in 2025. The same series counts only 95 holiday and other short-stay establishments in Budapest, while District XIII alone counts 1,100–1,200 STR flats (above), so the series evidently leaves out private STR flats (inference from those counts) (2025 data, source Eurostat tour_cap_nuts2, HU11, NACE I55.1 / I55.2, `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/tour_cap_nuts2?geo=HU11`)
- **Kata — check before relying on it for STR income**: kata (Kata tv., 2022. évi XIII. törvény) is open only to full-time (főfoglalkozású) sole traders. NAV ends kata status from the day before any revenue from real-estate letting, or from a kifizető (payer, incl. a foreign payer; taxi services excepted), is received. The tax is HUF 50,000/month tételes adó, plus a 40% különadó on kisadózói revenue above HUF 18M/yr. Confirm with NAV or an adótanácsadó before treating platform-paid STR income as kata revenue (2026 data, source NAV information booklet 99, published 2026-02-20)
- **Fizetővendéglátó tételes átalányadó** (itemised flat-rate tax on private accommodation, Szja tv. 57/A. § (4)) — **HUF 150,000 per habitable room per year** in settlements whose guest-nights exceeded **2 million in the second year before the tax year**; **HUF 38,400/room/yr everywhere else**. **Budapest is the only settlement on that list** (guest-nights above 2m in both 2023 and 2024). Rate rose 38,400 → 150,000 on **1 Jan 2025** (+290.6%) — NOT a 2024 change (NAV's 2024 information booklet still stated a flat HUF 38,400/room nationwide); both rates unchanged for tax year 2026. NAV republishes the qualifying-settlement list **by 31 January each year** — check it before assuming the low rate (2026-10-23 verified, source: NAV information booklet 10 published 2026-02-03 + NAV notice 2025-01-17, `https://nav.gov.hu/ado/szja/A_fizetovendeglatokat_erinto_valtozasok`)
- *Short-let rules re-verified 2026-10-23: Kertv. 11/H via njt.hu + belvaros-lipotvaros.hu; Terézváros 26/2024 + Kúria Köf.5.023/2025/4 via THT; Erzsébetváros 46/2025 via net.jogtar.hu; Józsefváros via jozsefvaros.hu; District XIII via budapest13.hu; registration + fizetővendéglátó tételes átalányadó via NAV information booklet 10. Erzsébetváros 33/2025 rules re-read 2026-11-03 in the consolidated building code 25/2018 (XII.21.) § 6 (6); Lakástv. and Kertv. 6/D. § and 12. § (5a) read 2026-11-03 (net.jogtar.hu); Terézváros decree 26/2024 text read 2026-11-03 (terezvaros.hu). District I draft decree via budavar.hu, Józsefváros council pages via jozsefvaros.hu and District XIII via budapest13.hu re-checked 2026-10-28*

---

## Section: `--work=<profession>`

### Sources

- **NFSZ (Nemzeti Foglalkoztatási Szolgálat)**: `https://nfsz.munka.hu/`
- **Profession.hu** — biggest: `https://www.profession.hu/`
- **Jobline.hu**, **Karrier.hu**, **LinkedIn HU**

### Self-employment

- **EV (Egyéni vállalkozó)** = sole trader
- **Kft. (Korlátolt felelősségű társaság)** = limited; **min HUF 3M törzstőke**, each member's törzsbetét min HUF 100,000 (Ptk. 3:161 (1) and (4); 2026 data, source njt.hu, 2013. évi V. törvény)
- **ÁFA** alanyi adómentesség (small-business VAT exemption) threshold: **HUF 20M** annual domestic sales in 2026 (HUF 18M in 2025, HUF 12M in 2024); scheduled **HUF 22M in 2027** and **HUF 24M in 2028**; new electors must declare to NAV by 31 Dec (2026 data, source NAV press release 2025-12-10, `https://nav.gov.hu/sajtoszoba/hirek/Jo_hir_a_kkv-knak_tovabb_emelkedik_az_alanyi_adomentesseg_hatara`)
- **Kata** (Kata tv., 2022. évi XIII. törvény): HUF 50,000/month tételes adó for full-time (főfoglalkozású) sole traders; 40% különadó on kisadózói revenue above HUF 18M/yr (HUF 1.5M per taxed month if kata does not cover the whole year). Kata status ends on revenue from a kifizető (business payer, incl. a foreign payer; taxi services excepted) or from real-estate letting, so the limit is on who pays, not on a list of occupations (2026 data, source NAV information booklet 99, published 2026-02-20). **ENACTED 30 NOV 2026 — this regime closes to new entrants**: 2026. évi LXXVI. törvény (Kevta tv., Magyar Közlöny 2026/183 of 30 Nov 2026) voids choices of this regime notified after 30 Nov 2026 (except a new sole trader's notification at the start of activity) and lets only those in it on 31 Dec 2026 stay; their monthly tax rises to HUF 75,000 from 1 Jan 2027 and HUF 100,000 from 1 Jan 2028, and the Kata tv. is repealed from 1 Jan 2029, when remaining payers move to the new regime unless they opt out by 31 Dec 2028. The new kata, from 1 Jan 2027: HUF 100,000/month full-time or HUF 50,000 otherwise in 2027 (tied to the minimum wage from 2028), a HUF 22M annual limit with 40% különadó above it, invoicing to companies allowed, with a kiegészítő adó where 15% of revenue from kifizetők exceeds the year's flat tax; anyone with revenue from ÖVTJ'25 6820 (letting or operating own or rented property) in the year of choosing cannot choose it, and such revenue ends the status (2026 data, source Magyar Közlöny 2026/183, `https://magyarkozlony.hu/hivatalos-lapok/rxBwAVK3uWx1nZev87gM6b05d4785aee9/dokumentumok/30e8e8c2ca778b496b2092fb6e8ac5b0b5538606/letoltes`, Kevta tv. §§ 4(5), 5(1)(e), 7, 8, 14, 16 and 28–30)

### Salary benchmarks (KSH)

- **National, full-time employees, 2025**: gross **median HUF 565,238/month** (~€1,543); gross **average HUF 705,014/month** (~€1,924) (2025 data, source KSH STADAT 20.1.1.39, `https://www.ksh.hu/stadat_files/mun/hu/mun0046.csv`)
- **Average gross by county of the employer's registered seat** (county level, not city level; multi-site employers are counted where they are registered):
  - Budapest: HUF 851,211 in 2025 (~€2,323); HUF 943,294 in H1 2026
  - Győr-Moson-Sopron (Győr): HUF 737,115; Hajdú-Bihar (Debrecen): HUF 620,449; Csongrád-Csanád (Szeged): HUF 612,368; Baranya (Pécs): HUF 607,525 (all 2025)
  - National: HUF 705,014 in 2025; HUF 772,751 in H1 2026
  - (2026 data, source KSH STADAT 20.2.2.9, `https://www.ksh.hu/stadat_files/mun/hu/mun0206.html`, updated 2026-11-18; EUR at the ECB reference rate of 366.43 HUF, 22 Oct 2026)
- **Minimum wage (minimálbér, from 1 Jan 2026)**: **HUF 322,800/month gross** (+11.0% vs HUF 290,800 in 2025; ~€881 at 366.43 HUF/EUR); guaranteed minimum wage (garantált bérminimum, skilled/diploma): **HUF 373,200/month gross** (~€1,018) (2026 data, source KSH STADAT 20.1.1.62, `https://www.ksh.hu/stadat_files/mun/hu/mun0190.html`, updated 2026-02-27)

---

## Section: `--risks`

### Primary national sources

| Source | URL | What it gives |
|---|---|---|
| **HungaroMet Nonprofit Zrt.** (took over the tasks of OMSZ, which was dissolved without legal successor on 31 Dec 2023 — 547/2023. (XII. 12.) Korm. rendelet 13. § (1)) | `https://www.met.hu/` · climate portal: `https://eghajlat.met.hu/` | Weather, climate observations + projections (2026 data, source net.jogtar.hu 547/2023 + met.hu; 2026-10-23 verified) |
| **OVF (Országos Vízügyi Főigazgatóság)** | `https://www.ovf.hu/` · flood hazard + risk maps (ÁKK 2nd review): `https://vizeink.hu/terkepek-es-tovabbi-kapcsolodo-dokumentumok/` · drought index: `https://aszalymonitoring.vizugy.hu/` | Water management, **flood maps**, drought monitoring (HDI index, 133 stations) (2026 data, source ovf.hu + vizeink.hu; 2026-10-23 verified) |
| **SZTFH Földtani Szolgálat** (SZTFH is the general legal successor of MBFSZ — 2021. évi XXXII. tv. 34/A. § (1); predecessor institutes MBFSZ, MFGI, ELGI and MÁFI per sztfh.hu) | `https://sztfh.hu/tevekenysegek/foldtani-tevekenyseg` · maps: `https://map.hugeo.hu` | Geology, geophysics, hydrogeology; GeoBank holds data on close to 270,000 shallow and deep boreholes (2026 data, source sztfh.hu + net.jogtar.hu consolidated 2021. évi XXXII. tv.; 2026-11-03 verified) |
| **VÁTI** ❌ DEPRECATED — dead on 2026-10-23 (vati.hu does not resolve); verify with **Lechner Tudásközpont** (runs TeIR; regional-planning unit) | `https://lechnerkozpont.hu/` | Spatial planning |
| **HUN-REN Kövesligethy Radó Seismological Observatory** | `https://seismology.hu/` | Seismicity, historic damaging quakes, felt-quake reports (2026 data, source seismology.hu; 2026-10-23 verified) |

### Specific risks

- **Flood** — major risk:
  - **25% of national territory exposed to flood hazard** (undated, source OVF — vizugy.hu Árvízi direktíva page; 2026-10-23 verified); ármentesített (flood-protected) area **2,057 thousand ha** ≈ 22% of the 93,025 km² territory (computed: 20,570 ÷ 93,025) (2025 data, source KSH STADAT 15.1.1.40 + 8.1.1.1); OVF's ice-defence page puts more than 23% of the territory in the floodplain (ártér), home to ~2.5 million people (source OVF Jégvédekezés page, dated 2023-03-16 — rates/figures may have changed since) — a floodplain measure, whereas vizugy.hu cites the 25% hazard exposure as its reason for mapping a 1,000-year (0.1%) scenario — national figures, not a parcel-level claim; check the parcel on the OVF flood maps
  - **2,148,000 residents** in protected floodplains would be exposed without defence works; modelled property risk without defence HUF 606bn/yr (2025-corrected, source OVF ÁKK 2nd review 'Védett árterek kockázati statisztikai értékelése', dated 2026-01-14)
  - **Duna + Tisza** primary, incl. Tisza tributaries such as the Szamos and Maros; OVF hazard maps cover the Duna, Tisza, Dráva and Balaton sub-basins (source vizugy.hu Tisza + Árvízi direktíva pages; 2026-11-03 verified)
  - **Icy floods** (jeges árvíz) build up fast, leaving minimal time to prepare; 30% of the dyke breaches recorded in the Carpathian Basin are linked to ice; the 1956 icy flood destroyed Bogyiszló (source OVF Jégvédekezés page, dated 2023-03-16 — rates/figures may have changed since); "green flood" (zöldár, early-summer flood wave) (wisdom, not data)
  - **4,484 km** árvízvédelmi fővédvonal (main flood-defence line) (2025 data, source KSH STADAT 15.1.1.40)
  - **Tisza 2000 flood**: Szolnok record **1,041 cm** on 19 Apr 2000 (source KÖTIVIZIG, '25 éve vonult le az évszázad árvize', 16 Apr 2025, `https://www.kotivizig.hu/kozep-tisza-videki/hireink/ovf-hirek/25-eve-vonult-le-az-evszazad-arvize` — rates/figures may have changed since; the table in KÖTIVIZIG's 'Árvízvédelem' PDF of 2023-07-05, `https://www.kotivizig.hu/kozep-tisza-videki/arvizvedelem-vizkarelharitas/arvizvedelem`, prints the date as 2001.04.19); Tisza record at Szeged **1,009 cm on 21 Apr 2006** (source vizugy.hu OVF Tisza page); Duna June 2013 flood wave (Budapest)
- **Drought**: Great Plain (Alföld) — OVF reports drought frequency and intensity rising in measured values and long-term forecasts; live HDI drought index from 133 monitoring stations at `https://aszalymonitoring.vizugy.hu/` (2026 data, source ovf.hu Vízhiány elleni védekezés; 2026-10-23 verified)
- **Heat waves**: increasing — the national-average annual count of forró napok (Tmax ≥35 °C) rose by 3 and of fagyos napok (frost days) fell by 22 over the 124-year homogenised record (source HungaroMet, eghajlat.met.hu adatsorok elemzése; 2026-10-23 verified)
- **Earthquake**: Carpathian Basin seismicity moderate overall, lower in the inner (Hungarian) Pannonian Basin than at the basin margins; more active zones Komárom–Mór–Berhida, Eger, Kecskemét, Dunaharaszti, Jászság, Békés; largest recorded Komárom 1763 (est. M6.1 on the observatory's seismicity page; its past-quakes list gives M6.2 and also carries an uncertain Savaria 455 event, M6.6?); damaging M5.5–6 events statistically every 40–50 years, moderate-damage events every 15–20 years; most recent entry in the observatory's past-quakes list: Tenk 2013 (M4.8, building damage over HUF 600M); soft sediments + high groundwater amplify shaking (source HUN-REN Kövesligethy Radó Seismological Observatory, seismology.hu; 2026-10-23 verified)
- **Storm**: damaging windstorms in Budapest on 20 Aug 2006 (gusts above 120 km/h, 5 deaths) and 1 Mar 2008 (a 120 km/h windstorm across the north-west, Budapest, Pest county and Békés; trees uprooted and buildings damaged nationwide); HungaroMet's 2022 review mentions no derecho — Budapest-Pestszentlőrinc logged 18 stormy days (gust ≥15 m/s) in 2022 against a 1991–2020 normal of 30, none in August (source HungaroMet, met.hu Éghajlati visszatekintő › Elmúlt évek időjárása 2006, 2008 and 2022, `https://www.met.hu/eghajlat/magyarorszag_eghajlata/eghajlati_visszatekinto/elmult_evek_idojarasa/`; 2026-11-03 verified)

### Build-era hazards

Rules of thumb (wisdom, not data) — era boundaries are rough; inspect the specific building.

| Era | Hazards |
|---|---|
| **Pre-1900** | No DPC, lead paint, asbestos cement starts |
| **1900–1990 (Soviet/communist era)** | Asbestos common; dated heating; panel buildings (panelház) |
| **Panelház 1960s–1980s** | **569,576** dwellings with panel outer walls = 12.4% of all 4,580,538 dwellings (computed 569,576 ÷ 4,580,538), of them 514,655 occupied and 54,921 unoccupied, plus 255,775 with middle/large-block or cast-concrete walls (2022 final census data, source KSH Népszámlálás 2022 database, table WBL005 'Dwellings by type of ownership, county and type of settlement', `https://nepszamlalas2022.ksh.hu/api/dataflows/WBL005/V67/d/TIME_PERIOD:2022,LAKAS_OCS,FALA_V`) — rates/figures may have changed since; the preliminary table 2.2.6 gave 509,534 of 3,981,515 occupied dwellings (superseded); earlier ~800k units (superseded); energy-inefficient; gradual refurbishment |
| **1990s–2000s** | Improving insulation |
| **Post-2008** | Energy-certificate era (176/2008 in force 1 Jan 2009, 11. § (1)); energy requirements under 7/2006. (V. 24.) TNM rendelet, and for building-permit applications filed after 31 Oct 2023 the rules referring to 9/2023. (V. 25.) ÉKM rendelet; a building permitted on an earlier application must reach the near-zero energy level if its occupancy application is filed after 30 Jun 2024 (312/2012. Korm. rendelet 77/E. §, as set by 200/2023. (V. 25.) Korm. rendelet 19. §; source Magyar Közlöny 2023/78) |

### Mandatory at sale

| Document | Required because | Validity |
|---|---|---|
| **Energetikai tanúsítvány** (energy certificate) | Required for sale or lease of an existing building / unit (176/2008. (VI. 30.) Korm. rendelet 1. § (3) b)); for a unit's lease only where the lease was signed after 31 Dec 2015 (12. § (1)); mandatory for the sale of an existing building or unit since 1 Jan 2012 — the original 11. § (2) made certification of existing buildings for a sale or a lease of over one year (original 1. § (3) b)) voluntary until 31 Dec 2011 (net.jogtar.hu time-state 2009-01-01 to 2009-03-31); seller shows it by contract signing and hands it over by handover (3. § (3)); energy class must appear in sale / rental ads (3. § (2a)) | **5 years** (8. § (1); shortened from 10 years by 200/2023. (V. 25.) Korm. rendelet with effect from 1 Nov 2023); if requirement values or the classification method change, an older certificate serves a sale / lease only until the 60th day after the change (8. § (2)) — the amending 200/2023 replaced 'ten' with 'five' in 8. § (1) (11. §) and sets no transitional term for certificates issued before 1 Nov 2023 (source Magyar Közlöny 2023/78) — check an older certificate with a tanúsító before relying on it; certifier fee capped at HUF 5,500 per started hour, plus itemised costs and VAT (10. § (1), (3)) (2026 data, source net.jogtar.hu consolidated 176/2008, time-state from 2026-01-06; 2026-11-03 verified) |
| **Tulajdoni lap** | Title deed extract | Current |
| **Lawyer-countersigned deed** (ügyvédi ellenjegyzés) or notarial deed (közokirat) | Required for land-registry registration — a private deed qualifies only if countersigned by a lawyer or in-house counsel of a Hungarian regional bar (Inytv. = 2021. évi C. tv. 35. § (2); main provisions in force since 15 Jan 2025 per 92. § (2)) (2026 data, source net.jogtar.hu consolidated Inytv., time-state from 2026-10-01; 2026-10-23 verified) | At sale |

### Climate change projections

- **Summer warming** in HungaroMet's regional climate-model runs (SRES A1B + pessimistic RCP8.5): national average **+1.3–2.2 °C for 2021–2050** and **more than +4 °C** in the last decades of the century (source HungaroMet, met.hu klímamodellezés — modellkísérletek; 2026-10-23 verified)
- **Observed**: Budapest annual mean temperature **+1.7 °C** over its 124-year homogenised record (90% CI 1.4–2.1 °C) (source HungaroMet, eghajlat.met.hu; 2026-10-23 verified)
- **Reduced summer precipitation** (Pannonian basin drying) — summer decrease statistically significant by century-end in two of the runs; more autumn + winter precipitation, especially in the south (same HungaroMet source)
- **More frequent heatwaves**: hőségnapok (Tmax ≥30 °C) **+20 to +50 days/yr** by 2071–2100 vs 1971–2000 in all three HungaroMet simulations (source HungaroMet, met.hu klímamodellezés — éghajlati szélsőségek)
- **Tisza valley**: in the Közép-Tisza area four flood waves since 1999 (1999, 2000, 2006, 2010) exceeded the design flood levels valid until 2014, and flood waves are lasting longer (source KÖTIVIZIG 'Árvízvédelem' PDF, 2023-07-05 — rates/figures may have changed since); nationally, record flood levels fell one after another after 2000, and OVF links more extreme, less predictable hydrological hazards to climate change (source OVF Árvízvédelem page, dated 2023-03-16, `https://www.ovf.hu/arvizvedelem-vizkarelharitas/arvizvedelem/arvizvedelem`)

---

## Section: `--mains`

### Sources

- **Víziközmű-szolgáltatók** — regional or municipal water + sewer operators (OVF list of 41), e.g. **Fővárosi Vízművek Zrt.** (Budapest water) + **Fővárosi Csatornázási Művek Zrt.** (Budapest sewer), **Debreceni Vízmű Zrt.**, DMRV, ALFÖLDVÍZ (source vizugy.hu Víziközmű üzemeltetők list, page © 2013–2021 — rates/figures may have changed since; named Budapest + Debrecen operators' sites live, 2026-10-23 verified)
- Sewer connection: **84.6% of population** connected to urban wastewater collecting systems (2024 data, source Eurostat env_ww_con, updated 2026-09-18) — rates/figures may have changed since; 1,045 communes (községek) had no public sewer system at all, 888 of them with fewer than a thousand residents (2019 data, source State Audit Office (ÁSZ) analysis citing KSH, `https://www.asz.hu/dokumentumok/Elemzes_szennyviz-es-vizszennyezes.pdf`) — rates/figures may have changed since
- Rural: **szippantós (cesspit)** common — **8.7% of population** relies on storage tanks emptied by truck to treatment plants (2024 data, source Eurostat env_ww_con, IND_TANK) — rates/figures may have changed since

### Costs

| Scenario | Cost (HUF) |
|---|---:|
| Mains connection | ~800,000–2,500,000 (est.) |
| Septic upgrade | ~1,500,000–4,000,000 (est.) |
| Bored well | ~1,500,000–3,500,000 (est.) |

Est. = contractor-cost ranges researched 2026-04 and not traced to a primary price source; distance to the main, depth, soil and permits drive the price, so get 2–3 written quotes. Operator fees for calibration, Fővárosi Vízművek service area (2026 price list, gross incl. 27% VAT unless stated): household connection plan up to NA25 mm **HUF 78,000**, utility coordination **HUF 111,000**, traffic-management plan **HUF 99,000**; water-utility development contribution (víziközmű-fejlesztési hozzájárulás) **HUF 373,000 per m³/day** of drinking-water capacity in Budapest, plus 27% VAT; cesspit emptying in Budaörs (households, hose under 30 m) **HUF 13,315 per trip**. Construction is quoted separately and other operators set their own rates (2026 data, source Fővárosi Vízművek Díjszabások, `https://www.vizmuvek.hu/hu/kezdolap/informaciok/dijszabasok/dijszabasok`; 2026-12-01 verified)

---

## Cost benchmarks (HU 2026)

| Work | Cost (HUF) |
|---|---:|
| Energetikai tanúsítvány | est. 50,000–150,000 |
| Lawyer (ügyvéd) | est. 0.5–2% of price (fee freely agreed, Üttv. 30. § (1)) |
| Visszterhes illeték (transfer tax) | 4% (2% on the part above HUF 1bn; max HUF 200M per property) |
| Realtor commission | est. 3% (~paid by seller; agencies charge roughly 2–5% of the agreed price + VAT, secondary: Bank360, updated 5 Jan 2026, `https://bank360.hu/blog/lakaseladas-koltsegei`) |
| **Total transaction cost (buyer)** | **est. ~4.5–6%** of price (computed: 4% duty + lawyer fee est. 0.5–2%) |
| Roof renovation | est. 3,000,000–8,000,000 |
| Asbestos abatement | est. 500,000–3,000,000 |
| Energy retrofit (Class E → A) | est. 8,000,000–20,000,000 |
| Panelház refurbishment | est. 5,000,000–12,000,000 (per unit) |
| Heat pump | est. 2,500,000–5,000,000 |
| Solar PV (5kW) | est. 1,800,000–3,500,000 |

*est. rows: indicative ranges dating from the playbook's April 2026 release (the lawyer range spans the 0.5–1% and 1–2% figures it carried), not traced to any published price index, fee scale or survey — get 2–3 written quotes (árajánlat) before budgeting. Only the transfer-duty row is statutory (Itv. consolidated text in force from 1 Oct 2026, net.jogtar.hu).*

## Active fiscal incentives (2025-2026)

- **Otthon Start Program** (Korm. rendelet 227/2025. (VII. 31.), applications from 1 Sep 2025): interest capped at **3%**, loan up to **HUF 50M**, term up to **25 years**, **10% minimum down payment** (unless extra collateral); price caps **HUF 100M flat / HUF 150M single-dwelling house** and **HUF 1.5M per m²**; a **2-year eligibility period** of Hungarian social-security insurance (or listed equivalents); applicants aged 18+ who are Hungarian citizens, EU/EEA nationals exercising residence in Hungary beyond 3 months, or third-country nationals with long-term residence status. **Not strictly first-time buyers**: no own dwelling in a built-up area (belterület) in the past 10 years, but earlier ownership of a share worth ≤ HUF 15M, or of at most a 50% share in one dwelling at a time, does not disqualify (§ 4); a state mortgage (for 20% of the loan) with a ban on sale and encumbrance is registered for 5 years after the loan contract (purchase) or the occupancy permit (build) (§ 9) (2026 data, source decree consolidated text in force from 6 Mar 2026, net.jogtar.hu). **Closed to new applications from 28 Oct 2026**: after that, applications only until the preclusive deadline of 15 Nov 2026 and only where the sale contract was signed, the building-permit procedure started or the simple notification was filed by 31 Oct 2026; the decree is repealed from 16 Nov 2026, and applications filed and loan relationships created before 16 Nov 2026 stay under its rules as in force on 15 Nov 2026 (Korm. rendelet 298/2026. (X. 27.) §§ 57–58, 61–62, Magyar Közlöny 2026/159; § 58 as amended by Korm. rendelet 411/2026. (XI. 3.) § 5, Magyar Közlöny 2026/164; consolidated text https://njt.jog.gov.hu/jogszabaly/2026-298-20-22)
- **Wekerle Plusz lakásszerzési kölcsön** (Korm. rendelet 298/2026. (X. 27.), in force from 28 Oct 2026, replacing Otthon Start): state interest-subsidised loan to buy or build a home, up to **HUF 50M** over up to **25 years**; the borrower pays at most **3% for a new home / 5% for a used home** (§ 32); **10% minimum down payment** unless extra collateral (§ 35); price caps **HUF 100M flat / HUF 150M single-dwelling house, tanya or farm centre** and **HUF 1.5M per m²**, indexed to the KSH new-home price index from 1 Jan 2028 (§§ 14–15); applicants aged 18 up to the day of their 45th birthday when applying (§ 2 (1) 4.) who are Hungarian citizens, EU/EEA nationals exercising residence beyond 3 months, third-country nationals with long-term residence or stateless persons, once per person, spouses or partners jointly (§ 4); no share of 50% or more in a dwelling now or before (joint applicants' shares in the same dwelling added together), unless every such dwelling was worth ≤ HUF 30M, was demolished or ordered demolished, or came with a statutory usufruct whose holder still lives there (§ 11); the eligibility rules (§§ 4–12) set no social-security period; register residence there within 180 days, then live there, not hand its use to others and not use it for other purposes for 5 years, with a state mortgage (20% of the loan) plus a ban on sale and encumbrance for 5 years from the loan contract (purchase) or for the build and 5 years after the occupancy permit (build) (§§ 19–20, 26, 28) (2026 data, source Magyar Közlöny 2026/159 of 27 Oct 2026, `https://magyarkozlony.hu/dokumentumok/41af2e7fb680e524f3030a4dd74c1cdd846ef22e/megtekintes`)
- **CSOK Plusz** (Korm. rendelet 518/2023. (XI. 30.)): subsidised loan for married couples (wife under 41, with pregnancy / adoption exceptions) at max **3%** during the subsidy period, up to **HUF 15M / 30M / 50M** by existing and committed children, plus a **HUF 10M non-refundable child-bearing support** for the second and each later child born or adopted after the application; purchases with the loan are exempt from transfer duty (2026 data, source decree consolidated text in force from 6 Mar 2026 + Itv. 26. § (1a) f), net.jogtar.hu)
- **5% VAT on new homes** (flat ≤150 m², single-dwelling house ≤300 m²): no end date — Act LXXX of 2026 § 122 (Magyar Közlöny 2026/183, 30 Nov 2026) stopped the phase-out planned for 31 Dec 2026 — see `--tax`
- **Rezsicsökkentés** (utility cost cap): below-market household gas + electricity prices — the 19 Oct 2026 budget speech said its rules stay unchanged in 2027 (secondary: telex.hu, announcement)
- Bankmonitor (bank-product comparison site): its 11 Feb 2026 article cited expected 2026 price rises of 8–10% in Budapest, 7% in larger provincial cities and 5–7% in smaller settlements (secondary: `https://bankmonitor.hu/mediatar/cikk/tobb-mint-10-milliot-sporolhatsz-a-legolcsobb-lakashitellel-2026-februarjaban/`); its 24 Aug 2026 analysis measured +12% nationally and +8% in Budapest over the 12 months after the July 2025 Otthon Start announcement (secondary: `https://bankmonitor.hu/mediatar/cikk/otthon-start-egy-ev-alatt-12-kal-dragultak-a-lakasok-megis-ez-a-legszelidebb-tamogatasi-sokk-az-elmult-evtizedben/`) (2026 data); Otthon Start closed to new applications on 28 Oct 2026 (see above); for measured price change use the KSH house price index in `--price`

## Common listing platforms

- **Ingatlan.com** — the largest portal per secondary press (see `--price` › Listing platforms)
- **Otthonterkep.hu**, **Ingatlannet** — other portals (relative size not measured — wisdom, not data)
- **Otthonajánló** — maintenance page on 2026-11-03

## Caveats unique to HU

- **Currency: HUF** (volatile vs EUR; can swing 10-20%) — material for non-HUF buyers
- **27% VAT** (highest in EU) — but new homes 5%, with no end date since Act LXXX of 2026 (promulgated 30 Nov 2026) stopped the phase-out planned for 31 Dec 2026
- **Otthon Start Program** (1 Sep 2025) — 3% capped-rate mortgage causing market distortion; price caps HUF 100M flat / HUF 150M house / HUF 1.5M per m²; closed to new applications from 28 Oct 2026 (late filings to 15 Nov 2026 only where the sale contract, building-permit procedure or simple notification dates from 31 Oct 2026 or earlier) and replaced by the Wekerle Plusz loan (Korm. rendelet 298/2026. (X. 27.): at most 3% new / 5% used homes, ages 18 up to the 45th birthday) — see Active fiscal incentives
- **Terézváros (Budapest VI) STR ban from 1 Jan 2026** — first major Hungarian STR ban
- **Other Budapest districts**: VII has a zero-day rule unless the condominium agrees (see `--rental`). V, VIII and XIII, checked 2026-10-23 (VIII and XIII again 2026-10-28, VIII, XIII and I again 2026-11-27, XIII again 2026-12-03 and 2026-12-05), have caps or rules in preparation rather than bans: V caps accommodation units at 5% of a building's units in its mixed city-centre zones (KÉSZ 6/2020 (I.30.) §75(3), §76(4); source belvaros-lipotvaros.hu); VIII adopted caps on 26 Nov 2026, in force 1 Jan 2027 (decrees 29/2026 and 30/2026 (XI. 26.); source jozsefvaros.hu + njt.jog.gov.hu); XIII had a decree tabled for its 3 Dec 2026 council meeting, with no outcome published by 5 Dec 2026: units registered by 31 Dec 2026 keep 365 days unless the condominium bans STR use, units registered from 2027 get 0 days unless the condominium general assembly consents (source budapest13.hu). I adopted a zero-day decree, 37/2026 (XI. 19.), on 19 Nov 2026, in force 1 Jan 2027: 0 days district-wide from 1 Jan 2027 except in non-condominium buildings outside the Várnegyed; units registered by 31 Dec 2026 keep 365 days to the end of 2027, then none in the Várnegyed and, in condominium-type buildings elsewhere, only with condominium consent (source budavar.hu + njt.jog.gov.hu; see `--rental`)
- **Földforgalmi törvény** (Land Transfer Act):
  - Non-EU/EEA natural persons **prohibited** from acquiring agricultural land; legal persons too, save statutory exceptions (Földforgalmi tv. 9. § (1))
  - Hungarian and EU/EEA citizens who are not registered farmers (földműves) are capped at **1 ha** total holding, close relatives of the seller excepted (10. § (2)-(3)); registered farmers (agricultural qualification, or failing that at least 3 years of farming in Hungary on their own account) may hold up to **300 ha** (16. § (1)); every buyer pledges to farm the land personally and keep it in agricultural use for **5 years** (13. § (1)) (2025 data, source Act CXXII of 2013 consolidated text in force from 24 Dec 2025, net.jogtar.hu)
- **Non-agricultural property bought by a foreign (külföldi) natural or legal person** needs a permit from the capital / county government office (fővárosi és vármegyei kormányhivatal) where the property lies; statutory processing time 45 days; refused where public or municipal interest is harmed — since 3 Jan 2026 that includes ignoring the pre-emption tools of a local identity-protection decree (Korm. rendelet 251/2014. (X. 2.) §§ 2-6, text in force from 3 Jan 2026, net.jogtar.hu); whether an EU/EEA national needs the permit is not stated in the decree — verify with the kormányhivatal
- **Local identity protection (Act XLVIII of 2025, text in force from 1 Jul 2025)**: a municipality may by decree create a **pre-emption right** on sales to a 'betelepülő' (a natural person with no property, residence or stay address in the settlement) — ranked the municipality first, then the owner of an adjoining plot, then a property owner in the settlement (the last two only with title held for at least 5 years) — exercisable within 30 days; it may also restrict registering a residence there. Check the settlement's decree before signing (2025 data, source Act XLVIII of 2025 §§ 7-9, net.jogtar.hu)
- **Wealth tax (vagyonadó)** — HUF 1bn net-wealth allowance, 1% / 1.5%, non-residents taxed on Hungarian real estate; ENACTED (2026. évi LXXV. törvény, promulgated 30 Nov 2026), in force 31 Dec 2026, first status date 31 Dec 2026 — see `--tax` Future risk
- **Panelház** (569,576 dwellings with panel outer walls, 514,655 of them occupied, see `--risks`) (2022 data, source KSH Népszámlálás 2022 final results, database table WBL005) — rates/figures may have changed since; energy-inefficient Soviet-era panel buildings
- **Tisza + Duna flood risk** — 25% of national territory on floodplain
- **Capital gains 15% PIT** with 5-year holding schedule (taxable share 100% / 100% / 90% / 60% / 30% / 0% from the acquisition year on, Szja tv. 62. § (4))
- **First-home reduction**: under-35 first-home buyer + property ≤15M HUF = up to 50% transfer duty reduction (Itv. 26. § (6))
- **Visszterhes illeték cap**: HUF 200M per property
- **Társasház** (condominium) financial health critical
- **Földforgalmi törvény** amended by Act XCVII of 2025 (in force 24 Dec 2025): pre-emption procedure (incl. municipal pre-emption under the 2025 Local Identity Protection Act), lease (haszonbérlet) approval and rice-farm (rizstelep) lease rules; the consolidated text carries a further change in force from 15 Jan 2027 (2025 data, source Act CXXII of 2013 consolidated text and amendment notes, net.jogtar.hu)
- **Otthon Start is not strictly first-time-buyer** — prior owners of a share worth ≤ HUF 15M, or of at most a 50% share in one dwelling, still qualify (Korm. rendelet 227/2025. (VII. 31.) § 4); strong distortion expected on sub-HUF 50M stock
- **Buda Hills (II, XII)** premium ~1.5× over outer Pest, 1.36–1.95× by district pair (computed from KSH Ingatlanadattár 2025 district averages; see `--price` › Compute)

## Reddit / forum sources

- **r/hungary** — biggest community
- **r/budapest**
- **r/PersonalFinanceHU** (smaller)
- **Hungarian Conservative**, **Daily News Hungary**, **Hungary Today** (English)
- **Portfolio.hu** (financial)

## Verification authorities

| Authority | When to call |
|---|---|
| **Földhivatal Online** (DÁP / Ügyfélkapu+ login) | Cadastral map copies, társasház (condominium) data, survey data |
| **E-ING** (e-land registry) + **TAKARNET** (B2B, via lawyer / bank) | Title verification — tulajdoni lap copies come from E-ING since 1 Sep 2025; TAKARNET keeps e-certified map + land-use sheet copies (2026 data, source takarnet.hu + foldhivatal.hu; 2026-10-23 verified) |
| **NAV (tax authority)** | Transfer tax + PIT |
| **Local önkormányzat** | Építményadó + telekadó rates + permits |
| **Ügyvéd** (lawyer) or **közjegyző** (notary) — registration needs a lawyer-countersigned or notarial deed (Inytv. 35. § (2)) | Closing process |
| **Társasházi képviselő** | If apartment |
| **OVF** + the regional **vízügyi igazgatóság** (12 VIZIG directorates) | Flood risk, dyke status, drought |
| **HUN-REN Kövesligethy Radó Seismological Observatory** | Seismic history of the locality |

## Source URL templates

| Source | URL pattern |
|---|---|
| Földhivatali Portál (Földhivatal Online) | `https://www.foldhivatal.hu/` |
| E-ING (tulajdoni lap, e-land registry) | `https://landing.eing.foldhivatal.hu/` |
| TAKARNET | `https://www.takarnet.hu/` |
| KSH | `https://www.ksh.hu/` |
| Ingatlan.com | `https://ingatlan.com/` |
| MNB | `https://www.mnb.hu/` |
| HungaroMet (took over OMSZ tasks 1 Jan 2024) | `https://www.met.hu/` |
| OVF | `https://www.ovf.hu/` |
| SZTFH Földtani Szolgálat (ex-MBFSZ) | `https://sztfh.hu/tevekenysegek/foldtani-tevekenyseg` |
| NAV (tax) | `https://nav.gov.hu/` |
| Magyar Közút (traffic) | `https://kozut.hu/` |
| Budapest Közút (Budapest city roads) | `https://budapestkozut.hu/` |
| OVF flood hazard + risk maps | `https://vizeink.hu/terkepek-es-tovabbi-kapcsolodo-dokumentumok/` |
| KSH flood-defence table (15.1.1.40) | `https://www.ksh.hu/stadat_files/kor/hu/kor0040.html` |
| HUN-REN seismology | `https://seismology.hu/` |
| Eurostat wastewater connection (env_ww_con) | `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/env_ww_con?geo=HU` |

## Status

✅ **Fully populated** as of 2026-04-25 (geological-survey body (SZTFH Foldtani Szolgalat) corrected 2026-09-18 per sztfh.hu). Rental tracker entries re-checked 2026-10-21 (December regwatch wave, run early; see shared/regulatory-watch.md).
**Coverage check**: pricing (KSH + MNB), traffic (Magyar Közút), tax (építményadó + telekadó local + 4% transfer + 27% VAT (5% new) + 15% CGT 5-yr exempt + fizetővendéglátó tételes átalányadó), rental (Terézváros STR ban from 1 Jan 2026), work, risks (flood 25% territory + drought + Soviet-era panelház), mains all have primary government sources.
**Confidence**: HIGH for items re-read against statute, decree or official statistics in the 2026-10-23 refresh or the gap-closing pass that followed it (sources read 2026-11-03) — transfer duty (Itv.), 27% / 5% VAT (Áfa tv.; the phase-out stopped by 2026. évi LXXX. törvény § 122, Magyar Közlöny 2026/183, read 2026-12-01) plus the EU rate comparison (EC TEDB), CGT schedule (Szja tv. 62. §), the home exemptions in seven local tax decrees and the Debrecen tax rows (decree 45/2013), Otthon Start (closed to new applications from 28 Oct 2026), Wekerle Plusz (Korm. rendelet 298/2026, in force from 28 Oct 2026) + CSOK Plusz decree terms, Földforgalmi tv. limits + Act XCVII of 2025, the 251/2014 foreign-buyer permit, the Budapest registration moratorium (Kertv. 11/H), the Terézváros ban, the Lakástörvény lease rules, the fizetővendéglátó rates, KSH 2025 price benchmarks + Q2 2026 index, ECB FX and its computed swings, the Eurostat sewer-connection shares, the KSH Census 2022 panel-dwelling count and the `--work` figures (Ptk., NAV, KSH); HIGH for the content of the wealth tax act (2026. évi LXXV. törvény, Magyar Közlöny 2026/183 of 30 Nov 2026), which is ENACTED, in force 31 Dec 2026. MEDIUM for district / city price levels (KSH 2024 averages, a year behind the 2025 rise; the 2025 column is OTP's bank analysis, secondary), the rest of `--risks` (flood, storm, climate, seismic and energy-certificate rows re-sourced to OVF / KÖTIVIZIG / HungaroMet / KSH / HUN-REN / Magyar Közlöny; build-era rows are wisdom; KÖTIVIZIG's own 2025 account dates the Szolnok flood record 19 Apr 2000, where its older PDF table prints 2001), the `--mains` operator list (page © 2013–2021), District VIII and I STR decrees (adopted Nov 2026, in force 1 Jan 2027) and District XIII STR rules (proposed), whether EU/EEA nationals need the 251/2014 permit (not stated in the decree) and HUF FX volatility forecasts (rapidly changing). LOW for the 2027 rezsicsökkentés continuation announced on 19 Oct 2026 but not legislated, the Bankmonitor price expectations (secondary) and the est. ranges with no primary price source: the energy-certificate, lawyer, realtor and works rows in Cost benchmarks and the `--mains` cost rows (calibrated on Fővárosi Vízművek 2026 fees).

### Per-section verification (overrides playbook-level date)

| Section | Last verified | Verifier | Notes |
|---|---|---|---|
| `--price` | 2026-12-01 | 2026-12-01 maintenance run | KSH revised its 2025 STADAT price averages (tables updated 16 Nov 2026; Budapest used homes now 1,207,000 HUF/m²) and the Q2 2026 index (106.7, +10.6% y/y), and its Ingatlanadattár now publishes 2025 district and city averages, which replace the 2024 column and the Buda Hills premium inputs (now 1.52×); OTP's Értéktérkép 2026/1 figures stand unchanged. |
| `--tax` | 2026-10-23 | 2026-11-04 maintenance run | Budapest XIII and Debrecen rates were re-read on the decrees and the 4% duty on Itv. 19. §. Both bills have since been promulgated in Magyar Közlöny 2026/183 of 30 Nov 2026: the 5% new-home VAT has no end date (2026. évi LXXX. törvény § 122) and the wealth tax is 2026. évi LXXV. törvény (see the VAT and wealth-tax lines above). |
| `--work=<profession>` | 2026-12-01 | 2026-12-01 maintenance run | KSH wage tables (STADAT 20.1.1.39, and 20.2.2.9 updated 18 Nov 2026), Ptk. 3:161, NAV's kata booklet and the kata law in Magyar Közlöny 2026/183 were re-read; every figure stands unchanged. |
| `--mains` | 2026-12-01 | 2026-12-01 maintenance run | Eurostat env_ww_con (updated 18 Sep 2026) still gives 84.6% of the population on sewer collecting systems and 8.7% on storage tanks for 2024, and the ÁSZ count of communes without public sewer stands. Fővárosi Vízművek's connection-plan, utility-coordination and traffic-plan fees are now HUF 78,000, 111,000 and 99,000; the development contribution and the Budaörs cesspit fee are unchanged. |
| Cost benchmarks (HU 2026) | 2026-12-01 | 2026-12-01 maintenance run | The transfer duty was re-read in Itv. 19. § (1) (4%, 2% above HUF 1bn, HUF 200M cap per property) and the freely agreed lawyer fee in Üttv. 30. § (1). The realtor estimate is now set against a 2–5% + VAT market range (Bank360, secondary). |
| Caveats unique to HU (legal / fiscal items) | 2026-10-23 | 2026-10-23 refresh + gap-closing pass | VAT, Otthon Start, Földforgalmi tv. limits, Act XCVII of 2025, CGT, first-home duty and duty cap re-read on statute / decree texts; foreign-buyer permit (251/2014) + local identity-protection pre-emption added; Otthon Start closure + Wekerle Plusz (298/2026) and the Buda-premium line (computed from KSH 2024 district averages) updated 2026-11-03; FX, flood and panelház items not re-verified |
| Verification authorities | 2026-10-23 | 2026-10-23 refresh wave | Földhivatal Online / E-ING / TAKARNET split, lawyer-or-notary rule (Inytv. 35. § (2)), OVF + VIZIG and seismology rows |
| `--rental` | 2026-11-05 | 2026-11-05 maintenance run | The Terézváros ban stands on decree 26/2024 and now cites the Kúria's decision of 11 Nov 2025 directly. Kertv. 11/H still expires on 31 Dec 2026 with no extension bill reported after the host associations' joint request of 14 Oct 2026, the Józsefváros and Budavár rules remain proposals, and NAV's flat-rate tax is unchanged. |
| `--risks` | 2026-12-02 | 2026-12-02 maintenance run | Re-read on its sources on 2026-12-02: HungaroMet's legal basis (547/2023. Korm. rendelet 13. §) and climate pages, the OVF and vizugy.hu flood and drought pages, KSH STADAT (2,057 thousand ha protected, 4,484 km main defence line, 93,025 km²), the second ÁKK review (2,148,000 residents, HUF 606bn a year), the seismological observatory, the 2022 census wall-type table and the 176/2008 and Inytv. texts all hold. The 2000 Szolnok flood peak is now dated 19 Apr 2000 from KÖTIVIZIG's own 2025 account; its older PDF table prints 2001. |

## Extension TODOs

- [ ] Per-district építményadó + telekadó rates table
- [ ] Otthon Start eligibility decision tree (first-time owner + SSN history)
- [ ] CSOK Plusz family home benefit eligibility
- [ ] Panelház refurbishment subsidy availability per district
- [ ] Föld Forgalmi Act non-EU agri-land prohibition flow
- [ ] Tisza + Duna flood zone overlay
- [ ] Társasház financial health rubric
- [ ] HUF FX hedging recommendation for non-HUF buyers
- [ ] Budapest district-by-district STR rules tracker (VI zero days; VII zero days without a társasház agreement; V 5% per-building cap; VIII caps and I zero days adopted, in force 1 Jan 2027; XIII rules tabled for the 3 Dec 2026 council meeting, no outcome published by 5 Dec 2026 — revisit 2027-01-01)
- [ ] Buda Hills vs Pest premium multiplier history

## Update history

- **2026-04-25** — Initial population
- **2026-05-27** — Tier-1 corrections: transfer duty, CGT schedule, ÁFA threshold, 2026 minimum wage
- **2026-07-02** — Short-let rules re-verified (Erzsébetváros decrees 33/2025 + 46/2025)
- **2026-08-07** — Fizetővendéglátó tételes átalányadó re-verified (NAV)
- **2026-09-18** — Geological-survey body corrected to SZTFH Földtani Szolgálat (sztfh.hu)
- **2026-10-21** — Rental tracker entries re-checked (December regulatory-watch wave, run early)
- **2026-10-23** — Refresh wave plus a gap-closing pass; refresh counts are changed / confirmed / not verified. Status date kept at 2026-04-25: `--rental` and `--risks` remain open after the gap-closing pass (their fixes were corrected on review and are not confirmed closed); `--price`, `--tax`, `--mains` and Cost benchmarks were closed in that pass, and `--work` was re-verified in the refresh (job-board standing not verified).
  - Country profile 4 / 2 / 5 — settlements 3,155 (KSH, 1 Jan 2026); EUR/HUF 366.43 (ECB, 22 Oct 2026) with its 12-month range; cadastre access via E-ING (title-sheet copies since 1 Sep 2025) + KAÜ login. Postcodes, 23 districts and "since 1971" not verified
  - `--price` 4 / 0 / 11 — benchmarks replaced with KSH 2025 annual averages + Q2 2026 index (+10.2% y/y); eight district / city rows untraced, kept and labelled est.; Buda Hills factor, MNB report and ingatlan.com ranking not verified
  - `--rental` 8 / 6 / 6 — registration route (jegyző + NAV T101); Terézváros vote + Kúria Köf.5.023/2025/4; moratorium restated as national law (Kertv. 11/H) incl. the operator-change bar and the 1 Jan 2027 reopening; districts V, VIII, XIII and I added; kata framing corrected. Lakástörvény lines, District VI fine levels and STR-stock growth not verified
  - `--work` 3 / 3 / 2 — Kft capital (Ptk. 3:161), AAM threshold HUF 20M in 2026 (NAV), kata rules (NAV booklet 99), KSH median / average earnings, 2026 minimum wages (KSH)
  - `--tax` 15 / 6 / 3 — 2026 local-tax maxima + Budapest XIII rates and exemptions; communal tax and settlement-tax abolition from 2027 added; transfer-duty detail (Itv.); 5% VAT lapse on 31 Dec 2026 with the 2027–2030 transition; single 5-year CGT schedule; draft wealth tax added (PROPOSED, NOT ENACTED). Debrecen row, "many districts charge 0", "highest in EU" and lawyer 1–2% not verified
  - `--traffic` 1 / 1 / 5 — Budapest Közút added; kozut.hu unreachable, so the NIF label, ÁNF term and road examples are not verified
  - `--risks` 13 / 3 / 10 — OMSZ replaced by HungaroMet; OVF flood + drought map links; VÁTI deprecated; flood exposure restated with OVF / KSH figures; main flood-defence line 4,484 km; Szeged 2006 record; earthquake rewritten (HUN-REN); energy-certificate validity 10 → 5 years; Inytv. 35. § (2) countersignature; HungaroMet climate projections. Tisza 2000, icy / green floods, derecho 2022, panelház ~800k and build-era rows not verified
  - `--mains` 3 / 0 / 3 — operators per the OVF list; sewer connection 84.6% + cesspit 8.7% (Eurostat 2024); cost rows unsourced
  - Cost benchmarks 0 / 1 / 10 — transfer-duty cap added; market cost rows unsourced
  - Active fiscal incentives 5 / 6 / 1 — Otthon Start + CSOK Plusz decree terms; Wekerle Plusz, the 2027 VAT continuation and rezsicsökkentés marked announced, not legislated; Bankmonitor forecast not verified
  - Caveats unique to HU 8 / 3 / 1 (legal / fiscal items) — VAT, Otthon Start, Földforgalmi tv. limits, Act XCVII of 2025, CGT, first-home duty; foreign-buyer permit (251/2014), local identity-protection pre-emption + wealth-tax pointer added; other-districts STR caveat and the district item under Extension TODOs corrected (V has a 5% per-building cap, not a ban)
  - Verification authorities 4 / 1 / 2; Source URL templates 3 / 6 / 1 (E-ING, HungaroMet, Budapest Közút + citation sources added; kozut.hu unreachable); foreign-buyer rules 0 / 5 / 1 (EU/EEA permit question open); listing platforms and forum sources: liveness only, no change
  - Gap-closing pass (sources read 2026-11-03); counts are confirmed / changed / relabelled, totals 19 / 18 / 22. `--price` 11 / 3 / 3: district and city rows sourced to KSH Ingatlanadattár 2024 averages, with OTP Értéktérkép 2025 figures (secondary); EUR recomputed at 366.43; Buda premium computed (1.61×); MNB 2025 figures sourced; ingatlan.com ranking relabelled secondary press. `--tax` 3 / 4 / 1: home exemptions from seven local decrees; Debrecen rows from decree 45/2013; "highest in EU" confirmed (EC TEDB); FX swing computed from ECB rates (13.4% over 12 months, 23.2% over five years); lawyer fee est. 0.5–2% (freely agreed, Üttv. 30. § (1)). Cost benchmarks 1 / 0 / 10: market rows labelled est. `--mains` 0 / 0 / 3: cost rows est., calibrated on the Fővárosi Vízművek 2026 price list. `--rental` 2 / 1 / 2: Lakástörvény lines read on the Act (written form, no notarisation rule); STR-stock growth replaced by "data not publicly available" with Eurostat hotel bedrooms for scale. `--risks` 2 / 8 / 2: derecho 2022 replaced by the HungaroMet-documented 2006 and 2008 storms; panelház stock from KSH Census 2022 preliminary results (509,534 occupied panel dwellings); Tisza 2000, icy-flood and Tisza-valley lines sourced to KÖTIVIZIG / OVF, with the Szolnok record-date conflict shown; build-era rows labelled wisdom. Active fiscal incentives 0 / 2 / 1: Wekerle Plusz enacted (Korm. rendelet 298/2026, Magyar Közlöny 2026/159), Otthon Start closed to new applications from 28 Oct 2026, Bankmonitor line re-sourced. Caveats (Buda-premium and Otthon Start lines) and Common listing platforms aligned
- **2026-11-04** — Maintenance run: closed `--price`, `--tax`, `--rental`, `--work=<profession>`, `--risks`, Cost benchmarks (HU 2026); still open `--mains`.
- **2026-11-05** — Maintenance run: closed `--price`, `--rental`, `--work=<profession>`, `--risks`, `--mains`, Cost benchmarks (HU 2026); still open `--tax`.
- **2026-12-01** — Maintenance run: closed `--price`, `--work=<profession>`, `--risks`, `--mains`, Cost benchmarks (HU 2026); still open `--tax`, `--rental`.
- **2026-12-02** — `--risks` re-read against its sources and its Per-section note rewritten; the 2000 Szolnok flood peak dated from KÖTIVIZIG; still open `--tax`, `--rental`.
