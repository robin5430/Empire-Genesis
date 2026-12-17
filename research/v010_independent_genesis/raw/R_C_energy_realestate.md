# R_C – Energie x Wohnimmobilien: ZEV/vZEV/LEG, STWEG-Software, Nebenkosten-/Heizkostenabrechnung

Stand: 2026-12-17 · Rolle: Marktforschung (Subagent R_C) · Budget: ca. 30 Suchen/Fetches (verbraucht: 31)

## 0. Methodik und wichtige Einschränkung

- **WebFetch war in dieser Session für alle getesteten Hosts blockiert** (DNS-Auflösung fehlgeschlagen: bfe.admin.ch, elcom.admin.ch, fedlex.admin.ch, ekz.ch, pvshare.ch). Deshalb sind **alle Befunde unten nur aus Such-Snippets und Suchzusammenfassungen (Zuverlässigkeit E3)**. Kein Primärtext wurde vollständig gelesen.
- Damit diese Quellen in einer späteren Runde mit E1/E2 geprüft werden können, müssen in den Netzwerkeinstellungen der Session mindestens folgende Hosts freigegeben werden: `www.fedlex.admin.ch`, `www.bfe.admin.ch`, `pubdb.bfe.admin.ch`, `www.elcom.admin.ch`, `www.ekz.ch`, `celium.ch`, `pvshare.ch`.
- Angaben mit der Markierung **[Fachwissen, nicht verifiziert]** stammen nicht aus einer Quelle, die in dieser Session abgerufen wurde. Sie müssen geprüft werden, bevor sich jemand darauf stützt.
- Preise stammen überwiegend von **Anbieterseiten oder Vergleichsseiten von Wettbewerbern** (celium.ch, pvshare.ch, blog.fairwalter.com). Sie können interessengeleitet sein.

---

## 1. Regulierung

### 1.1 Rechtsgrundlagen (SR-Nummern)

| Erlass | SR | Relevanz | Status der Prüfung |
|---|---|---|---|
| Energiegesetz (EnG) | 730.0 | Art. 17/18 EnG: Eigenverbrauch, ZEV. Art. 16 Abs. 1 EnG (laut BFE-Erläuterungsbericht): ZEV dürfen die Anschlussleitungen des bestehenden Netzes nutzen | SR-Nr. [Fachwissen, nicht verifiziert]. Inhalt zu Art. 16 Abs. 1 laut Snippet aus einem BFE-Bericht (E3) |
| Energieverordnung (EnV) | 730.01 | Art. 14–18 EnV: ZEV-Detailregeln. Art. 16 Abs. 1–3 EnV: Kostenüberwälzung im Miet- und Pachtverhältnis | SR-Nr. [Fachwissen, nicht verifiziert]. Art. 16 laut BFE-Erläuterungsbericht (E3) |
| Stromversorgungsgesetz (StromVG) | 734.7 | Art. 17e StromVG: LEG. Abs. 1 erlaubt den internen Absatz unter Nutzung des Verteilnetzes, Abs. 3 regelt den reduzierten Netznutzungstarif | Inhalt laut EKZ-Tarifblatt (E3). SR-Nr. [Fachwissen] |
| Stromversorgungsverordnung (StromVV) | 734.71 | Art. 19e StromVV: Teilnahmeverhältnis. Art. 19h StromVV: Netznutzung LEG | Laut Merkblatt von Stadtwerk Winterthur (E3) |
| Branchendokument VSE «BD LEG – CH 2025 (V2)» | – (Selbstregulierung, nicht verbindlich) | Umsetzung der LEG durch die Netzbetreiber, Sanktionen bei Pflichtverletzungen | Snippet strom.ch (E3) |
| Mantelerlass («Bundesgesetz über eine sichere Stromversorgung mit erneuerbaren Energien») | – | Stimmvolk-Ja am 9.6.2024. Gestaffelt in Kraft (vZEV/Anschlussleitung 1.1.2025, LEG 1.1.2026) | Volksabstimmung [Fachwissen, nicht verifiziert]. Daten vZEV 01.2025 und LEG 1.1.2026 durch Snippets bestätigt (E3) |

### 1.2 Inhaltliche Regeln

**ZEV (klassisch, seit 2018 [Fachwissen])**
- Mehrere Endverbraucher am selben Ort schliessen sich zusammen und beziehen gemeinsam Strom von einer eigenen Produktionsanlage (meist PV). Gegenüber dem Netzbetreiber gilt der ZEV als **ein einziger Endverbraucher mit einem Messpunkt**. Die interne Messung und die Abrechnung organisiert der ZEV selbst [Fachwissen; mit ewz-Leitfaden und SAK-Merkblatt konsistent, E3].
- **Preisregel für Mieter (Art. 16 EnV):** Die internen Kosten werden mit dem **externen Standardstromprodukt** verglichen, das der Mieter ohne ZEV bezahlen müsste. Laut BFE ist es falsch, den (wegen der Grösse oft tieferen) externen Tarif des ZEV selbst als Massstab zu nehmen (E3, BFE-Erläuterungsbericht). Der genaue Wortlaut der Obergrenze, insbesondere die frühere «80 %-Regel» oder ob «nicht höher als das externe Standardprodukt» gilt, wurde **nicht verifiziert**. Ein BFE-Erläuterungsbericht erwähnt eine geplante «Vereinfachung» von Art. 16 Abs. 1–3 EnV (E3). Die aktuell gültige Fassung muss auf fedlex geprüft werden.
- Seit 2025 dürfen Kosten eines internen Verteilnetzes über den Strompreis an die Teilnehmenden weitergegeben werden (BFE-Faktenblatt, E3, Umfang nicht geprüft).
- **MWST:** Die ESTV hat eine eigene Publikation «MWST KG ZEV». Es gibt also steuerliche Fragen, z. B. ob die interne Stromlieferung steuerbar ist und ab welcher Umsatzschwelle (E3, Inhalt nicht gelesen).

