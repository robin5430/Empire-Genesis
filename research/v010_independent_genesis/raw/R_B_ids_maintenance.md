# R_B – Industrial Data Systems (B) & Maintenance Intelligence (C) – Raw Research

- Project: EMPIRE GENESIS V010 – Independent Genesis XXL
- Retrieved: 2026-12-17
- Method: 28 WebSearch queries (mode "standard"). **WebFetch was blocked in this session** (DNS failure for justement.ch and getmaintainx.com, i.e. hosts outside the allowed network list). As a result, **all findings are E3 (search snippet / search-engine summary only)**. No page was read in full. Numbers below are what the search snippets said and must be verified on the primary page before anyone relies on them.
- No contacts, no sign-ups, no forms.
- Rule: "nicht gefunden" = searched, not found. It does NOT mean "does not exist".

---

## 1. Candidate B – Industrial Data Systems (ETIM / BMEcat / PIM content)

### 1.1 Market structure facts (Switzerland)

| Fact | Source | Reliability |
|---|---|---|
| Verein **ETIM Schweiz** founded 04.09.2020 by the two existing "Stabsstellen" **ELDAS** (Elektro Datenbank Schweiz, electrical, ETIM Stabsstelle since 2009) and **IGH** (HVAC/sanitary). It gives members advice on implementing ETIM. | technik-und-wissen.ch, "Produktdaten strukturiert zur Verfügung stellen" | E3 |
| In Swiss/DACH electrical online wholesale, **ETIM and BMEcat count as equally important**, so suppliers have to deliver at least two standards. BMEcat also covers editorial texts, prices, images and delivery terms. | same | E3 |
| The ETIM standard (and ETIM BMEcat guideline) is **free to use**. Money is only paid for the classification and data work. | itek.de search results; itek.de ETIM-BMEcat page | E3 |
| ELDAS numbers appear in Swiss manufacturer price lists next to GTIN/EAN (example: digitalSTROM price list CH 2022). | digitalstrom.com PDF | E3 |
| Large manufacturers run this work in-house with their own platforms. Examples: Siemens "Partner Information Manager" (ETIM, eCl@ss, UNSPSC), ABB "Artikelstammdaten" pages for distributors, Phoenix Contact BMEcat data provisioning. | siemens.com, abb.com, phoenixcontact.com | E3 |
| EM Elektro-Material, Otto Fischer, Winterhalter+Fenner: specific supplier data requirements | **nicht gefunden** | – |
| ELDAS fees / data-pool terms for suppliers | **nicht gefunden** | – |
| Swiss-based ETIM/BMEcat data agencies | **nicht gefunden** (no Swiss provider came up in 3 searches) | – |

### 1.2 Competitors / reference providers (B)

| Name | URL | Country | Offering | Target | Prices (sourced) or "nicht öffentlich" | Notes |
|---|---|---|---|---|---|---|
| ITEK | https://www.itek.de/en/services/ai-based-etim-services | DE | "AI-based ETIM services", data services, ETIM classification, initial portfolio check, Omni Channel Stream (PIM) | Manufacturers (electrical/SHK) | nicht öffentlich ("customised quote") | Says it can usually assign about 95% of products to an ETIM class in the initial check. Already sells **AI-based** ETIM classification, which is exactly the proposed wedge for B. |
| automa.net | https://automa.net/de/data-enrichment-service | DE | ETIM-enriched product data as a service, delivered as BMEcat/CSV/API | Wholesalers / installers / shops | nicht öffentlich: priced "pro Projekt" by number of article numbers, fields and format | Shows coverage before the offer, so data comes from its own existing data pool. |
| Akeneo PIM | https://akeneo.com/compare-editions | FR | PIM SaaS + free Community Edition | Mid-market / enterprise brands | Growth Edition about USD 25k–45k per year (G2 / aggregators, conflicting). Not published by the vendor. | Raised USD 46M Series C (2019) and USD 135M Series D (2022, Summit Partners). Acquired Unifai (AI enrichment, 2023). |
| Pimcore | (pimcore.com, not fetched) | AT | Open-source PIM/MDM/DXP | Mid/enterprise | One comparison page said "from EUR 34,200/year" for a managed offering (plan unclear) | E3, unverified |
| Contentserv | https://www.contentserv.com | DE (Munich) | PIM/PXM, DAM, syndication, digital shelf analytics | Brands, FMCG, industrial | nicht öffentlich | Acquired by Centric Software (Dassault Systèmes) at EUR 220M enterprise value, announced 25.02.2025 |
| Stibo Systems | https://www.stibosystems.com | DK | MDM/PIM supporting industry standards incl. ETIM | Enterprise | nicht öffentlich | Industry standards solution sheet (DE) |
| Syndigo | https://syndigo.com | US | Content syndication / PIM; joined ETIM Germany | Enterprise brands | nicht öffentlich | |
| crossbase, Lobster, 1WorldSync | – | DE/US | PIM / data integration / syndication | – | **nicht gefunden** (not checked in detail because of budget) | Listed only as "named in brief, not verified" |
| Harmonya | techcrunch.com | US/IL | AI product data enrichment | CPG retail | USD 20M Series A (Sep 2023), dunnhumby Ventures investment (Feb 2025) | Not industrial |
| Velou | velou.com | US | AI catalog copilot | E-commerce | USD 4M seed (Jan 2024) and USD 5M (Sep 2024) | Not industrial |
| Naratix | vestbee.com | RO | AI audit/classify/enrich product data | E-commerce | EUR 1M seed | |
| Resourcly | tech.eu | DE? (not verified) | AI standardisation of parts/inventory data | Manufacturers (inventory) | EUR 2.7M (Oct 2025) | Closest to industrial, but not ETIM |
| AI startup focused on ETIM for manufacturers/wholesalers | – | – | – | – | **nicht gefunden** | |

