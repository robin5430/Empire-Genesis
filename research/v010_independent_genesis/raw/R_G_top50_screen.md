# R_G – Quick Competitive Screen: 8 Nischen (Top-50-Screen)

Projekt: EMPIRE GENESIS V010 – Independent Genesis XXL
Abgerufen: 2026-12-17
Methode: ~28 WebSearch-Abfragen (mode "standard"). **WebFetch war in dieser Session für Nicht-Allowlist-Hosts blockiert** (solarmanager.ch und bkw.ch lieferten ENOTFOUND → gemäss Session-Regel keine weiteren Fetch-Versuche). Deshalb stützen sich **alle Befunde auf Suchmaschinen-Snippets (Evidenzstufe E3)**. Kein Kundenkontakt, keine Anmeldungen, keine Formulare.
Regel: Was nicht gefunden wurde, steht als "nicht gefunden". Keine Zahlen erfunden.

Legende Zuverlässigkeit: E1 = Primärquelle abgerufen · E2 = Sekundärquelle abgerufen · E3 = nur Such-Snippet

---

## 1. Versionskontrolle / Backup / Change-Management für SPS-Projekte (TIA Portal, IEC 61131)

| Name | URL | Land | Angebot | Preise | Notizen |
|---|---|---|---|---|---|
| AUVESY-MDT (AMDT) – octoplant (vereint versiondog + MDT AutoSave) | https://hgcapital.com/portfolio/amdt | DE / US | Versionierung, Backup, Change-Mgmt für Industrieautomation, herstellerübergreifend | nicht öffentlich (nicht gefunden) | Eigentümer: Hg (Private Equity), Investition Anfang 2021, danach Merger AUVESY + MDT Software (US). Mergr nennt Übernahmedatum 16.04.2021 bzw. Merger 11.01.2022 (Quellen widersprüchlich). Siemens listet "auvesy mdt octoplant" als Ökosystem-/Partnerprodukt auf siemens.com (inkl. de-ch). |
| Copia Automation – Copia Source Control / DeviceLink | https://copia.io/pricing | US | Git-basierte Source Control für SPS (Siemens TIA v15.1–v17 Merge-Tool, Step 7 5.x, Rockwell u.a.), Auto-Archive/Backup | "Contact us for pricing"; Self-hosted auf Anfrage; AWS-Marketplace-Vertragsmodell mit Overage | 2021: 16.4 Mio USD Funding; damals Team/Enterprise-Pläne mit 14-Tage-Trial (evtl. veraltet). Frost & Sullivan Award 2023. |
| Siemens TIA Portal Version Control Interface (VCI) | https://docs.tia.siemens.cloud/r/en-us/v21/readme-tia-portal-version-control-interface | DE | In TIA Portal integrierte Schnittstelle zu externen VCS (z.B. Git) | Bestandteil TIA Portal (separater Preis nicht gefunden) | Laut Snippet nur Bausteine (FC, FB, DB, PLC-Tags) versionierbar, nicht Hardwarekonfiguration/ganzes Projekt. |
| Software Defined Automation (SDA) | https://docs.softwaredefinedautomation.io/devops/siemens-specific-features/use-vci-to-sync-changes-from-tia-portal | DE (Land nicht verifiziert) | DevOps-Plattform, nutzt VCI zur Synchronisation | nicht gefunden | Weiterer Wettbewerber im selben Segment. |
| Open-Source: TIA_Add-In_VCI_Git_Connector | https://www.github.com/IgorCoraine/TIA_Add-In_VCI_Git_Connector | – | Community-Add-In VCI ↔ Git | kostenlos (Open Source) | Inoffiziell, TIA V16–V18. Zeigt: Basis-Funktionalität wird commoditisiert. |
| CODESYS / Beckhoff TwinCAT 3 Git-Integration | (nicht separat abgerufen) | DE | First-party Git-Integration laut Copia-Blog | nicht gefunden | Hersteller integrieren Git selbst. |

**Sättigung: umkämpft (Richtung gesättigt im Kern).**
Begründung: Ein PE-finanzierter Marktführer (AMDT/octoplant, Siemens-Partner) plus ein VC-finanzierter Git-Challenger (Copia, 16.4 Mio USD) plus Siemens' eigene VCI plus Open-Source-Add-ins plus First-Party-Git bei CODESYS/Beckhoff. Für zwei nebenberufliche Gründer mit <5k CHF ist ein Produktangriff unrealistisch; allenfalls Dienstleistung (Einrichtung/Schulung als Integrator/Reseller) oder eine sehr schmale Nische (z.B. KMU-Maschinenbauer CH, die kein octoplant-Budget haben). Preisniveau der Platzhirsche ist nicht öffentlich → Enterprise-Vertrieb.
Marktgrösse: nicht gefunden.

---

## 2. PV-Ertragsmonitoring / Störungsalarm für kleine PV-Anlagen (EFH, MFH) in CH