**vZEV (virtueller ZEV, seit 1.1.2025)**
- Mehrere Gebäude oder Teilnehmende können sich über die **Anschlussleitung bis zum Netzanschlusspunkt bzw. Verknüpfungspunkt** zusammenschliessen, unter 1 kV (BFE-Entwurf, E3; Kanton ZH: «vZEV seit 01.2025», E3). Die Messung übernimmt der Netzbetreiber mit Smart Metern. Der Netzbetreiber verlangt dafür Mess- und Abrechnungsgebühren (siehe Preise Abschnitt 3).

**LEG (Lokale Elektrizitätsgemeinschaft, seit 1.1.2026)**
- In Kraft seit **1.1.2026** (zh.ch-Mitteilung 2026, BFE-Erläuterung, E3).
- Bedingungen laut Kanton ZH, Gemeinde-Informationen und EKZ-Bedingungen (E3):
  - Alle Teilnehmenden in **derselben Gemeinde** und im **selben Netzgebiet**.
  - **Dieselbe Netzebene** (NE5 oder NE7), Austausch höchstens über NE5, gespeist vom **selben Unterwerk**, kein Anschluss über 36 kV (NE1–4).
  - Alle Teilnehmenden mit **intelligenten Zählern** (Smart Meter).
  - Gründung beim Netzbetreiber **3 Monate im Voraus, auf Quartalsbeginn** melden (Gemeinde-Info, E3).
- **Netznutzungsabschlag:** **40 %**, wenn nur NE7 genutzt wird, **20 %**, wenn NE5 einbezogen ist. EKZ-Formel: (Arbeitstarif + Leistungstarif) × LEG-Abschlag × LEG-Bezug / Gesamtbezug (EKZ-Tarifblatt LEG 2026, E3).
- **Mindestanteil der Produktionsleistung** (oft als «5 % der Anschlussleistung» zitiert): **nicht gefunden / nicht verifiziert**.
- **Neue Revision (November 2026):** Laut einer BFE-Erläuterung sollen Anlagen mit Förderung über das **Einspeisevergütungssystem (EVS/KEV)** von der LEG-Teilnahme ausgeschlossen werden. Umfang und Inkrafttreten wurden nicht verifiziert (E3).
- **Effekt auf den Strompreis (Celium, Anbieter, E3):** BKW von ca. 27.70 auf ca. 24.42 Rp./kWh in der 40 %-Zone, EKZ von ca. 24.13 auf ca. 22.05 Rp./kWh, Primeo Netz von ca. 31.98 auf ca. 27.49 Rp./kWh. **Die Ersparnis liegt also bei ca. 2–4.5 Rp./kWh auf dem intern ausgetauschten Strom.** Für einen Haushalt mit z. B. 1'000–1'500 kWh LEG-Bezug pro Jahr sind das grob **CHF 20–70 pro Jahr** (eigene Rechnung, Annahme). Das ist das Volumen, aus dem eine Abrechnungsgebühr bezahlt werden muss.

**Wer darf abrechnen?**
- ZEV: Der ZEV bzw. der Grundeigentümer ist intern verantwortlich und kann die Abrechnung an Dritte (Techem, ista, smart-me usw.) auslagern [Fachwissen, konsistent mit Anbieterangeboten, E3]. Eine besondere Bewilligung für Abrechnungsdienstleister wurde **nicht gefunden**.
- LEG: Es gibt einen **LEG-Vertreter** als Ansprechpartner des Netzbetreibers. Netzbetreiber wie EKZ bieten die interne Abrechnung selbst als Dienstleistung an (EKZ-AGB LEG-Abrechnung V1 vom 8.7.2026, E3).

### 1.3 Statistiken

| Kennzahl | Wert | Quelle | Zuverl. |
|---|---|---|---|
| PV-Anlagen CH Ende 2025 | **338'270 Anlagen, 9'498.6 MW** | Statistik Sonnenenergie 2025 (Swissolar/BFE, 3.7.2026), via pv-magazine | E3 |
| PV-Zubau 2025 | **1'333 MW** (2024: ca. 1'798–1'800 MW). Erster Rückgang seit 2017 | ebd. | E3 |
| Solarstrom 2025 | fast 8 TWh, **13.7 % des Endverbrauchs** | ebd. | E3 |
| Grösstes Zubau-Segment 2025 | Gewerbe/Industrie 547 MW | ebd. | E3 |
| Wohnsektor-Anteil am Zubau | 42 % der neuen Anlagen (2024) | Swissolar Faktenblatt 2025 | E3 |
| Batteriespeicher | +70 % Marktwachstum (2025) | ebd. | E3 |
| Prognose Zubau | konstant ca. 1.5 GW/Jahr | Swissolar via pv-magazine 11/2025 | E3 |
| **Anzahl ZEV in der Schweiz** | **nicht gefunden** | – | – |
| Anzahl vZEV / LEG | **nicht gefunden**. Celium vergleicht **24 LEG-Anbieter**, was auf einen dicht besetzten Anbietermarkt hindeutet | celium.ch | E3 |
| Eigenverbrauchsquoten (2018–2020) | 43 % (<30 kW) bis 72 % (>500 kW) | BFE-Evaluation | E3 |

---

## 2. Wettbewerber ZEV / vZEV / LEG