### 1.3 Do manufacturers pay for ETIM data creation, and at what price?

- **Yes, a paid service market exists.** ITEK and automa.net sell it as a service, and PIM vendors sell tooling for it.
- **Public per-article price list: nicht gefunden.** Every provider found quotes per project, based on article count, number of fields and output format.
- Implication: a newcomer cannot benchmark prices from public sources. Price discovery would need quotes or interviews, and customer contact is currently forbidden.

---

## 2. Candidate C – Maintenance Intelligence (CMMS / CAFM / statutory inspections CH)

### 2.1 Swiss regulatory findings (periodic obligations)

| Domain | Legal basis (SR / Richtlinie) | Finding | Who tracks it today | Source / Reliability |
|---|---|---|---|---|
| Electrical low-voltage installations | **NIV, SR 734.27**, Anhang (Kontrollperioden); partial revision in force 01.01.2018 | Periods of 1, 3 (one source), 5, 10 or 20 years depending on risk. **Residential (Häuser/Wohnungen): 20 years. Offices: 10 years.** Ziff. 2.3.11: Nullung Schema III every 5 years. Ziff. 3 Handänderung: installations with 10- or 20-year periods must be checked on change of ownership if the last check was more than 5 years ago. | **The grid operator (Netzbetreiberin) sends the owner a written request at least 6 months before the period ends**, then two reminders, then hands the case to ESTI. The owner commissions an independent Kontrollorgan, which issues the Sicherheitsnachweis (SiNa). | ESTI Infoblatt Periodische Kontrolle; BKW Infoblatt 2023; Beobachter; ESTI 2020-06 Mitteilung Kontrollperioden; E3 |
| Electrical – cost reference | – | ewl Luzern: single-family house, standard installation: **CHF 440 per unit, excl. VAT**. Larger objects charged by effort. | – | ewl_Strom_PB_Elektroinstallationskontrolle_2026.pdf; E3 |
| Sprinklers | **VKF-Brandschutzrichtlinie 19-15** (Sprinkleranlagen), Kap. "Periodische Kontrollen", "Betriebsbereitschaft und Wartung" | GVB Bern information sheet: periodic check **at least every 10 years**, and the building insurer checks whether owners do it. Maintenance needs a VKF-recognised specialist firm (Weisung Kanton SZ). | Cantonal building insurance (GVB etc.) and specialist firms | safetycenter.ch BSM Sprinkleranlagen 2022; sz.ch Weisung SPA 2018; E3 |
| Fire alarm systems (BMA) | **VKF-BSR 20-15** (Brandmeldeanlagen) | Operator runs routine checks (e.g. yearly function check of alarm transmission). A specialist firm does the maintenance. Detector "Werkrevision" every 6–8 years (Arbeitshilfe SZ). | Specialist firm via service contract | sz.ch Unterhalt-15.pdf; E3 |
| Lifts | **Aufzugsverordnung (AufzV)**: SECO cites **SR 930.112** (25.11.2015). One consultation document refers to SR 819.13, which conflicts, so this must be verified. | Suva: the operator is responsible for regular maintenance and should sign a maintenance contract with a specialist firm. A **legally required periodic third-party inspection for existing lifts in CH: nicht gefunden.** SIA 118/370 (2016) holds the general contract conditions. | Lift OEM service contracts (Schindler, KONE, TK Elevator …) | seco.admin.ch/aufzuege; suva.ch; irbnet SIA 118/370 TOC; E3 |
| Legionella (shower water) | **TBDV** (Trinkwasser-, Bade- und Duschwasserverordnung, SR 817.022.11; SR number not confirmed in snippets) + **LGV Art. 74 Selbstkontrolle** | Höchstwert Legionella spp. in shower water: **1,000 KBE/l** (whirlpools above 23 °C: 100 KBE/l). Recommended value for care homes: 100 KBE/l. **Operators of public showers** must run documented self-control (risk assessment, who, when). **No legal requirements for private installations.** | Operators (hotels, care homes, hospitals, sports facilities) and cantonal labs | BLV/BAG "Legionellen und Legionellose" Module 10, 11, 21; Kanton Bern KL-Merkblatt; E3 |
| Pressure equipment | **Druckgeräteverwendungsverordnung, SR 832.312.12** (Art. 11 ff. notification and inspection duty); manufacturing rules in SR 930.114 | Exact operator inspection intervals: **nicht gefunden**. SVTI is the specialist inspection body, Suva the enforcement authority. | SVTI, Suva | suva.ch DGVV page; juriup.ch 2016 version; E3 |