| Name | URL | Land | Angebot | Preise | Notizen |
|---|---|---|---|---|---|
| Wechselrichter-Portale (Fronius Solar.web, SMA Sunny Portal, Kostal Solar Portal) | https://www.fronius.com/de-ch/switzerland/solarenergie/eigenheim/produkte-und-loesungen/anlagen-ueberwachung | AT / DE | Herstellerportal inkl. App | Basis kostenlos; Fronius Solar.web Premium existiert (Preis nicht gefunden) | Freemium; Lock-in an Wechselrichter. SMA bot schon 2014 kostenloses Online-Monitoring (Sunny Boy bis 6 kW). |
| Solar Manager AG (Solarmanager.ch) | https://www.solarmanager.ch/preise-und-abo-funktionen/ (Fetch blockiert) | CH | Energiemanagement + Monitoring, Basic/Premium-Abo | 2019 Händlerlisting: Basic CHF 44/Jahr; 2024-Präsentation: 48 bzw. 72 EUR/Jahr; Gerät Aktion 450 EUR/CHF netto (bis 30.01.2026, abgelaufen); "Ohne Abo kann der Solar Manager nicht genutzt werden" | Eigenangabe 2024: "Marktführer Schweiz mit 15% Marktanteil auf Neuanlagen". Bei Digitec/Galaxus erhältlich. |
| Solar-Log (Solare Datensysteme GmbH) – Solar-Log WEB Enerest | https://solar-log.com/en/products-solutions/monitoring-solar-log-web-eneresttm | DE | Datenlogger + Portal | Basis-Monitoring kostenlos bis 30 kWp (Snippet DirectIndustry); höhere Tiers-Preise nur aus veralteter Konkurrenzseite (2018) – nicht verwertbar | Paket "M" für private Betreiber. |
| meteocontrol (blue'Log) | nicht abgerufen | DE | Datenlogger/Monitoring, eher Gewerbe/Utility | nicht gefunden | – |
| BKW – Monitoring-/ZEV-Abos | https://www.bkw.ch/fileadmin/user_upload/02_Gebaeude/02_01_Smart_Energy/016.0124010_CE_Monitoring_A4_DE_Web.pdf (Fetch blockiert) | CH | Monitoring-Abo / ZEV-Abo eines Energieversorgers/Installateurs | nicht gefunden (PDF nicht abrufbar) | Belegt: grosse CH-Installateure verkaufen Monitoring als Abo. |
| smart-me | nicht abgerufen | CH | Zähler/Monitoring/Billing | nicht gefunden | – |
| Solarfox | – | – | – | nicht gefunden | In Suchergebnissen nicht aufgetaucht. |

Zusatz (Preisindikatoren Service): BFE-Fallstudie EFH 10.2 kWp: "Ertragskontrolle CHF 50.– pro Jahr" (Eigenleistungsrechnung 2008–2016, kein Abo-Preis). Deutsche Ratgeber: Service-/Wartungsvertrag EFH bis 10 kWp ca. 150–300 EUR/Jahr (nicht auf CH übertragbar).

**Sättigung: gesättigt (Basis-Monitoring) / umkämpft (Mehrwertdienste).**
Begründung: Basis-Monitoring ist kostenlos über jeden Wechselrichter; ein Schweizer Player (Solar Manager) hat nach eigener Aussage 15% der Neuanlagen. Zahlungsbereitschaft für Endkunden ist niedrig (Grössenordnung CHF 44–72/Jahr). Eine Lücke könnte höchstens bei **herstellerübergreifendem Flotten-Monitoring für Installateure/Verwaltungen mit gemischten Wechselrichtern** liegen – dafür wurde in diesem Screen keine Evidenz gefunden (weder pro noch contra).
Marktgrösse: nicht gefunden (Anzahl PV-Anlagen CH nicht in diesem Screen erhoben).

---

## 3. E-Ladeabrechnung in Mehrfamilienhäusern CH (Mieterladen)

| Name | URL | Land | Angebot | Preise | Notizen |
|---|---|---|---|---|---|
| ewz – ladelösung Mietmodell | https://ewz.ch/de/geschaeftskunden/e-mobilitaet-ladeloesungen/ladeloesungen/mietloesung.html | CH (Zürich) | Station gemietet inkl. Betrieb | CHF 35.90/Monat inkl. Betrieb + CHF 95 Aktivierung (inkl. MWST) | Quelle: ewz-Factsheet (Snippet). |
| ewz – ladelösung Faktura / Abrechnungsmodell | https://www.ewz.ch/dam/ewz/Geschaeftskunden/Elektromobilitaet/dokumente/factsheet-ladeloesung-abrechnungsmodell.pdf | CH | Reine Abrechnung für Easee- und Zaptec-Stationen | CHF 9.90/Monat/Station (Nutzer zahlt), CHF 250 Standorterfassung, CHF 100 Inbetriebnahme/Station | Factsheet evtl. älter. |
| Swisscharge – Properties | https://swisscharge.ch/en/solutions/properties/ | CH | Abrechnung MFH, Mieter registrieren sich, Verwaltung erhält Gutschrift | Starter CHF 5/Monat (exkl. MWST); CHF 99 Konfiguration/Station; CHF 99 Aktivierung/Ladepunkt | Eigentümer setzt eigene kWh-Preise. |
| EKZ | (via Blick-Ratgeber) https://www.blick.ch/auto/service/ratgeber-e-mobilitaet-kosten-herausforderungen-angebote-so-klappts-mit-der-ladestation-zu-hause-id16395959.html | CH | Ladelösung MFH | Nutzer: CHF 50/Monat + Strom + 5 Rp./kWh Abrechnung | Sekundärquelle, Datum nicht geprüft. |
| Stadtwerke Wetzikon | https://www.wetzikon.ch/stadtwerke/dienstleistungen-projekte/e-mobilitaet/Dokumente/Preisblatt-E-Mobilitaet_ab-2026_VSEP25.pdf | CH | Abrechnungsdienstleistung | CHF 380 Einrichtung/Station; CHF 9.60/Monat (ab 2026, inkl. MWST) | Zeigt: auch kleine Stadtwerke bieten das an. |
| eCarUp / smart-me Billing | https://web.ecarup.com/wp-content/uploads/2025/10/Webinar_ecu_STWEG_MEG-2025.pdf | CH | Abrechnung MFH/STWEG/MEG, QR-Rechnung, Export in Immobiliensoftware | nicht gefunden | – |
| ABB, go-e, ChargeGuru, Zaptec, Easee | div. | CH/AT/FR/NO | Hardware + Lastmanagement + Apps | nicht gefunden | – |
| easy4you, Move, Juice, Ecocharge | – | – | – | nicht gefunden (in Ergebnissen nicht aufgetaucht) | – |

Regulatorisch: SVIT-Branchenempfehlung Abrechnung Ladeinfrastruktur (05/2024) – Grundinstallation nicht nebenkostenfähig; verbrauchsabhängige Verrechnung als Modell.

**Sättigung: gesättigt.**
Begründung: Energieversorger (ewz, EKZ, Stadtwerke) und spezialisierte CH-Anbieter (Swisscharge, eCarUp/smart-me) bieten die Abrechnung bereits für CHF 5–10/Monat/Ladepunkt an, teils mit Hersteller-Integration (Easee/Zaptec). Preise sind am Boden; Differenzierung für Neueinsteiger kaum sichtbar.
Marktgrösse: nicht gefunden.

---

## 4. Field-Service- / Wartungsvertragssoftware für kleine CH-Installateure (HLKSE, Wärmepumpen)

| Name | URL | Land | Angebot | Preise | Notizen |
|---|---|---|---|---|---|
| HERO Software | https://trusted.de/hero-kosten | DE | Handwerkersoftware (Generalist) | ab ca. 135 EUR/Monat für 1 Nutzer (Vergleichsportal) | Affiliate-Quelle. |
| plancraft | (via drweb.de Vergleich) | DE | Handwerkersoftware | nicht gefunden | Testnote 1,4, Platz 2 (DE-Test). |
| Sage (Handwerk SHK) | https://www.sage.com/de-de/branchen/handwerk/sanitaer-heizung-und-klima/ | DE/UK | Handwerk/SHK | Essential 1 Nutzer 19.90 EUR/Monat | – |
| STREIT Software (Wärmepumpen / Wartung & Service) | https://www.streit-software.de/branchen/waermepumpen | DE | Wartungsverträge, Serviceaufträge, WP-Betriebe | nicht gefunden | Spezifisch auf WP-Betriebe vermarktet. |
| KlimaCraft | https://www.capterra.co.uk/software/1107953/KlimaCraft | DE (vermutet) | Kälte/Klima: Wartung, Kältemittelverfolgung | 60 EUR/Lizenz/Monat (Capterra) | Wartungsverträge im kleinsten Paket. |
| magicheidi | https://magicheidi.ch/sanitaer-heizung | CH | Rechnungssoftware Sanitär/Heizung, automatische Fakturierung Wartungsverträge | nicht gefunden | Swiss-made. |
| bexio | https://www.bexio.com/de-CH/buchhaltungssoftware-schweiz-vergleich | CH | KMU-Cloud-ERP | nicht in diesem Screen erhoben | Laut Vergleich fehlen Handwerk-Fachmodule (z.B. Aufmass). |
| Abacus | – | CH | ERP, modular, eher grössere Firmen | nicht gefunden | – |
| Sorba, BauBit, ServiceM8, Simplex, Craftnote, Fieldcode, ofri, mobile-rapport, "Wartungsmanager" | – | – | – | nicht gefunden (nicht in Ergebnissen) | Nicht verifiziert. |

Nachfrage-Treiber Wärmepumpe: FWS-Positionspapier (10/2024): nach ChemRRV gilt für Wärmepumpen **nur Dichtigkeitskontrollpflicht, keine Wartungspflicht**; keine Betriebsoptimierungspflicht in CH. → Kein regulatorischer Zwang zu Serviceverträgen. CH-Absatzzahlen WP 2025: nicht gefunden (DE: ~299'000 wassergeführte Heizungs-WP 2025, laut Snippet).

**Sättigung: gesättigt (horizontal) / umkämpft (WP-Service-Vertikale).**
Begründung: Dutzende DACH-Handwerkersoftwares (OMR listet >10 Seiten), Preise 20–135 EUR/Nutzer/Monat, Wartungsverträge sind Standardfeature. CH-spezifische Nischen (QR-Rechnung, CH-Normen, Swiss-made) sind bereits durch bexio/Abacus/magicheidi u.a. besetzt. Ein WP-Service-Boom als regulatorischer Treiber ist durch die fehlende Wartungspflicht nicht belegt.
Marktgrösse: nicht gefunden.

---

## 5. Recruiting / Jobbörsen für Gebäudetechnik- & Elektrofachkräfte CH

| Name | URL | Land | Angebot | Preise | Notizen |
|---|---|---|---|---|---|
| jobs.ch / jobup.ch (JobCloud) | https://www.jobs.ch | CH | Generalist, viele HLKSE/Elektro-Inserate | nicht gefunden (Tiers "Basic"/"Advanced" laut Swibeco-Rabattseite) | Marktführer CH. |
| jobscout24.ch | https://jobscout24.ch | CH | Generalist | nicht gefunden | Gebäudetechnik-Inserate vorhanden. |
| lohncheck.ch | https://lohncheck.ch | CH | Jobs nach Funktion inkl. Elektro/Sanitär/Heizung, Lehrstellen | nicht gefunden | – |
| Indeed Schweiz | https://ch.indeed.com/recruiting/preise | US | Sponsored Jobs | Pay-per-Click (konkrete Werte nicht gefunden) | – |
| Regionale Boards (jobmittelland.ch, jobbern.ch, Basel) | https://Jobmittelland.ch/static/preisliste.pdf | CH | Regionale Jobbörsen | jobmittelland: CHF 420/30 Tage; Basel/Bern-Boards: CHF 250/30 Tage | Preisanker für kleine Boards. |
| Verbände suissetec / EIT.swiss | https://suissetec.ch ; https://eit.swiss | CH | Publizieren eigene Stellen als PDF | nicht gefunden | Kein offenes Verbands-Jobportal mit Preisliste gefunden. |
| Personalberater (z.B. Roger Germ AG, Rocken, Hays) | div. | CH | Headhunting Energie/Elektro/HLKS | nicht gefunden | Zeigt hohe Vermittler-Aktivität. |
| "gebaeudetechnik.jobs", "elektrojobs.ch", "Haustech-Jobs" | – | – | – | nicht gefunden | Existenz nicht bestätigt. |

Fachkräftemangel-Indikator: Adecco/UZH Fachkräftemangel-Index 2025 (27.11.2025): Index −22% ggü. Vorjahr, zweiter Rückgang in Folge, nahe Vor-Corona-Niveau; nur 4 von 32 Berufsgruppen mit Mangel; Spitze Gesundheitsberufe. Rang von Elektriker/Gebäudetechnik national: nicht gefunden (Snippets nennen Elektriker:innen nur regional, Bau als Ausnahme von der Entspannung).

**Sättigung: umkämpft.**
Begründung: Generalisten (JobCloud, Indeed) dominieren; Regionalboards existieren zu CHF 250–420/Inserat; Headhunter sind sehr aktiv. Eine spezialisierte Gebäudetechnik-Jobbörse wurde nicht gefunden (potentiell offen), aber Zweiseiten-Marktplatz-Henne-Ei-Problem und **nachlassender Fachkräftemangel 2025** schwächen den Case.
Marktgrösse: nicht gefunden.

---

## 6. Kältemittel-Logbuch / Dichtigkeitskontroll-Fristen (ChemRRV Anhang 2.10)

| Name | URL | Land | Angebot | Preise | Notizen |
|---|---|---|---|---|---|
| BAFU-Meldestelle cooling-reg.ch (betrieben von Lombardi SA im Auftrag BAFU) | https://www.bafu.admin.ch/de/meldung-kw | CH | Offizielle Meldeplattform: Registrierung, Identifikationsnummern (Kleber), Ansicht eigener Anlagen und Änderungshistorie | kostenlos? – nicht gefunden | Ob ein elektronisches Wartungsheft angeboten wird: nicht gefunden. |
| BAFU Vollzugshilfe UV-0615-D (2025) | https://www.bafu.admin.ch/dam/bafu/de/dokumente/chemikalien/uv-umwelt-vollzug/anlagen-und-geraete-mit-kaeltemitteln-betrieb-und-wartung.pdf.download.pdf/UV-0615-D_Kaelteanlagen-Wartung_2025.pdf | CH | Muster-Wartungsheft, Regeln Dichtigkeitskontrolle | kostenlos (PDF) | Gültig ab 01.09.2025; Wartungsheft ab >3 kg Kältemittel. |
| SMKW (Schweiz. Meldestelle für Kälteanlagen und Wärmepumpen GmbH) | – | CH | – | nicht gefunden | Erscheint nur als mitwirkende Organisation; Meldestelle wird laut BAFU von Lombardi SA betrieben. |
| VDKF-LEC | (via hackceleration.com) | DE | "Logbuch der Branche" für Kälte-Betriebe | nicht gefunden | DACH-Branchenstandard laut Vergleich. |
| KlimaCraft | https://www.capterra.co.uk/software/1107953/KlimaCraft | DE (vermutet) | Kältemittelverfolgung, berechnet CO2-Äq. und Prüfintervall automatisch | 60 EUR/Lizenz/Monat | – |
| R-Log (App) | https://apps.apple.com/ch/app/r-log/id1225244696 | nicht gefunden | Kältemittel-Log-App | nicht gefunden | – |
| F-Gas Solutions (Climalife) | https://apps.apple.com/us/app/id928450681 | – | Kältemittelrechner | kostenlos (App Store) – Details nicht geprüft | Eher Rechner als Logbuch. |

**Sättigung: umkämpft (klein).**
Begründung: Eine offizielle, staatliche Registrierungsplattform existiert (cooling-reg.ch), Muster-Wartungsheft gratis, DACH-Branchenlogbuch (VDKF-LEC) und Fachsoftware (KlimaCraft u.a.) vorhanden. Ein CH-spezifisches digitales Wartungsheft mit Fristen-Erinnerung für kleine Betreiber/WP-Installateure wurde nicht eindeutig gefunden → kleine Lücke möglich, aber Markt klein und niedrige Zahlungsbereitschaft (gesetzliche Pflicht ohne Zwang zur Software).
Marktgrösse: nicht gefunden.

---

## 7. White-Label-Ersatzteilshops / E-Kataloge für Maschinenbauer

| Name | URL | Land | Angebot | Preise | Notizen |
|---|---|---|---|---|---|
| Quanos (ex Docware + TID Informatik) – PARTS-PUBLISHER / SIS.one | https://quanos.com/en/products/quanos-sisone/parts-publisher/ | DE | Ersatzteilkataloge, Service-Info-Systeme | nicht öffentlich (Angebot nach Demo) | Docware + TID seit 2020 zusammen; Zielgruppe Mittelstand bis Enterprise. |
| Partium | AWS Marketplace | AT | Teileidentifikation (visuelle Suche) | 1'700 USD/Monat Initiallizenz (AWS-Listing) | Enterprise. |
| Sparetech | https://www.sap.com/taiwan/products/scm/partners/sparetech-gmbh-sparetech.html | DE | MRO-Ersatzteil-Datenqualität für Betreiber | nicht gefunden | SAP-Partner. |
| door2parts | https://www.softguide.de/programm/door2parts-ersatzteilkatalog | DE | Ersatzteilkatalog + Shop, SaaS | Preis auf Anfrage | – |
| Interactive SPares | https://interactivespares.com/prices | ES | SaaS-Ersatzteilkatalog | ~99–299 EUR/Monat (Quellen widersprüchlich: auch 119/159 EUR genannt) | Öffentliche Preise. |
| PartGrid | https://sourceforge.net/software/product/PartGrid/ | nicht gefunden | SaaS-Katalog | ab 99 EUR/Monat | – |
| EZPARTS | https://www.getapp.com/retail-consumer-services-software/a/ezparts/ | US | Parts-Katalog | ab 55/Monat (Währung unklar) bzw. 50 USD/User/Monat | – |
| Documoto | – | US | Dealer-Parts-Portal | nicht gefunden | Laut Buyer's Guide Top-Wahl für Händlervertrieb. |
| ServiceCPQ | https://www.capterra.ca/software/1055538/servicecpq | nicht gefunden | Parts-Portal mit AI-Suche | 89–129 USD/User/Monat | – |
| SpareParts365 (IT-Solutions Möser) | https://live.tekom.de/fileadmin/user_upload/conference-H21/exhibitors/IT-Solutions_Moeser_e.K/FactSheet_SpareParts365_EN_20211018.pdf | DE | Ersatzteil-Lösung | nicht gefunden | – |
| SCHEMA ST4, Mytro, eparts | – | – | – | nicht gefunden | – |

**Sättigung: umkämpft.**
Begründung: Enterprise-Seite durch Quanos besetzt; Low-End-SaaS mit öffentlichen Preisen ab ~50–150 EUR/Monat existiert international (Interactive SPares, PartGrid, EZPARTS). Lücke denkbar bei **Dienstleistung** (Datenaufbereitung aus CAD/Stücklisten für kleine CH-Maschinenbauer) statt Software; dafür keine direkte Evidenz gefunden.
Marktgrösse: nicht gefunden.

---

## 8. Schweizer Gebrauchtmaschinen-Marktplätze und Broker (Industrie)

| Name | URL | Land | Angebot | Preise | Notizen |
|---|---|---|---|---|---|
| Machineseeker / Maschinensucher (Scout24-ähnliche Plattform, Betreiber nicht geprüft) | https://www.maschinensucher.de/mss/schweiz | DE | Marktplatz Gebrauchtmaschinen | Inseratpreise nicht gefunden | "Schweiz gebraucht kaufen (1.529)" Anzeigen; viele Anbieter aus DE. |
| Machinio | https://www.machinio.com/material-handling/zurich | US | Aggregator | nicht gefunden | CH-Listings vorhanden. |
| Surplex | https://surplex.com | DE | Industrieauktionen (Insolvenz, Liquidation) | nicht gefunden | CH-spezifische Lose nicht gesehen. |
| Dome Auctions (mit PIPM) | https://www.all-about-industries.com/dome-auctions-auctions-off-machinery-from-four-swiss-industrial-companies-a-1f4920b81f9d8e0d35b7b57c2e0ad6c5/ | EU (Land nicht geprüft) | Industrieauktionen | nicht gefunden | 2025: Maschinenparks von 4 CH-Firmen (u.a. 29 CNC-Maschinen Big Kaiser, Marton AG, Progin, Tabelco). |
| NetBid | https://netbid.com | DE | Online-Industrieauktionen | nicht gefunden | 2023 CH-Auktion benpac produktions ag. |
| landwirt.com (Maschinenmarkt Schweiz) | https://www.landwirt.com/gebrauchte/Schweiz.html | AT | Landtechnik-Marktplatz | nicht gefunden | Agrar, nicht Industrie. |
| Troostwijk | – | NL | – | nicht gefunden (CH) | – |
| Schweizer Occasions-Werkzeugmaschinenhändler | – | CH | – | nicht gefunden | In diesem Screen nicht identifiziert. |

**Sättigung: umkämpft.**
Begründung: Internationale Marktplätze (Machineseeker/Maschinensucher, Machinio) und Auktionshäuser (Surplex, NetBid, Dome) bedienen die Schweiz bereits aktiv; Zweiseiten-Marktplatz mit Netzwerkeffekten → für kapitalschwache Neueinsteiger schwer. Ein lokaler **Broker-/Bewertungsdienst** (Inspektion, Demontage-Koordination, Export) wäre ein Service-Business mit Kapitalbedarf und Haftungsrisiko; keine Evidenz zu Margen gefunden.
Marktgrösse: nicht gefunden.

---

## Gesamtbild (Screen-Ebene)

| # | Nische | Sättigung | Stärkster Gegner | Öffentliche Preisanker |
|---|---|---|---|---|
| 1 | SPS-Versionskontrolle | umkämpft→gesättigt | AMDT octoplant (Hg PE), Copia (VC) | nicht öffentlich |
| 2 | PV-Monitoring Klein | gesättigt | Wechselrichter-Portale (gratis), Solar Manager (CH, 15% Neuanlagen) | CHF 44–72/Jahr |
| 3 | E-Lade-Abrechnung MFH | gesättigt | ewz, EKZ, Swisscharge, eCarUp/smart-me | CHF 5–10/Monat/Ladepunkt |
| 4 | Field-Service HLKSE | gesättigt/umkämpft | HERO, plancraft, bexio, Abacus, STREIT | 20–135 EUR/Nutzer/Monat |
| 5 | Jobbörse Gebäudetechnik | umkämpft | JobCloud, Indeed, Headhunter | CHF 250–420/Inserat (Regionalboards) |
| 6 | Kältemittel-Logbuch | umkämpft (klein) | BAFU cooling-reg.ch, VDKF-LEC, KlimaCraft | 60 EUR/Lizenz/Monat |
| 7 | Ersatzteil-E-Katalog | umkämpft | Quanos, Interactive SPares, PartGrid | 50–299 EUR/Monat (Low-End) |
| 8 | Gebrauchtmaschinen CH | umkämpft | Machineseeker, Surplex, Dome, NetBid | nicht gefunden |

Keine der 8 Nischen ist im Screen als "offen" belegt. Am ehesten Restlücken: (6) CH-spezifisches digitales Wartungsheft mit Fristen für kleine Betreiber; (5) spezialisierte Gebäudetechnik-Jobbörse; (7) Datenaufbereitungs-Service für kleine Maschinenbauer. Alle drei mit kleinem/unklarem Markt und ohne Marktgrössen-Beleg.

---

## SOURCES

| Title | URL | Pub date | Retrieved | Finding | Reliability | Limitations |
|---|---|---|---|---|---|---|
| Hg portfolio – AMDT | https://hgcapital.com/portfolio/amdt | nicht gefunden | 2026-12-17 | AMDT aus Merger AUVESY + MDT Software (US); Hg-Portfolio | E3 | Snippet |
| Mergr – AUVESY-MDT M&A | https://mergr.com/company/auvesy-mdt | nicht gefunden | 2026-12-17 | Owner HgCapital, acquired 16.04.2021; Merger MDT 11.01.2022 | E3 | Aggregator, Daten widersprüchlich |
| industrial-production.de – AUVESY and MDT join forces | https://www.industrial-production.de/economy---business/auvesy-and-mdt-join-forces.htm | nicht gefunden | 2026-12-17 | Hg investierte Anfang 2021, initiierte Merger | E3 | Snippet |
| Siemens – auvesy mdt octoplant (de-ch) | https://www.siemens.com/de-ch/products/auvesy-mdt-octoplant/ | nicht gefunden | 2026-12-17 | octoplant im Siemens-Ökosystem | E3 | Keine Preise |
| Copia pricing | https://copia.io/pricing | nicht gefunden | 2026-12-17 | "Contact us for pricing"; unlimited repos/read seats | E3 | Vendor |
| Copia 16.4M funding (ManufacturingTomorrow) | https://www.manufacturingtomorrow.com/news/2021/10/05/copia-automation-raises-164m-in-funding-to-bring-devops-efficiencies-to-industrial-automation/17677 | 2021-10-05 | 2026-12-17 | 16.4 Mio USD; Team/Enterprise + 14-Tage-Trial | E3 | Alt |
| Siemens TIA VCI Readme V21 | https://docs.tia.siemens.cloud/r/en-us/v21/readme-tia-portal-version-control-interface | nicht gefunden | 2026-12-17 | VCI-Funktion in TIA | E3 | Limit-Aussage (nur Bausteine) aus Snippet, Quelle nicht eindeutig |
| GitHub TIA_Add-In_VCI_Git_Connector | https://www.github.com/IgorCoraine/TIA_Add-In_VCI_Git_Connector | nicht gefunden | 2026-12-17 | OSS VCI↔Git, TIA V16–V18 | E3 | Inoffiziell |
| Food Engineering – open source and AI tools machine programming | https://foodengineeringmag.com/articles/102955-new-open-source-and-ai-tools-make-keeping-track-of-machine-programming-easier | nicht gefunden | 2026-12-17 | AutoSave + versiondog → octoplant (AMDT) | E3 | Snippet |
| Zajadacz – Solar Manager Vorstellung 2024 | https://www.zajadacz.de/documents/AZ_DB_20_2024_SolarManager_Vorstellung_DEHA.pdf | 2024 | 2026-12-17 | 48/72 EUR/Jahr Lizenz; "15% Marktanteil Neuanlagen CH" | E3 | Eigenangabe Vendor, Markt der Preise unklar |
| pv magazine – Solar Manager Brochure | https://www.pv-magazine.de/wp-content/uploads/sites/4/2026/01/SM.pdf | 2026-01 | 2026-12-17 | Aktion 450 EUR/CHF bis 30.01.2026 | E3 | Abgelaufen |
| Digitec – Solar Manager | https://www.digitec.ch/de/s1/product/solar-manager-manager-flux-sm-1118-01-solaranlage-montagematerial-zubehoer-solarenergie-17799363 | 2019 (lt. Snippet) | 2026-12-17 | Basic CHF 44/Jahr; Nutzung nur mit Abo | E3 | Veraltet |
| Solarmanager.ch Preise | https://www.solarmanager.ch/preise-und-abo-funktionen/ | – | 2026-12-17 | Fetch blockiert (ENOTFOUND, nicht allowlisted) | – | Nicht abrufbar |
| DirectIndustry – Solar-Log WEB Enerest | https://directindustry.com/prod/solare-datensysteme-gmbh/product-101501-2314050.html | nicht gefunden | 2026-12-17 | Basis gratis bis 30 kWp | E3 | Händlerverzeichnis |
| Fronius Anlagenüberwachung CH | https://www.fronius.com/de-ch/switzerland/solarenergie/eigenheim/produkte-und-loesungen/anlagen-ueberwachung | nicht gefunden | 2026-12-17 | Solar.web gratis; Premium existiert | E3 | Premium-Preis nicht gefunden |
| photovoltaik.info – Kostenfalle Monitoring | https://www.photovoltaik.info/kostenfallen-pv-monitoring-portal/ | nicht gefunden | 2026-12-17 | Freemium + Lock-in | E3 | Lead-Gen-Seite |
| Solarserver – SMA kostenloses Monitoring | https://www.solarserver.de/2014/10/03/sma-bietet-kostenloses-online-monitoring-fuer-photovoltaik-wechselrichter-sunny-boy-bis-6-kw/ | 2014-10-03 | 2026-12-17 | SMA gratis bis 6 kW | E3 | Alt |
| BFE pubdb 12226 (Fallstudie EFH) | https://pubdb.bfe.admin.ch/de/publication/download/12226 | nicht gefunden | 2026-12-17 | Ertragskontrolle CHF 50/Jahr (Eigenleistung) | E3 | Kein Marktpreis |
| BKW Monitoring-Abo PDF | https://www.bkw.ch/fileadmin/user_upload/02_Gebaeude/02_01_Smart_Energy/016.0124010_CE_Monitoring_A4_DE_Web.pdf | – | 2026-12-17 | Existenz Monitoring-Abo BKW | E3 | Fetch blockiert, Preise nicht gefunden |
| ewz factsheet Mietmodell | https://ewz.ch/dam/ewz/Geschaeftskunden/Elektromobilitaet/dokumente/factsheet-ladeloesung-mietmodell.pdf | nicht gefunden | 2026-12-17 | CHF 35.90/Monat + CHF 95 | E3 | Datum unklar |
| ewz factsheet Abrechnungsmodell | https://www.ewz.ch/dam/ewz/Geschaeftskunden/Elektromobilitaet/dokumente/factsheet-ladeloesung-abrechnungsmodell.pdf | nicht gefunden | 2026-12-17 | CHF 9.90/Monat/Station; Easee/Zaptec | E3 | evtl. älter |
| Swisscharge Properties | https://swisscharge.ch/en/solutions/properties/ | nicht gefunden | 2026-12-17 | CHF 5/Monat; CHF 99 + 99 einmalig | E3 | exkl. MWST |
| Wetzikon Preisblatt E-Mobilität ab 2026 | https://www.wetzikon.ch/stadtwerke/dienstleistungen-projekte/e-mobilitaet/Dokumente/Preisblatt-E-Mobilitaet_ab-2026_VSEP25.pdf | 2025/2026 | 2026-12-17 | CHF 380 + CHF 9.60/Monat | E3 | – |
| Blick Ratgeber E-Mobilität | https://www.blick.ch/auto/service/ratgeber-e-mobilitaet-kosten-herausforderungen-angebote-so-klappts-mit-der-ladestation-zu-hause-id16395959.html | nicht gefunden | 2026-12-17 | EKZ CHF 50/Monat + 5 Rp./kWh | E3 | Sekundär, Datum unklar |
| SVIT Branchenempfehlung Abrechnung Ladeinfrastruktur | https://www.svit.ch/sites/default/files/2024-05/svit_branchenempfehlung_abrechnung-ladeinfrastruktur_de_1.0_2405_0.pdf | 2024-05 | 2026-12-17 | Verrechnungsmodelle, Grundinstallation nicht NK-fähig | E3 | Snippet |
| eCarUp Webinar STWEG/MEG 2025 | https://web.ecarup.com/wp-content/uploads/2025/10/Webinar_ecu_STWEG_MEG-2025.pdf | 2025-10 | 2026-12-17 | smart-me Billing, QR-Rechnung | E3 | Keine Preise |
| trusted.de – HERO Kosten | https://trusted.de/hero-kosten | nicht gefunden | 2026-12-17 | ab ~135 EUR/Monat | E3 | Affiliate |
| Sage SHK | https://www.sage.com/de-de/branchen/handwerk/sanitaer-heizung-und-klima/ | nicht gefunden | 2026-12-17 | 19.90 EUR/Monat | E3 | DE |
| STREIT Software Wärmepumpen | https://www.streit-software.de/branchen/waermepumpen | nicht gefunden | 2026-12-17 | WP-Wartungsverträge-Software | E3 | Keine Preise |
| magicheidi Sanitär/Heizung | https://magicheidi.ch/sanitaer-heizung | nicht gefunden | 2026-12-17 | CH: automatische Fakturierung Wartungsverträge | E3 | Keine Preise |
| bexio Buchhaltungssoftware-Vergleich | https://www.bexio.com/de-CH/buchhaltungssoftware-schweiz-vergleich | 2026 | 2026-12-17 | Abacus/bexio-Positionierung | E3 | Vendor-Vergleich |
| OMR Reviews Handwerkersoftware | https://omr.com/de/reviews/category/handwerkersoftware | nicht gefunden | 2026-12-17 | >10 Seiten Anbieter → stark besetzt | E3 | Indikator, keine Zählung |
| hackceleration – Handwerkersoftware Kältetechnik | https://hackceleration.com/de/labs/vergleich/handwerkersoftware-kaeltetechnik | 2026 | 2026-12-17 | VDKF-LEC Branchenlogbuch; 60 EUR/Lizenz/Monat | E3 | Vergleichsportal |
| FWS Positionspapier Vollzug Dichtigkeitskontrolle | https://fws.ch/wp-content/uploads/2024/10/Positionspapier-Vollzug-Dichtigkeitskontrolle.pdf | 2024-10 | 2026-12-17 | WP: nur Dichtigkeitskontrollpflicht, keine Wartungspflicht | E3 | Verbandsposition |
| BAFU UV-0615-D Kälteanlagen Wartung 2025 | https://www.bafu.admin.ch/dam/bafu/de/dokumente/chemikalien/uv-umwelt-vollzug/anlagen-und-geraete-mit-kaeltemitteln-betrieb-und-wartung.pdf.download.pdf/UV-0615-D_Kaelteanlagen-Wartung_2025.pdf | 09/2025 | 2026-12-17 | Wartungsheft >3 kg; gültig ab 01.09.2025 | E3 | Inhalt nicht abgerufen |
| BAFU Meldung Kälteanlagen/WP | https://www.bafu.admin.ch/de/meldung-kw | nicht gefunden | 2026-12-17 | Meldestelle durch Lombardi SA; cooling-reg.ch | E3 | – |
| BAFU FAQ Meldung | https://www.bafu.admin.ch/dam/de/sd-web/S7MwclQmEMsk/faq-meldung-kaelteanlagen-und-waermepumpen.pdf | nicht gefunden | 2026-12-17 | Registrierung, Kleber-ID-Nummern, Änderungshistorie | E3 | – |
| Kanton Fribourg Kältemittel | https://www.fr.ch/de/energie-landwirtschaft-und-umwelt/umwelt/gefaehrliche-stoffe/kaeltemittel | nicht gefunden | 2026-12-17 | Wartungsheft ab >3 kg | E3 | – |
| Capterra KlimaCraft | https://www.capterra.co.uk/software/1107953/KlimaCraft | nicht gefunden | 2026-12-17 | 60 EUR, Kältemittelverfolgung | E3 | Aggregator |
| Adecco Fachkräftemangel-Index 2025 MM national | https://www.adeccogroup.com/-/media/project/adecco-group/switzerland/swiss-skills-shortage/2025/files/medienmitteilung_fkm_national_2025.pdf | 2025-11-27 | 2026-12-17 | Index −22%; 4/32 Berufsgruppen mit Mangel | E3 | Elektro-Rang nicht gefunden |
| cash.ch – Fachkräftemangel schwächt sich ab | https://www.cash.ch/news/top-news/schweizer-fachkraftemangel-schwacht-sich-weiter-ab-988222 | nicht gefunden | 2026-12-17 | Ausnahmen Gesundheit & Bau | E3 | – |
| jobmittelland.ch Preisliste | https://Jobmittelland.ch/static/preisliste.pdf | nicht gefunden | 2026-12-17 | CHF 420/30 Tage | E3 | Regionalboard |
| jobbern.ch Preisliste | https://www.jobbern.ch/static/preisliste.pdf | nicht gefunden | 2026-12-17 | CHF 250/30 Tage | E3 | Regionalboard |
| Swibeco – jobup | https://www.swibeco.ch/de/jobup/ | nicht gefunden | 2026-12-17 | jobs.ch/jobup Basic + Advanced Tiers | E3 | Keine Preise |
| Quanos PARTS-PUBLISHER | https://quanos.com/en/products/quanos-sisone/parts-publisher/ | nicht gefunden | 2026-12-17 | Docware+TID seit 2020; Preise auf Anfrage | E3 | – |
| Interactive SPares prices | https://interactivespares.com/prices | nicht gefunden | 2026-12-17 | 99–299 bzw. 119/159 EUR/Monat | E3 | Widersprüchlich |
| hackceleration – spare parts catalog software | https://hackceleration.com/labs/use-case/spare-parts-catalog-software | 2026 | 2026-12-17 | Documoto, Quanos SIS.one Positionierung | E3 | Vergleichsportal |
| AWS Marketplace Partium | https://aws.amazon.com/marketplace/pp/prodview-75e4u7gihnsmw | nicht gefunden | 2026-12-17 | 1'700 USD/Monat Initiallizenz | E3 | Zuordnung Listing↔Partium aus Zusammenfassung, nicht geprüft |
| Capterra ServiceCPQ | https://www.capterra.ca/software/1055538/servicecpq | nicht gefunden | 2026-12-17 | 89–129 USD/User/Monat | E3 | Aggregator |
| softguide door2parts | https://www.softguide.de/programm/door2parts-ersatzteilkatalog | nicht gefunden | 2026-12-17 | SaaS, Preis auf Anfrage | E3 | – |
| maschinensucher.de Schweiz | https://www.maschinensucher.de/mss/schweiz | nicht gefunden | 2026-12-17 | 1'529 CH-Anzeigen | E3 | Momentaufnahme |
| all-about-industries – Dome Auctions CH | https://www.all-about-industries.com/dome-auctions-auctions-off-machinery-from-four-swiss-industrial-companies-a-1f4920b81f9d8e0d35b7b57c2e0ad6c5/ | 2025 | 2026-12-17 | 4 CH-Maschinenparks, 29 CNC Big Kaiser | E3 | – |
| NetBid benpac Auktion | https://netbid.com/en/auctions/onlinew/25627742-25627696-Complete-machine-park-of-high-quality-CNC-processing-machines | 2023 | 2026-12-17 | CH-CNC-Auktion | E3 | Beendet |

## Offene Punkte / nicht gefunden
- Preise: octoplant, Copia, Solar-Log Premium, meteocontrol, smart-me, Zaptec/Easee-Software, jobs.ch, Quanos, Surplex.
- Nicht aufgetaucht: Solarfox, easy4you, Move, Juice, Ecocharge, Sorba, BauBit, ServiceM8, Simplex, Craftnote, Fieldcode, ofri, mobile-rapport, Wartungsmanager, gebaeudetechnik.jobs, elektrojobs.ch, Haustech-Jobs, SCHEMA ST4, Mytro, eparts, Troostwijk CH.
- Marktgrössen: für keine der 8 Nischen belastbar gefunden.
- Für E1/E2-Verifikation müssten solarmanager.ch, bkw.ch, adeccogroup.com, bafu.admin.ch, ewz.ch u.a. in der Session-Netzwerk-Allowlist freigegeben werden.