| Name | URL | Angebot | Zielgruppe | Preise | Notizen |
|---|---|---|---|---|---|
| smart-me (autobill) | web.smart-me.com / doc.smart-me.com | Zähler + Cloud-Abrechnung ZEV, Nebenkosten-Schnittstellen (u. a. Fairwalter) | Installateure, Eigentümer, Verwaltungen | **CHF 55/Messpunkt/Jahr** (ca. CHF 4.60/Mt) für Betrieb und Rechnungsstellung. Einrichtung CHF 250 einmalig plus CHF 9/Messpunkt. Abrechnung max. 4×/Jahr, Mindestlaufzeit 2 Jahre | Hardware und Software aus einer Hand. Schweizer Anbieter |
| Techem (Schweiz) | techem.com/ch | ZEV, vZEV, E-Mobilität, Heiz- und Nebenkostenabrechnung | Verwaltungen, Eigentümer | ZEV: **CHF 50/Objekt/Jahr** Grundgebühr plus **CHF 35/Stromzähler/Jahr**, Ladestation CHF 54/Jahr. Flyer vom 12.02.2026: Abrechnung **CHF 36/Zähler/Jahr (ZEV)** bzw. **CHF 62/Zähler/Jahr (vZEV)** | Kombiniert ZEV mit der Heizkostenabrechnung. Starker Bündelvorteil |
| ista swiss ag | ista.com/ch | ZEV-Abrechnung, Messung aller Medien (HLKSE) | Verwaltungen, institutionelle Eigentümer | nicht öffentlich | Konzern, gleicher Bündelvorteil wie Techem |
| NeoVac | neovac.ch | ZEV-Module zusätzlich zur Heiz- und Nebenkostenabrechnung (laut Solar-Ratgeber) | Verwaltungen | nicht öffentlich / nicht gefunden | Schweizer Marktführer bei der Messung [Fachwissen, nicht verifiziert] |
| WWZ (Zug) | wwz.ch | ZEV/vZEV-Messung und -Abrechnung | Kunden im Netzgebiet | 2026: ca. **CHF 8.15/Messpunkt/Mt** direkt, ca. CHF 14.75 Wandlermessung. Aus einem verstümmelten Auszug gelesen, verifizieren | Netzbetreiber |
| ewl (Luzern) | ewl-luzern.ch | Verrechnungsdienstleistung ZEV 2026 | Netzgebiet | Grundgebühr CHF 300/500 pro ZEV, CHF 50/90 pro Messpunkt. Spalten unklar | Netzbetreiber |
| Stadtwerke Wetzikon | wetzikon.ch | vZEV, LEG | Netzgebiet | vZEV: **CHF 9.00/Zähler/Mt** (direkt), CHF 16.00 (Wandler), exkl. MWST | Netzbetreiber |
| EKZ | ekz.ch | LEG-Abrechnung (AGB V1, 8.7.2026), LEG-Netznutzung | nur LEGs im EKZ-Netz | **1.5 Rp./kWh** auf intern abgesetzter Energie (exkl. MWST), Schuldner ist der LEG-Vertreter | **Grösster Kantonswerk-Konkurrent mit Abrechnung direkt beim Netzbetreiber** |
| ewz | ewz.ch | ZEV-Verrechnungslösungen, Leitfaden Eigenverbrauch | Geschäftskunden/Immobilien | nicht gefunden | – |
| CKW | ckw.ch | Wärme- und Wasserkostenabrechnung, ZEV-Angebote | – | Wärme/Wasser: CHF 1.80/Zähler/Mt. ZEV: nicht gefunden | – |
| BKW | bkw.ch | – | – | nicht gefunden | – |
| Celium | celium.ch | LEG-Plattform, Vergleichsseite | LEG-Gründer | ca. **CHF 187/Jahr** im Beispiel einer LEG mit 15 Teilnehmenden, Modell mit 20 % Anteil an der Wertschöpfung. Startangebot: Anteil im 1. Jahr halbiert | Anbieter, Vergleich nicht neutral |
| Upgrid | (via celium.ch) | LEG-Software | LEG | ca. CHF 288/Jahr (Celium-Beispiel) | – |
| PVshare | pvshare.ch | vZEV/LEG-Cockpit | vZEV/LEG | Pro **CHF 27.50**, Pro+ CHF 30.25 pro Teilnehmer/Jahr (eigene Angabe). In der Celium-Rechnung CHF 442–483/Jahr | Anbieter, eigener Vergleich |
| LEG Manager | (via celium.ch) | LEG-Software | LEG | CHF 180–360/Jahr (Celium) | – |
| zevvy | (via celium/pvshare) | vZEV/LEG | vZEV/LEG | Lite CHF 42/Einheit/Jahr (PVshare). CHF 375–960/Jahr (Celium) | **Existiert**. Nicht zu verwechseln mit dem US-Unternehmen «Zevvy» (EV-Leasing) |
| Egon AG | (via pvshare) | vZEV-Abrechnung | – | Einstieg CHF 40/Einheit/Jahr | – |
| SEL | (via pvshare) | vZEV-Abrechnung | – | CHF 42–78/Einheit/Jahr | – |
| exnaton | (via celium) | LEG/Energy-Community-Plattform | EVU, LEG | nicht gefunden | ETH-Spin-off [Fachwissen, nicht verifiziert] |
| LEGhub (CELhub) | (via celium) | LEG-Plattform | LEG | nicht gefunden | **Existiert** (in der Celium-Liste) |
| Groupe E «Smart Solar EASY» | (via celium) | LEG | Netzgebiet Groupe E | nicht gefunden | Netzbetreiber |
| SwissZEV | swisszev.ch | ZEV-Software, Bewohner-App, Wallbox-Steuerung, Prognosen | ZEV | nicht gefunden | – |
| ABB meter2cash | new.abb.com | ZEV-Abrechnungslösung (Hardware + Software) | Installateure | nicht gefunden | Konzern |
| Enshift, Solarify, Optimatik, Swiss Smart Energy, Encontrol, Sunergy, eSmart | – | – | – | **nicht gefunden** (Existenz in dieser Session nicht bestätigt) | Nicht behaupten, dass es sie gibt |

**Preisband ZEV/vZEV-Abrechnung:** ca. **CHF 27–78 pro Einheit und Jahr** bei Software-Anbietern, **CHF 36–62 pro Zähler und Jahr** bei Techem, **CHF 8–16 pro Zähler und Monat** bei Netzbetreibern (inkl. Messung). Die LEG-Abrechnung bei EKZ kostet 1.5 Rp./kWh.

---

## 3. STWEG (Stockwerkeigentum)