**Key insight for C:** the single biggest periodic obligation for property owners (NIV/SiNa) is **already reminded by the grid operator**, and the other big ones (lifts, BMA, sprinklers) are **bundled into OEM or specialist service contracts that do their own scheduling**. Real "deadline pain" sits with **multi-asset portfolios** (managers, FM firms, public bodies) and **operators of public showers** (legionella), not with private owners.

### 2.2 CMMS/CAFM competitors (C)

| Name | URL | Country | Offering | Target | Prices (sourced) or "nicht öffentlich" | Notes |
|---|---|---|---|---|---|---|
| MaintainX | getmaintainx.com/pricing (fetch blocked) | US | Mobile-first CMMS | SMB to enterprise, industrial | Basic free; Essential about USD 20 (annual) / 25 (monthly) per user per month; Premium about USD 65 / 75; Enterprise custom (Capterra, TrustRadius). Sources conflict (one vendor snippet: USD 49/59). | USD 150M Series D, USD 2.5B valuation (Jul 2025) |
| Limble | limble.com | US | CMMS | SMB/mid | Standard about USD 28, Premium+ about USD 55–69 per user per month (aggregators; Capterra says "custom quote") | USD 58M Series B at USD 450M valuation (Jun 2023, Goldman Sachs); about USD 20M Series B-II (Jun 2024, CB Insights) |
| UpKeep | upkeep.com | US | CMMS | SMB | Essential USD 20 → USD 24, Premium USD 55 per user per month (Capterra, Reliable 2026) | |
| Fiix | fiixsoftware.com | CA | Cloud CMMS (AI) | Industrial | nicht gefunden (not searched) | Acquired by Rockwell Automation: announced Nov 2020, closed Dec 2020, **terms not disclosed** |
| remberg | remberg.de | DE (Munich) | AI-based industrial maintenance / service platform | Machine builders, industrial | Free tier; Essential EUR 25 per user per month (comparison site, Oct 2026) | EUR 15M Series A+ (May 2025, Acton, Oxx) |
| WAKU Care | – | DE | CMMS | SMB | from EUR 170 per month + modules (OMR) | |
| Unnamed tool in hackceleration comparison | hackceleration.com | DE | Building maintenance | – | EUR 39.90 per month per employee licence (app), EUR 99.90 per manager, plus fee per asset | Vendor name not shown in snippet |
| Wartungsplaner | capterra.com/p/266365 | DE | Maintenance planner | SMB | nicht öffentlich in snippets; no API (GetApp) | |
| Smartenance, MaintMaster, QRmaint | capterra.ch | DE/SE/? | CMMS available in CH | SMB/industrial | nicht gefunden | |
| Balu Property (Balu Swiss GmbH) | apps.apple.com/ch/app/balu-property | CH | Property management app incl. maintenance | Small landlords | **CHF 75 per month** (1 property, 10 units); **CHF 350 per month** (40 units); larger on request (App Store listing) | Only CHF price found |
| CareOffice Facility | getapp.com | CH/DE? | FM software | – | from CHF 39 per user per month (GetApp, not vendor-verified) | |
| GARAIO REM | garaio-rem.ch (not fetched) | CH (Bern) | Real-estate ERP | Professional Swiss property managers | nicht öffentlich | more than 250 customers (drweb.de) |
| Abacus AbaImmo | abacus.ch | CH (Wittenbach SG) | ERP real-estate module | Property managers | nicht öffentlich | about 500 companies, about 1M objects (drweb.de) |
| Fairwalter | fairwalter.ch (not fetched) | CH (Zürich) | Cloud property management | Small/medium managers | nicht gefunden | more than 1,500 users (drweb.de) |
| Extenso / Hausdata R5 | – | CH (Glattbrugg) | Property management software | Managers, HEV | nicht gefunden | Rimo R5 attribution unclear |
| Planon, eFacility, facility(24), Axxerion, KeyLogic, Spacewell | capterra.ch / softguide.de | NL/DE/BE | CAFM/IWMS | Mid/enterprise FM | nicht gefunden | GEFMA 940 CAFM market overview 2026 exists (lists many vendors) |
| BetreiberCockpit | softguide.de | DE | Operator-obligation cockpit (assets, intervals) | Building operators | nicht gefunden | Direct conceptual match to "Betreiberpflichten" |
| Swiss software for SiNa / Kontrollperioden management (owners or Kontrollorgane) | – | CH | – | – | **nicht gefunden** | Found only DE tools (ELEKTROmanager/Mebedo, PrüfManagerPro EUR 29.95 per month) and GUSTAV (Prüfmittelverwaltung, from EUR 2,000, Swiss vendor). Electrician trade software (e.g. installers' ERP) probably covers SiNa forms but was not verified. |

### 2.3 Review themes CMMS (G2 / Capterra) – E3, directional only

1. **Price per seat rises fast.** Limble reviewers say pricing is high for SMB and grows quickly with licences. G2 summary calls MaintainX's per-user pricing expensive for smaller and growing teams. A MaintainX reviewer reduced users because of licence cost.
2. **Complexity / feature overload.** Some Limble users find navigation complicated and features overwhelming. eMaint is "too complicated to use every feature".
3. **Initial asset setup / data onboarding is hard.** Limble reviewer: initial asset setup was difficult, partly because of their own data. A minority of eWorkOrders reviewers call setup difficult.
4. **Missing reporting / KPI flexibility** (Limble).
5. Counter-signal: many reviewers praise guided onboarding (eWorkOrders, eMaint one-week kickstart). So onboarding is a solvable problem that incumbents already sell as a service.

Caveat: G2 category texts appear AI-summarised. Individual reviews are anecdotes, and no frequency counts were possible without fetching.

---

## 3. M&A / funding list (CMMS, PIM, product data)

| Date | Event | Value | Source | Reliability |
|---|---|---|---|---|
| Nov 2020 (announced) / Dec 2020 (closed) | Rockwell Automation acquires **Fiix Inc.** (Toronto, founded 2008, CMMS) | Not disclosed | rockwellautomation.com press releases | E3 (primary source, snippet only) |
| 12.09.2019 | **Akeneo** Series C, led by Summit Partners | USD 46M | akeneo.com PR, VentureBeat | E3 |
| Mar 2022 | **Akeneo** Series D, led by Summit Partners (total raised USD 196M) | USD 135M | summitpartners.com, akeneo.com | E3 |
| Sep 2023 | Akeneo acquires **Unifai** (AI data enrichment, Paris) | Not disclosed | Wikipedia snippet | E3 |
| 25.02.2025 (announced), closed approx. 28.03.2025 (PitchBook) | **Centric Software (Dassault Systèmes)** acquires **Contentserv** from Investcorp | EUR 220M enterprise value (CB Insights: USD 230.9M) | 3ds.com, centricsoftware.com, engineering.com | E3 |
| Jun 2023 | **Limble** Series B, led by Goldman Sachs | USD 58M at USD 450M valuation | TechCrunch, facilitiesdive | E3 |
| Jun 2024 | Limble Series B-II | about USD 20.35M | CB Insights | E3 |
| Dec 2023 | **MaintainX** Series C | USD 50M at USD 1B | facilitiesdive / Crunchbase | E3 |
| Jul 2025 | **MaintainX** Series D | USD 150M at USD 2.5B (total USD 254M) | businesswire, nasdaq | E3 |
| May 2025 | **remberg** Series A+ | EUR 15M | munich-startup.de | E3 |
| Sep 2023 / Feb 2025 | Harmonya Series A / dunnhumby Ventures | USD 20M / undisclosed | TechCrunch | E3 |
| – | Spacewell/Nemetschek, Fracttal, Pimcore, Salsify, 1WorldSync deals | **nicht gefunden** in this run | – | – |

Read-across: the exits and valuations are real, but they go to **VC-funded companies with USD 50–250M raised** (MaintainX, Limble) or to **established mid-size vendors bought by strategics** (Fiix, Contentserv). None of this is evidence that a two-person side business can reach a sellable size.

---

## 4. SOURCES

| # | Title | URL | Pub date | Retrieved | Finding | Reliability | Limitations |
|---|---|---|---|---|---|---|---|
| 1 | ITEK AI-based ETIM services | https://www.itek.de/en/services/ai-based-etim-services | n/a | 2026-12-17 | AI ETIM classification sold as a service; quote-based | E3 | Snippet only |
| 2 | ITEK data services | https://www.itek.de/en/consulting-and-services/data-services | n/a | 2026-12-17 | "customised quote"; about 95% class assignment | E3 | Vendor claim |
| 3 | automa.net Data enrichment service | https://automa.net/de/data-enrichment-service | n/a | 2026-12-17 | Per-project pricing by article count, fields, format | E3 | Snippet only |
| 4 | Produktdaten strukturiert zur Verfügung stellen | https://technik-und-wissen.ch/produktdaten-strukturiert-zur-verfuegung-stellen.html | n/a | 2026-12-17 | ETIM Schweiz 2020 (ELDAS+IGH); ETIM = BMEcat importance | E3 | Trade article |
| 5 | Siemens SPIM distributors | https://new.siemens.com/global/en/markets/distributors/spim.html | n/a | 2026-12-17 | OEM self-provides ETIM/eCl@ss data | E3 | |
| 6 | digitalSTROM Preisliste CH 2022 | https://www.digitalstrom.com/wp-content/uploads/2022/05/20220601_Preisliste_ch_DE_digital_netto.pdf | 2022-06 | 2026-12-17 | ELDAS numbers in CH price lists | E3 | |
| 7 | Akeneo Series D (Summit Partners) | https://summitpartners.com/news/akeneo-announces-135-million-series-d-to-redefine-product-information-management-category | 2022-03 | 2026-12-17 | USD 135M | E3 | |
| 8 | Akeneo Series C PR | https://www.akeneo.com/press-release/press-release-akeneo-raises-46-million-to-expand-its-leadership-in-product-experience-management | 2019-09-12 | 2026-12-17 | USD 46M | E3 | |
| 9 | G2 Akeneo pricing | https://www.g2.com/products/akeneo-pim/pricing | n/a | 2026-12-17 | Growth from USD 45k/yr | E3 | Conflicts with USD 25k figure |
| 10 | Dassault/Centric acquires Contentserv | https://www.3ds.com/newsroom/press-releases/dassault-systemes-announces-centric-softwares-acquisition-ai-powered-pxm-solution-contentserv | 2025-02-25 | 2026-12-17 | EUR 220M EV | E3 | |
| 11 | engineering.com Contentserv | https://www.engineering.com/?p=137049 | 2025-02 | 2026-12-17 | EUR 220M | E3 | |
| 12 | Rockwell acquires Fiix | https://www.rockwellautomation.com/en-gb/company/news/press-releases/Rockwell-Automation-Completes-the-Acquisition-of-Fiix-Inc--Cloud-Software-Company-for-Leading-Edge-Maintenance-Solutions.html | 2020-12 | 2026-12-17 | Closed Dec 2020, undisclosed | E3 | |
| 13 | TechCrunch Limble Series B | https://techcrunch.com/2023/06/22/limble-raises-58m-at-a-450m-valuation-to-help-orgs-track-and-maintain-dumb-physical-assets | 2023-06-22 | 2026-12-17 | USD 58M at USD 450M | E3 | |
| 14 | CB Insights Limble | https://www.cbinsights.com/company/limble-cmms/financials | n/a | 2026-12-17 | Series B-II USD 20.35M (Jun 2024) | E3 | Aggregator |
| 15 | BusinessWire MaintainX Series D | https://www.businesswire.com/news/home/20250708719337/en/MaintainX-Raises-%24150M-to-Transform-Asset-Management--- | 2025-07-08 | 2026-12-17 | USD 150M, USD 2.5B | E3 | |
| 16 | Capterra MaintainX pricing | https://www.capterra.com/p/179296/GetMaintainx/pricing | 2026 | 2026-12-17 | Essential USD 25 (monthly), Premium USD 75 | E3 | Conflicts with vendor snippet |
| 17 | Capterra UpKeep pricing | https://capterra.com/p/145635/UpKeep/pricing/ | 2026 | 2026-12-17 | Premium USD 55 | E3 | |
| 18 | Facilio Limble pricing | https://facilio.com/blog/limble-cmms-pricing/ | 2026 | 2026-12-17 | USD 28–35 / 55–69 | E3 | Competitor blog |
| 19 | munich-startup remberg | https://www.munich-startup.de/en/131671/remberg-raises-15-million-euros/ | 2025-05 | 2026-12-17 | EUR 15M | E3 | |
| 20 | ESTI Infoblatt Periodische Kontrolle | https://www.esti.admin.ch/inhalte/pdf/NIV_I/Deutsch/Publikationen/2017_2018/Infoblatt_Periodische_Kontrolle_de.pdf | 2017/18 | 2026-12-17 | Periods 1/5/10/20 y; DSO request 6 months before; 2 reminders then ESTI | E3 (primary doc) | Not read in full; may be outdated |
| 21 | ESTI Teilrevision NIV Kontrollperioden | https://www.esti.admin.ch/inhalte/pdf/NIV_I/Deutsch/Publikationen/2017_2018/2018-06_teilrevision-niv_kontrollperioden_d.pdf | 2018-06 | 2026-12-17 | Revision in force 01.01.2018 | E3 | |
| 22 | ESTI Mitteilung Kontrollperioden 2.3.8/2.3.9/2.4.4 | https://www.esti.admin.ch/inhalte/2020-0601_Mitteilung_Kontrollperioden_2.3.8_2.3.9_2.4.4_d.pdf | 2020-06 | 2026-12-17 | Public spaces, mixed use | E3 | |
| 23 | NIV SR 734.27 (Bundespublikation PDF) | https://res.cloudinary.com/adminch/image/private/s--MHrTcpUf--/v1720697880/Bundespublikationen/734-27d.pdf | 2024 (upload) | 2026-12-17 | Legal text | E3 | Not opened; fedlex not reachable |
| 24 | BKW Infoblatt Hausinstallationskontrolle | https://www.bkw.ch/fileadmin/user_upload/03_Energie/03_04_Stromnetz/Netzanschluss/BKW_Infoblatt_Hausinstallationskontrolle_DE_def_2023.pdf | 2023 | 2026-12-17 | DSO process | E3 | |
| 25 | Beobachter "Elektrokontrolle – muss das sein?" | https://www.beobachter.ch/wohnen/eigentum/elektrokontrolle-muss-das-sein | n/a | 2026-12-17 | Residential 20 y, offices 10 y | E2/E3 | Secondary media |
| 26 | ewl Luzern Elektroinstallationskontrolle 2026 | https://www.ewl-luzern.ch/content-media/documents/ewl/05-Hausanschluss/ewl_Strom_PB_Elektroinstallationskontrolle_2026.pdf | 2026 | 2026-12-17 | CHF 440 per single-family house excl. VAT | E3 | One DSO only |
| 27 | GVB/Safetycenter BSM Sprinkleranlagen | https://www.safetycenter.ch/sites/default/files/2024-04/BSM_Sprinkleranlagen_DE-2022.pdf | 2022 | 2026-12-17 | Periodic check at least every 10 y | E3 | Canton BE |
| 28 | Kanton SZ Weisung SPA / Unterhalt-15 | https://sz.ch/public/upload/assets/15605/Unterhalt-15.pdf?fp=1 | n/a | 2026-12-17 | BMA operator checks; specialist firm maintenance; detector revision 6–8 y | E3 | Cantonal |
| 29 | SECO Aufzüge | https://www.seco.admin.ch/de/aufzuege | n/a | 2026-12-17 | AufzV SR 930.112 | E3 | SR number conflicting |
| 30 | Suva sicher arbeiten mit Aufzügen | https://www.suva.ch/de-ch/praevention/nach-gefahren/gefaehrliche-materialien-strahlungen-und-situationen/sichere-lagerung-und-innerbetrieblicher-verkehr/sicher-arbeiten-mit-aufzuegen | n/a | 2026-12-17 | Operator must ensure maintenance; contract recommended | E3 | |
| 31 | BLV Legionellen Modul 11 / 21 / 10 | https://www.blv.admin.ch/dam/de/sd-web/C3T7bsOJlNIL/Modul%2011%20Hausinstallationen.pdf | n/a | 2026-12-17 | 1,000 KBE/l; self-control for public showers | E3 | |
| 32 | Kanton BE Merkblatt Selbstkontrolle Legionellen | https://www.weu.be.ch/content/dam/weu/dokumente/klab/de/dusch-badewasser/KL-dusch-badewasser-selbstkontrolle-legionellen-de.pdf | n/a | 2026-12-17 | LGV Art. 74; private: no legal requirements | E3 | |
| 33 | Suva DGVV | https://www.suva.ch/de-ch/praevention/nach-gefahren/gefaehrliche-materialien-strahlungen-und-situationen/explosionen-durch-brennbare-und-leichtentzuendliche-stoffe/druckgeraeteverwendungs-verordnung-dgvv | n/a | 2026-12-17 | SR 832.312.12 scope | E3 | Intervals not found |
| 34 | drweb CAFM / Hausverwaltungssoftware Vergleich 2026 | https://www.drweb.de/hausverwaltungssoftware-vergleich/ | 2026 | 2026-12-17 | GARAIO REM >250 customers; Abacus ~500 / 1M objects; Fairwalter >1,500 users | E3 | Aggregator |
| 35 | Balu Property App Store | https://apps.apple.com/ch/app/balu-property/id1456357457?l=en | n/a | 2026-12-17 | CHF 75 / 350 per month | E3 | Store text |
| 36 | GetApp CareOffice Facility | https://www.getapp.com/operations-management-software/a/careoffice-facility | n/a | 2026-12-17 | from CHF 39 per user per month | E3 | Not vendor-verified |
| 37 | hackceleration Gebäudeinstandhaltung | https://hackceleration.com/de/labs/vergleich/gebaeudeinstandhaltung-software | 2026 | 2026-12-17 | EUR 39.90 / 99.90 + per asset | E3 | Vendor unnamed in snippet |
| 38 | G2 CMMS category | https://www.g2.com/categories/cmms | 2026 | 2026-12-17 | Price/complexity themes | E3 | AI summary |
| 39 | Capterra Limble reviews p.3 / p.22 | https://www.capterra.com/p/162600/Limble-CMMS/reviews/?page=3 | 2026 | 2026-12-17 | Cost, KPI, setup | E3 | Anecdotal |
| 40 | Capterra MaintainX reviews p.8 | https://capterra.com/p/179296/GetMaintainx/reviews/?page=8 | 2026 | 2026-12-17 | Licence cost | E3 | Anecdotal |
| 41 | Capterra eMaint reviews p.12/14 | https://www.capterra.com/p/100468/eMaint-CMMS/reviews/?page=14 | 2026 | 2026-12-17 | Complexity; on-site kickstart | E3 | Anecdotal |
| 42 | softguide GUSTAV | https://www.softguide.de/programm/gustav-pmue-software | n/a | 2026-12-17 | from EUR 2,000 + 8.1% VAT | E3 | |
| 43 | Harmonya TechCrunch | https://techcrunch.com/2023/09/05/harmonya-20m-product-data-cpg | 2023-09-05 | 2026-12-17 | USD 20M | E3 | |
| 44 | Velou funding | https://www.velou.com/post/velou-which-sells-ai-powered-self-optimizing-product-catalogs-raises-5m-and-adds-gavin-hewitt-as-coo | 2024-09 | 2026-12-17 | USD 5M | E3 | |
| 45 | Resourcly tech.eu | https://tech.eu/2025/10/07/resourcly-raises-eur27m-to-turn-hidden-inventory-into-profit/ | 2025-10-07 | 2026-12-17 | EUR 2.7M | E3 | |
| 46 | GEFMA 940 CAFM Marktübersicht 2026 | (tokenised gefma.de link, expires) | 2026 | 2026-12-17 | Market overview exists | E3 | Link not stable |

---

## 5. Skeptical verdict per candidate

### B – Industrial Data Systems: opening for a tiny side-job entrant? **Narrow, service-only, unproven.**
- **For it:** real, recurring, standards-driven pain (ETIM + BMEcat both required in CH electrical wholesale). The standards are free. Pricing is opaque and per project, so there is no public price war. The labour-heavy work (reading datasheets, mapping features) is exactly what LLMs speed up. An Automatiker knows the product domain (components, terminals, sensors). Small and medium Swiss manufacturers and importers without a PIM are a plausible niche.
- **Against it:** (1) An incumbent (ITEK) already sells **AI-based ETIM classification**, so "AI" is not a differentiator. (2) Large OEMs do this in-house (Siemens, ABB, Phoenix). (3) ELDAS/IGH (ETIM Schweiz) sit at the Swiss data hub, and their fees and services are unknown (nicht gefunden). (4) It is project work with a quality liability: wrong technical attributes flow into wholesaler shops. (5) Software-only (PIM) is dominated by VC-funded and strategic players (Akeneo USD 196M raised; Contentserv EUR 220M exit), so it is not entry-level. (6) A side-job entrant cannot deliver SLAs to B2B manufacturers during office hours.
- **Realistic opening:** a quality-controlled, AI-assisted **"ETIM/BMEcat Datenaufbereitung" service for small Swiss manufacturers or importers in one product family**, priced per project. It is a service business first, and exit value is low unless it turns into a tooling or data asset. **Rating: CONDITIONAL / FURTHER RESEARCH REQUIRED.** Key unknowns are what small Swiss suppliers pay today, whether wholesalers enforce data quality, and the ELDAS service scope.

### C – Maintenance Intelligence: opening for a tiny side-job entrant? **Weak in generic form. Possible only as a narrow compliance layer.**
- **For it:** reviews consistently complain about per-seat pricing, complexity and painful asset onboarding. Swiss obligations are fragmented (NIV, VKF 19-15/20-15, LGV/TBDV, DGVV, AufzV) and spread across cantons. No Swiss-specific "Betreiberpflichten/Kontrollfristen" tool was found (nicht gefunden, which does not prove absence; BetreiberCockpit in DE is a conceptual match).
- **Against it:** (1) The generic CMMS market is crowded and well capitalised: MaintainX (USD 2.5B), Limble, UpKeep and remberg at USD 20–75 per user per month, including free tiers. (2) Swiss property managers live in their ERP (GARAIO REM, Abacus, Fairwalter, Extenso), and a standalone tool fights integration and switching costs. (3) **The core pain is partly solved already**: grid operators send the NIV reminders, and lift, BMA and sprinkler firms schedule their own service under contract. Legionella self-control is mandatory only for public shower operators. (4) A compliance tool carries liability if a deadline is missed. (5) Swiss CHF price points found are small (Balu CHF 75–350 per month; CareOffice CHF 39 per user), so a lot of customers would be needed.
- **Realistic opening:** a **"Betreiberpflichten-Register" for small and medium Swiss portfolios** (small property managers, Stockwerkeigentümer administrations, municipalities, hotels and care homes for legionella) that sits next to the ERP and is filled by AI from existing contracts and reports. Asset onboarding is the review-confirmed pain. It would also need an exit path to an ERP vendor, which is speculative. **Rating: FURTHER RESEARCH REQUIRED / leaning PIVOT.** Without proof that customers will pay CHF 50–300 per month for a deadline register on top of their ERP, it is a feature, not a company.

### Relative view
B has the clearer "who pays for what" (manufacturers pay for data projects) and fits the Automatiker background better. C has more recurring-revenue upside but faces stronger incumbents and only partial pain. Neither is validated, and both need primary interviews, which are currently forbidden.

### Open verification list (needs fetch access or later work)
1. NIV Anhang full table (fedlex SR 734.27). The "3-year" period mentioned by one source is unverified.
2. AufzV SR number (930.112 vs 819.13) and whether existing lifts in CH need periodic inspection.
3. DGVV inspection intervals.
4. ELDAS / ETIM Schweiz member fees and services. Do EM, Otto Fischer, W+F require ETIM class/version and minimum fill rates?
5. Any public price of ETIM data work (per article).
6. Swiss SiNa-management software (electrician ERPs, Kontrollorgan tools).