### 3.1 Markt
| Kennzahl | Wert | Quelle | Zuverl. |
|---|---|---|---|
| Amtliche Anzahl STWE-Wohnungen | **nicht vorhanden**. Laut ZKB fehlen Registerdaten, Anzahl und Eigenschaften der STWE-Wohnungen sind unbekannt | zkb.ch Blog | E3 |
| STWE-Wohnungen 2000 → 2010 | 237'700 → **373'500** | Bericht zur Erhebung (BWO/BFS-Kontext) | E3 |
| Wohnungen gesamt Ende 2024 | 4.84 Mio. (1.8 Mio. Wohngebäude) | BFS GWS | E3 |
| Wohneigentumsquote 2022 | 35.9 % | BFS Strukturerhebung | E3 |
| Kanton ZH | etwa jede 5. Wohnung ist STWE | ZKB | E3 |
| Anteil selbstverwalteter STWEG | **nicht gefunden** | – | – |
| Erneuerungsfonds | >80 % der untersuchten STWEG haben einen (HSLU). Laut BDO hat über die Hälfte zu wenig Geld im Fonds. Es gibt keine gesetzliche Pflicht zur Äufnung. Richtwert 0.8 % des Gebäudeversicherungswerts pro Jahr (BFE/BWO) | HSLU, BDO, BWO | E3 |

### 3.2 Honorare professioneller STWEG-Verwalter
| Quelle | Wert | Zuverl. |
|---|---|---|
| forms-legal.com (Vertragsvorlage) | CHF 200–350 pro Einheit/Jahr (Wohnen), exkl. MWST | E3 |
| Beobachter | CHF 350–500 pro Wohnung/Jahr **plus** Grundhonorar ca. CHF 2'500/Jahr | E3 |
| blog.fairwalter.com (Wettbewerber, zitiert SVIT-Richtwerte) | CHF 40–95 pro Wohnung/**Monat** (STWEG mit 4–20 Wohnungen) | E3, interessengeleitet. Die Spannen widersprechen sich um den Faktor ~2 |

### 3.3 Software-Wettbewerber (Selbstverwaltung)
| Name | URL | Angebot | Zielgruppe | Preise | Notizen |
|---|---|---|---|---|---|
| EinfachSTWEG | einfachstweg.ch | Software für die STWEG-Selbstverwaltung | selbstverwaltete STWEG | ab CHF 30/Mt, Jahresrechnung | Direktkonkurrent für Nische (2) |
| OwnerHub | ownerhub.ch | STWEG-Software und Eigentümerportal | STWEG, Vermieter, Verwaltungen | CHF 39/Mt (1 Liegenschaft, bis 20 Benutzer). CHF 79 bzw. 199/Mt für Vermieter bzw. Verwaltungen | Direktkonkurrent |
| Kring | kring.ch/steg | STWEG-App (Entscheide, Kommunikation) | STWEG | CHF 11/Mt im 1. Jahr, danach ab CHF 9/Mt, 60 Tage gratis | Sehr günstig |
| LIMMOBI | limmobi.ch | Verwaltungssoftware | Private, STWEG | CHF 9/Mt (1–2 Einheiten) bis CHF 44/Mt (bis 100 Einheiten), inkl. MWST | – |
| Fairwalter | fairwalter.com | Verwaltungssoftware inkl. STWE, Eigentümerportal, Versammlungsmodul | Verwaltungen, Private | Light CHF 29/Mt (10 Objekte, 1 Nutzer), Basic 99, Professional 299, Enterprise 699 (Drittquelle 2026) | Schnittstelle zu smart-me (ZEV) |
| dxImmo | dximmo.ch | Software für Verwaltungen | Verwaltungen | CHF 99/Mt (1 Nutzer, 1 Liegenschaft), +CHF 25 je weiterer Nutzer/Liegenschaft | – |
| Rimo R5, GARAIO REM, ImmoTop, Allthings, Casasoft, Stockwerk.app, Condo, Immomig | – | – | – | **nicht geprüft / nicht gefunden** in dieser Session | Profi-Verwaltungssoftware [Fachwissen] |

---

## 4. Private Vermieter, Nebenkosten- und Heizkostenabrechnung

### 4.1 Markt
| Kennzahl | Wert | Quelle | Zuverl. |
|---|---|---|---|
| Anteil der Mietwohnungen im Besitz von Privatpersonen | **47 % (2021)**. 2000: ca. 57 %, 2017: 49 % (sinkend) | BFS/BWO, SRF | E3 |
| Kantone | GE 26–27 %, TI/VS ca. 68–70 % | BFS/BWO | E3 |
| Neuester Datensatz | «Eigentümertyp der Mietwohnungen» auf opendata.swiss (Metadaten 03/2026) | opendata.swiss | Zahlen nicht ausgelesen |
| Absolute Zahl privater Mietwohnungen | **nicht gefunden**. Grobe Herleitung: ca. 2.2–2.3 Mio. Mietwohnungen × 47 % ≈ 1 Mio. (**eigene Schätzung, Mietwohnungsbestand nicht verifiziert**) | – | Annahme |
| Rechtsrahmen | Nebenkosten nur bei ausdrücklicher Vereinbarung (OR 257a). Abrechnung mindestens jährlich (VMWG Art. 4). Referenzzinssatz 1.25 % seit 2.9.2025 (Stand Snippets Mitte 2026; aktuellen Wert beim BWO prüfen) | valtis.ch, mietkosten.ch | E3 |

### 4.2 Software und Services für Privatvermieter
| Name | URL | Angebot | Zielgruppe | Preise | Notizen |
|---|---|---|---|---|---|
| Mietpult | mietpult.ch | Nebenkostenabrechnung, Mietanpassungsbriefe, Mieterwechsel nach CH-Mietrecht | Privatvermieter | Einzelkauf **CHF 29**. Basis CHF 59/Jahr (≤3 Whg), Standard CHF 99/Jahr (≤10), Plus CHF 179/Jahr (≤30), inkl. MWST | **Deckt Nische (3) fast genau ab, sehr günstig** |
| Valtis | valtis.ch | «Betreute Selbstverwaltung»: Software plus Service pro Fall | Privatvermieter | Basis CHF 39/Mt, Tasks pro Fall CHF 79–399 (z. B. Nebenkostenabrechnung) | Hybrid aus Service und Software, Direktkonkurrent |
| LIMMOBI | limmobi.ch | s. o. | Private | ab CHF 9/Mt | – |
| Fairwalter Light | fairwalter.com | s. o. | Private | CHF 29/Mt | – |
| OwnerHub Vermieter | ownerhub.ch | s. o. | Vermieter | CHF 79/Mt | – |
| DE-Tools (immocloud, hellohousing, WISO Vermieter) | – | Vermieter-Software | DE-Markt | EUR 4.99–12.90/Mt bzw. ab EUR 34.99 | Bilden das CH-Mietrecht nicht ab, daher nur ein Preis-Anker |
| «ImmoMaster», «Vermieter-App», «Rentola», «Immo-Pal» | – | – | – | **nicht gefunden** | – |
| Prüfservice Heiz- und Nebenkostenabrechnung | (Anbieter nicht eingeordnet) | Prüfung einer Abrechnung | Mieter/Vermieter | CHF 248 pro Abrechnung | Anbieter nicht verifiziert |

### 4.3 Heizkostenabrechnung (VHKA/VEWA): Marktstruktur
- In der Schweiz aktiv: **ista swiss ag** (Preisliste CH 2023: Inbetriebnahme Erstgerät CHF 210, Folgegerät CHF 75), **Techem Schweiz**, **NeoVac**, **CKW** (Wärme/Wasser CHF 1.80/Zähler/Mt). Brunata/Minol in der Schweiz: **nicht gefunden**.
- Schweizer Marktanteile: **nicht gefunden**. Zum Vergleich Deutschland: ista und Techem zusammen 50–60 % laut Bundeskartellamt. Der Markt ist dort ein Oligopol, das gilt aber **nicht automatisch** für die Schweiz.
- Das Geschäft ist **geräte- und ablesebasiert** (Funk-Erfassung, Eichung, Montage). Es braucht Kapital, Logistik und Vor-Ort-Präsenz. Mit dem Gründerprofil (Automatiker EFZ) ist die Montage zwar technisch nahe, für einen Nebenerwerb mit <5k CHF aber kaum skalierbar.
- BFE/EnergieSchweiz-Modell **VEWA** (verbrauchsabhängige Energie- und Wasserkostenabrechnung) existiert als Standard (pubdb.bfe.admin.ch, E3).

---

## 5. SOURCES

Abgerufen: 2026-12-17. Zuverlässigkeit: E1 = Primärquelle abgerufen, E2 = Sekundärquelle abgerufen, E3 = nur Snippet. **Alle Quellen sind E3**, weil WebFetch blockiert war.

| Title | URL | Pub date | Retrieved | Finding | Rel. | Limitations |
|---|---|---|---|---|---|---|
| BFE Erläuterungsbericht StromVV-Revision | https://www.newsd.admin.ch/newsd/message/attachments/91799.pdf | 2025/2026 | 2026-12-17 | Umsetzung des Mantelerlasses per 1.1.2026, EVS-Anlagen sollen von der LEG ausgeschlossen werden | E3 | Snippet. Datum der Revision unklar |
| ElCom FAQ ES2050 ab Mantelerlass (Update 10.02.2026) | https://www.elcom.admin.ch/dam/de/sd-web/weRgj22ICsTE/FAQ%20ES2050%20ab%20Mantelerlass_Update%20vom%2010.02.2026.pdf | 10.02.2026 | 2026-12-17 | Verweis auf EnV-Fassung ab 1.1.2026 (AS 2025 138) | E3 | Fetch blockiert |
| EKZ Tarifblatt LEG ENP26 | https://www.ekz.ch/dam/ekz/angebote/strom/produzenten-und-gemeinschaften/eigenstromx/EKZ-Tarifblatt-LEG-ENP26.pdf | 2026 | 2026-12-17 | Abschlag 40 %/20 %, Formel, Art. 17e StromVG | E3 | Snippet |
| EKZ LEG-Abrechnung Tarifblatt 2026 | https://www.ekz.ch/dam/ekz/angebote/solar/stromgemeinschaften/leg-abrechnung/2026-EKZ-LEG-Abrechnung-Tarifblatt.pdf | 2026 | 2026-12-17 | 1.5 Rp./kWh Dienstleistungsentgelt | E3 | Snippet |
| EKZ AGB LEG-Abrechnung V1 | https://www.ekz.ch/dam/ekz/angebote/solar/stromgemeinschaften/leg-abrechnung/20260708-AGB-LEG-Abrechnung_V1.pdf | 08.07.2026 | 2026-12-17 | Schuldner LEG-Vertreter, nur im EKZ-Netz | E3 | Snippet |
| LEG Bedingungen EKZ | https://www.ekz.ch/dam/ekz/angebote/strom/produzenten-und-gemeinschaften/leg/LEG-Bedingungen-EKZ.pdf | 2026 | 2026-12-17 | max. NE5, selbes Unterwerk, nicht >36 kV | E3 | Snippet |
| Kanton ZH: Lokale Elektrizitätsgemeinschaften | https://www.zh.ch/de/news-uebersicht/mitteilungen/2026/umwelt-tiere/klima/lokale-elektrizitaetsgemeinschaften.html | 2026 | 2026-12-17 | gleiche Gemeinde, Netzgebiet, Netzebene, Smart Meter | E3 | Snippet |
| Kanton ZH: LEG, vZEV und Solarstromeinspeisung | https://www.zh.ch/content/dam/zhweb/bilder-dokumente/themen/umwelt-tiere/energie/energiepraxis/leg_vzev_und_solarstromeinspeisung.pdf | ca. 2025 | 2026-12-17 | vZEV seit 01.2025 | E3 | Snippet |
| Stadtwerk Winterthur Merkblatt AbrechnungKomfort LEG | https://stadtwerk.winterthur.ch/dam/jcr:93abccd9-bd76-45d7-bb14-afdaac0a9024/Merkblatt%20AbrechnungKomfort%20LEG.pdf | 2026 | 2026-12-17 | Art. 19e, 19h StromVV, VSE BD LEG-CH 2025 | E3 | Snippet |
| Information LEG Hauptwil-Gottshaus | https://www.hauptwil-gottshaus.ch/fileadmin/hauptwil-gottshaus/30_verwaltung/40_dienstleistungen/110_Elektrizitaet/Information_LEG_Hauptwil-Gottshaus.pdf | 2025/26 | 2026-12-17 | NE5/NE7, 3 Monate Vorlauf auf Quartalsbeginn | E3 | Gemeindedokument |
| VSE Branchendokument LEG | https://www.strom.ch/de/media/15458/download | 2025 | 2026-12-17 | BD LEG – CH 2025 V2, Szenarien, Sanktionen | E3 | Selbstregulierung |
| BFE pubdb (Erläuterung EnV, Art. 16) | https://pubdb.bfe.admin.ch/de/publication/download/11641 | ca. 2025 | 2026-12-17 | Vergleich mit externem Standardprodukt, Art. 16 Abs. 1 EnG Anschlussleitung | E3 | Wortlaut der Obergrenze nicht verifiziert |
| ESTV MWST ZEV | https://www.estv.admin.ch/dam/de/sd-web/vdLr6oo8RVQG/mwst-kg-zev-de.pdf | – | 2026-12-17 | Eigene MWST-Publikation zum ZEV | E3 | Inhalt nicht gelesen |
| pv magazine: PV-Zubau CH 2025 sinkt auf 1.33 GW | https://www.pv-magazine.de/2026/07/10/photovoltaik-zubau-in-der-schweiz-sinkt-2025-auf-133-gigawatt/ | 10.07.2026 | 2026-12-17 | 338'270 Anlagen, 9'498.6 MW, 1'333 MW Zubau, 13.7 % | E3 | Sekundärquelle |
| Statistik Sonnenenergie 2025 (Bericht) | https://www.swissolar.ch/_default_upload_bucket/12679-20260703_statistik_sonnenenergie_2025_bericht_de_def.pdf | 03.07.2026 | 2026-12-17 | Primärbericht | E3 | Segment MFH nicht ausgelesen |
| Swissolar Faktenblatt PV Schweiz 2025 | https://www.swissolar.ch/02_markt-politik/faktenblatt/de_2025_faktenblatt_pv_schweiz_sws.pdf | 2025 | 2026-12-17 | 42 % des Zubaus im Wohnsektor (2024) | E3 | Snippet |
| smart-me Webinar autobill | https://web.smart-me.com/wp-content/uploads/2025/10/2025-10-22-smart-me-Webinar-autobill-1.pdf | 22.10.2025 | 2026-12-17 | CHF 55/Messpunkt/Jahr, Setup CHF 250 | E3 | Webinar-Folien |
| smart-me Doku Service Charge Settlement | https://doc.smart-me.com/third-party-systems/service-charge-settlement | – | 2026-12-17 | max. 4×/Jahr, 2 Jahre Mindestlaufzeit | E3 | – |
| Techem Preise E-Mob/ZEV/App | https://techem.com/content/dam/techem-ch/documents/produktkatalog-und-preisliste/Flyer%20Preise%20E-Mob_ZEV_App_04062024_QR-Code%20Abrechnungsl%C3%B6sungen_web.pdf | 04.06.2024 | 2026-12-17 | CHF 50/Objekt, CHF 35/Zähler, CHF 54/Ladestation | E3 | Stand 2024 |
| Techem Flyer Unterschied ZEV/vZEV | https://www.techem.com/content/dam/techem-ch/documents/zev/Flyer_Unterschied%20ZEV_vZEV_12022026.pdf.coredownload.inline.pdf | 12.02.2026 | 2026-12-17 | CHF 36 (ZEV) vs. CHF 62 (vZEV) pro Zähler/Jahr | E3 | – |
| WWZ Preise ZEV 2026 | https://www.wwz.ch/-/media/privatpersonen/energie/eigenproduktion/zev/preise-zev-2026.pdf | 2026 | 2026-12-17 | ca. CHF 8.15/14.75 pro Messpunkt/Mt | E3 | Spalten aus Auszug unsicher |
| ewl PB Verrechnungsdienstleistung ZEV 2026 | https://www.ewl-luzern.ch/content-media/documents/ewl_PB_EDL_Verrechnungsdienstleistung_ZEV_2026.pdf | 2026 | 2026-12-17 | CHF 300/500 Grundgebühr, CHF 50/90 pro Messpunkt | E3 | Spalten unklar |
| Wetzikon Preisblatt vZEV ab 2026 | https://www.wetzikon.ch/stadtwerke/dienstleistungen-projekte/Energiegemeinschaften/Dokumente/vZEV/Download-Bereich/Preisblatt-vZEV_ab-2026_VSEP25.pdf | 2025 | 2026-12-17 | CHF 9/16 pro Zähler/Mt | E3 | – |
| CKW Wärme- und Wasserkostenabrechnung | https://www.ckw.ch/_Resources/Persistent/3/e/1/f/3e1f2b7485aa10eb53a95f2f9862f01f88b62280/20250519_Waerme_und_Wasserkostenabrechnung.pdf | 19.05.2025 | 2026-12-17 | CHF 1.80/Zähler/Mt | E3 | – |
| ista ZEV-Angebot | https://www.ista.com/fileadmin/media_ista/switzerland_ch/Documents/de/Brochures/ista_swiss_ag_-_ZEV_Angebot.pdf | – | 2026-12-17 | ZEV-Abrechnung, alle Medien | E3 | keine Preise |
| ista CH Preisliste 2023 | https://www.ista.com/fileadmin/twt_customer/countries/content/Switzerland/Broschueren/ista_CH_Preisliste_2023.pdf | 02/2023 | 2026-12-17 | Inbetriebnahme CHF 210/75 | E3 | veraltet |
| Celium LEG-Anbieter-Vergleich | https://celium.ch/de/leg-anbieter-vergleich.html | 2026/27 | 2026-12-17 | 24 Anbieter. Celium ca. CHF 187, Upgrid 288, PVshare 442–483, LEG Manager 180–360, zevvy 375–960 pro Jahr (LEG mit 15 TN) | E3 | Anbieter, nicht neutral |
| Celium LEG-Tarife 2026 | https://celium.ch/de/leg-tarife/ | 2026 | 2026-12-17 | BKW, EKZ, Primeo: Preiseffekt der LEG | E3 | Anbieter |
| PVshare Vergleich vZEV-Anbieter | https://pvshare.ch/de/vzev/vergleich-vzev-anbieter | – | 2026-12-17 | PVshare CHF 27.50/30.25, Egon 40, SEL 42–78, zevvy 42 pro Einheit/Jahr | E3 | Anbieter |
| SwissZEV | https://swisszev.ch/ | – | 2026-12-17 | ZEV-Software mit App | E3 | Werbung |
| Solarpanelswiss Wiki ZEV-Software | https://solarpanelswiss.ch/de-ch/wiki/guides/stromabrechnung-zev-rcp-software-schweiz | – | 2026-12-17 | NeoVac bietet ZEV-Module | E3 | Ratgeberseite |
| ZKB: 60 Jahre Stockwerkeigentum | https://www.zkb.ch/de/blog/immobilien/eine-60-jaehrige-erfolgsgeschichte.html | – | 2026-12-17 | Anzahl STWE unbekannt, ZH jede 5. Wohnung | E3 | – |
| BWO Kastentext 04-2018 | https://www.bwo.admin.ch/dam/de/sd-web/FmiOtdjxC9tw/Kastentext_04-2018.pdf | 2018 | 2026-12-17 | Anteil Privater an Mietwohnungen 57 % → 49 % (2000–2017) | E3 | – |
| SRF: Ein Drittel der Wohnungen gehört Institutionellen | https://www.srf.ch/news/schweiz/bfs-wohnungsstatistik-ein-drittel-der-wohnungen-gehoert-institutionellen-anlegern | – | 2026-12-17 | 47 % Private (2021) | E3 | – |
| opendata.swiss Eigentümertyp der Mietwohnungen | https://opendata.swiss/en/dataset/eigentumertyp-der-mietwohnungen4 | 03/2026 | 2026-12-17 | neuester Datensatz | E3 | Zahlen nicht ausgelesen |
| Fribourg Wohnungsstatistik | https://www.fr.ch/de/vwbd/sda/statistiken-nach-themen/wohnungen | – | 2026-12-17 | Anteil Stockwerkeigentümer 11.5 % (Bezugsjahr unklar) | E3 | widersprüchlich |
| forms-legal STWE-Verwaltervertrag | https://forms-legal.com/de/switzerland/real-estate/purchase-sale/stockwerkeigentum-verwaltervertrag-schweiz | – | 2026-12-17 | CHF 200–350/Einheit/Jahr | E3 | Vorlagenanbieter |
| Beobachter: Stockwerkeigentum verwalten | https://www.beobachter.ch/wohnen/eigentum/stockwerkeigentum-umsichtig-schalten-und-verwalten | – | 2026-12-17 | CHF 350–500/Whg/Jahr + ca. 2'500 Grundhonorar | E3 | – |
| Fairwalter Blog Hausverwaltungskosten | https://blog.fairwalter.com/de-ch/hausverwaltungskosten-schweiz | – | 2026-12-17 | SVIT-Richtwert STWE CHF 40–95/Whg/Mt | E3 | Wettbewerber |
| hackceleration WEG-Verwalter-Software 2026 | https://hackceleration.com/de/labs/vergleich/weg-verwalter-software | 2026 | 2026-12-17 | Fairwalter-Pakete CHF 29/99/299/699 | E3 | Drittquelle |
| EinfachSTWEG | https://einfachstweg.ch/ | – | 2026-12-17 | ab CHF 30/Mt | E3 | – |
| OwnerHub | https://ownerhub.ch/ | – | 2026-12-17 | CHF 39/79/199 pro Mt | E3 | – |
| Kring STWEG | https://kring.ch/steg | – | 2026-12-17 | CHF 11 → 9/Mt | E3 | – |
| LIMMOBI | https://limmobi.ch/de/ | – | 2026-12-17 | CHF 9–44/Mt | E3 | – |
| dxImmo | https://dximmo.ch/ | – | 2026-12-17 | CHF 99/Mt + 25 | E3 | – |
| BDO: Erneuerungen beim Stockwerkeigentum | https://www.bdo.ch/de-ch/publikationen/erneuerungen-beim-stockwerkeigentum | – | 2026-12-17 | >50 % mit zu wenig Geld im Erneuerungsfonds | E3 | – |
| Mietpult | https://mietpult.ch/ | – | 2026-12-17 | CHF 29 einmalig, CHF 59/99/179 pro Jahr | E3 | – |
| Valtis Preise | https://valtis.ch/preise/ | – | 2026-12-17 | CHF 39/Mt + Tasks CHF 79–399 | E3 | – |
| comparis Mietnebenkosten | https://comparis.ch/immobilien/mietrecht/mietnebenkosten | – | 2026-12-17 | Nebenkosten 3.5-Zi-Whg CHF 200–320/Mt | E3 | – |

---

## 6. Skeptisches Urteil pro Nische

### (1) ZEV/vZEV/LEG-Abrechnung: **eher NEIN als Hauptgeschäft. Höchstens als Lern- oder Nebennische (FURTHER RESEARCH REQUIRED → tendenziell NO GO)**
- **Der Markt ist bereits voll besetzt:** Mindestens 24 LEG-Anbieter (Celium), dazu Messkonzerne (Techem, ista, NeoVac), Hardware-Software-Anbieter (smart-me, ABB) und die **Netzbetreiber selbst** (EKZ, WWZ, ewl, Wetzikon, Groupe E).
- **Die Preise sind schon niedrig:** Software CHF 27–78 pro Einheit und Jahr. Bei 1'000 Einheiten wären das nur CHF 27–78k Umsatz pro Jahr. Für CHF 10k Monatsumsatz bräuchte man ca. **1'500–4'500 abgerechnete Einheiten**.
- **Die Wertschöpfung ist klein:** Die LEG-Ersparnis beträgt ca. 2–4.5 Rp./kWh, also grob CHF 20–70 pro Haushalt und Jahr (Annahme). Davon muss die Abrechnung bezahlt werden. Bei EKZ kostet sie 1.5 Rp./kWh, also bereits ca. ein Drittel bis die Hälfte der Ersparnis.
- **Regulierungs- und Haftungsrisiko:** Die Preisobergrenze im Mietverhältnis (Art. 16 EnV) hängt am externen Standardprodukt. Fehler in der Abrechnung führen zu Rückforderungen von Mietern. Dazu kommen MWST-Fragen (ESTV-Publikation), Datenschutz bei Lastgangdaten und die laufende Revision (EVS-Ausschluss, «Vereinfachung» von Art. 16 EnV). Die Regeln ändern sich jährlich, und die Wartungslast ist für zwei Personen mit Vollzeitjob hoch.
- **Vorteil für Netzbetreiber:** Sie besitzen die Smart-Meter-Daten bei vZEV und LEG. Ein Drittanbieter ist auf ihre Schnittstellen und VSE-Prozesse angewiesen.
- **Mögliche kleine Lücke:** Beratung, Gründung und Betrieb von ZEV in Bestands-MFH kleiner Eigentümer (Kombination mit dem Automatiker-Know-how). Das wäre lokal begrenzt, eher Dienstleistung als skalierbares Unternehmen, und kaum ein Exit-Asset.

### (2) STWEG-Selbstverwaltungssoftware: **NO GO als Software. Bestenfalls PIVOT zu einem Service**
- Es gibt bereits **mindestens 6 Schweizer Anbieter** zu CHF 9–39/Mt (Kring, LIMMOBI, EinfachSTWEG, OwnerHub, Fairwalter Light, dxImmo). Ein Neueinsteiger hätte keinen Preis- und keinen Funktionsvorsprung.
- Zahlungsbereitschaft: Eine selbstverwaltete STWEG zahlt CHF 100–500 pro Jahr für Software. Ein professioneller Verwalter verdient dagegen CHF 200–500 pro Einheit und Jahr (oder mehr) **plus** Grundhonorar. **Das Geld liegt im Verwaltungsmandat, nicht in der Software.**
- Eine Datenlücke ist zugleich ein Risiko: Die Zahl der STWEG und der Anteil selbstverwalteter Gemeinschaften sind amtlich unbekannt.
- Möglicher Pivot: eine **KI-gestützte Klein-STWEG-Verwaltung als Service** (Mandate für 4–12 Einheiten, die grosse Verwalter ungern nehmen). Das erfordert Haftung (Verwaltervollmacht, Fondsgelder, Berufshaftpflicht), Präsenz an Versammlungen und Sachkenntnis. Der Service-Umsatz pro Mandat ist hoch, die Skalierung aber personengebunden. Diese Variante sollte in einer Folgerunde mit Honorar-Primärquellen (SVIT, HEV) geprüft werden.

### (3) Nebenkosten-/Heizkostenabrechnung für Privatvermieter: **NO GO für Software und für Messdienst. CONDITIONAL höchstens als regionaler Service**
- Software: **Mietpult** (CHF 29 einmalig, CHF 59–179/Jahr) und **Valtis** (CHF 39/Mt + CHF 79–399 pro Fall) decken die Nische schon günstig und nach CH-Mietrecht ab. Kostenlose Rechner (Valtis) und Deutschland-Tools drücken den Preis zusätzlich.
- Heizkosten: geräte-, eich- und logistikintensiv, mit Oligopol-Tendenz (ista, Techem, NeoVac). Mit <5k CHF Kapital und ohne Vollzeit ist das nicht realistisch.
- Positiv: Die Zielgruppe ist gross. Privatpersonen besitzen 47 % der Mietwohnungen (ca. 1 Mio. Wohnungen, eigene Schätzung). Aber ein Vermieter mit 3–10 Wohnungen zahlt erfahrungsgemäss wenig (Preisanker Mietpult: CHF 59–99 pro Jahr). Für CHF 10k Monatsumsatz bräuchte man bei Software rund **1'200–2'000 zahlende Vermieter**. Mit einem Service à ca. CHF 150–300 pro Abrechnung (Annahme, Valtis-Band) wären es ca. 400–800 Abrechnungen pro Jahr. Das ist mit Vollzeitjobs kaum leistbar.

### Gesamtbild
Alle drei Nischen sind **reale, aber bereits bediente und preislich gedrückte Märkte**. Die Netzbetreiber (bei ZEV/LEG) und die etablierten Messdienste haben strukturelle Vorteile durch Daten, Bündelung und Vertrauen. Ein Vorsprung allein durch KI ist kein Burggraben. **Das grösste Risiko ist nicht, dass «die Utilities es gratis anbieten». Es ist, dass sie es billig und gebündelt anbieten** (EKZ 1.5 Rp./kWh, Netzbetreiber CHF 8–16 pro Zähler und Monat inkl. Messung), dass die Regeln jährlich ändern und dass Abrechnungsfehler zu Haftungsfällen führen (Mietrecht, Art. 16 EnV, MWST).

### Offene Punkte für eine Folgerunde (mit freigegebenem Fetch)
1. Wortlaut von Art. 14–18 EnV und Art. 19e–19h StromVV auf fedlex (Preisobergrenze, Mindestproduktion LEG).
2. Anzahl ZEV, vZEV und LEG (ElCom, VSE, Swissolar).
3. Honorar-Richtwerte von SVIT und HEV für STWEG-Mandate (Primärquelle).
4. BFS-Tabelle je-d-09.03.03.50 (Eigentümertyp, absolute Zahlen).
