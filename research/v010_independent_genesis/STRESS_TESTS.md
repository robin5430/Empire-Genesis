# STRESS TESTS & NEGATIVSZENARIEN – V010

Quelle: `models/finmodel.py`, `models/candidates.py`, Ergebnisse vollständig in `FINANCIAL_MODELS.csv`. **Alle Zahlen sind Szenariorechnungen auf Annahmen (A), keine Prognosen.**
Kennzahlen: *Überschuss* = Monatsüberschuss vor Gründerlöhnen; *wirtsch. Gewinn* = nach Gründerzeit à CHF 60/h; *kum.* = kumulierter Cashflow nach Steuern über 60 Monate inkl. Startkosten.

**Modell-Eigenheit:** Übersteigt der Zeitbedarf das Gründerbudget, stellt das Modell Personal ein (50-%-Schritte à CHF 9'000/FTE/Mt). In der Realität würde stattdessen das Wachstum gebremst. Negative Werte in Zeitstress-Fällen bedeuten deshalb: **Das Modell ist arbeitsintensiv und trägt kein Personal.**

## I054 – ETIM/BMEcat-Produktdatenservice (KI-gestützt) – Industrial Data

| Fall | Payback-Monat | Kunden M36 | Umsatz/Mt M36 | Überschuss/Mt M36 | Überschuss/Mt M60 | wirtsch. Gewinn M60 | FTE M60 | kum. 60 Mt |
|---|---|---|---|---|---|---|---|---|
| Szenario: A_Scheitern | nie | 0.0 | 0 | -200 | -200 | -200 | 0 | -13,000 |
| Szenario: B_Schwach | 5 | 6.1 | 2,042 | 1,666 | 3,679 | -511 | 0 | 84,642 |
| Szenario: C_Basis | 1 | 19.8 | 7,884 | 7,112 | 6,423 | 1,227 | 1.0 | 244,309 |
| Szenario: D_Erfolg | 1 | 46.7 | 18,667 | 8,113 | 16,541 | 11,345 | 3.5 | 406,290 |
| Szenario: E_Aussergewoehnlich | 1 | 108.5 | 49,827 | 19,383 | 75,613 | 70,417 | 12.5 | 1,246,634 |
| Stresstest: Basis | 1 | 19.8 | 7,884 | 7,112 | 6,423 | 1,227 | 1.0 | 244,309 |
| Stresstest: Entwicklung+50% | 2 | 19.8 | 7,884 | 2,612 | 6,423 | 1,227 | 1.0 | 186,434 |
| Stresstest: Zeitaufwand+50% | 1 | 19.8 | 7,884 | 2,612 | 1,923 | -3,273 | 1.5 | 114,259 |
| Stresstest: Preis-30% | 2 | 19.8 | 5,519 | 4,770 | 1,412 | -3,784 | 1.0 | 124,768 |
| Stresstest: CAC x2 | 1 | 19.8 | 7,884 | 2,514 | 6,231 | 1,035 | 1.0 | 181,352 |
| Stresstest: Churn x2 | 1 | 15.5 | 6,805 | 6,129 | 8,216 | 3,020 | 0.5 | 223,682 |
| Stresstest: API/Hosting x3 | 1 | 19.8 | 7,884 | 6,321 | 4,646 | -550 | 1.0 | 206,705 |
| Stresstest: Gruenderausfall (10h/Woche) | 1 | 19.8 | 7,884 | 2,612 | 6,423 | 3,825 | 1.0 | 120,736 |
| Stresstest: Kombi: Preis-30% & CAC x2 & Zeit+50% | 2 | 19.8 | 5,519 | 172 | -3,280 | -8,476 | 1.5 | -83,605 |
| Zeitbudget: 10h/Woche | 1 | 19.8 | 7,884 | 2,612 | 6,423 | 3,825 | 1.0 | 120,736 |
| Zeitbudget: 20h/Woche | 1 | 19.8 | 7,884 | 7,112 | 6,423 | 1,227 | 1.0 | 244,309 |
| Zeitbudget: 30h/Woche | 1 | 19.8 | 7,884 | 7,112 | 10,923 | 3,129 | 0.5 | 316,984 |

**Bruchpunkte (ab wann kumulierter Cash nach 60 Monaten negativ wird):**
- Preisfaktor: <0.05x des Basispreises (wiederkehrend; Einmalgebühr unverändert)
- Neukundenrate: <0.05x der Basisannahme
- Betreuungsstunden je Kunde: 3.14x der Basisannahme
- Akquisekosten bar: 43.92x der Basisannahme

**Wirtschaftlicher Bruchpunkt (strenger): ab wann der wirtschaftliche Gewinn in Monat 60 nach Gründerzeit à CHF 60/h negativ wird**, d. h. die Gründer verdienen weniger als im Angestelltenjob:
- Preisfaktor: 0.89x · Neukundenrate: <0.05x · Betreuungsstunden: 1.69x

*Lesehilfe: Kumulierter Cash wird selten negativ, weil die Gründerarbeit im Cash nicht als Kosten erscheint. Der eigentliche Verlust im Scheiternsfall ist die Zeit (bis zu ~5'000 h über 5 Jahre bei 20 h/Woche).*

## I239 – MVO-Portal digitale Betriebsanleitungen (10-J-Hosting)

| Fall | Payback-Monat | Kunden M36 | Umsatz/Mt M36 | Überschuss/Mt M36 | Überschuss/Mt M60 | wirtsch. Gewinn M60 | FTE M60 | kum. 60 Mt |
|---|---|---|---|---|---|---|---|---|
| Szenario: A_Scheitern | nie | 0.0 | 0 | -300 | -300 | -300 | 0 | -20,000 |
| Szenario: B_Schwach | 24 | 18.5 | 1,820 | 1,175 | 3,919 | 1,097 | 0 | 60,982 |
| Szenario: C_Basis | 7 | 55.6 | 6,781 | 5,457 | 11,879 | 6,683 | 0.5 | 244,565 |
| Szenario: D_Erfolg | 4 | 125.3 | 15,447 | 8,272 | 30,230 | 25,034 | 2.0 | 488,655 |
| Szenario: E_Aussergewoehnlich | 3 | 283.9 | 41,252 | 26,258 | 116,785 | 111,589 | 8.0 | 1,512,958 |
| Stresstest: Basis | 7 | 55.6 | 6,781 | 5,457 | 11,879 | 6,683 | 0.5 | 244,565 |
| Stresstest: Entwicklung+50% | 9 | 55.6 | 6,781 | 5,457 | 11,879 | 6,683 | 0.5 | 243,565 |
| Stresstest: Zeitaufwand+50% | 7 | 55.6 | 6,781 | 5,457 | 7,379 | 2,183 | 1.0 | 179,540 |
| Stresstest: Preis-30% | 12 | 55.6 | 4,747 | 3,443 | 6,089 | 893 | 0.5 | 135,604 |
| Stresstest: CAC x2 | 10 | 55.6 | 6,781 | 4,945 | 10,568 | 5,372 | 0.5 | 181,693 |
| Stresstest: Churn x2 | 7 | 50.1 | 6,242 | 4,967 | 10,026 | 4,830 | 0.5 | 217,583 |
| Stresstest: API/Hosting x3 | 8 | 55.6 | 6,781 | 4,568 | 9,258 | 4,062 | 0.5 | 198,314 |
| Stresstest: Gruenderausfall (10h/Woche) | 7 | 55.6 | 6,781 | 5,457 | 11,879 | 9,281 | 0.5 | 198,665 |
| Stresstest: Kombi: Preis-30% & CAC x2 & Zeit+50% | 17 | 55.6 | 4,747 | 2,931 | 278 | -4,918 | 1.0 | 7,822 |
| Zeitbudget: 10h/Woche | 7 | 55.6 | 6,781 | 5,457 | 11,879 | 9,281 | 0.5 | 198,665 |
| Zeitbudget: 20h/Woche | 7 | 55.6 | 6,781 | 5,457 | 11,879 | 6,683 | 0.5 | 244,565 |
| Zeitbudget: 30h/Woche | 7 | 55.6 | 6,781 | 5,457 | 16,379 | 9,498 | 0 | 290,465 |

**Bruchpunkte (ab wann kumulierter Cash nach 60 Monaten negativ wird):**
- Preisfaktor: 0.15x des Basispreises (wiederkehrend; Einmalgebühr unverändert)
- Neukundenrate: 0.06x der Basisannahme
- Betreuungsstunden je Kunde: 6.08x der Basisannahme
- Akquisekosten bar: 8.45x der Basisannahme

**Wirtschaftlicher Bruchpunkt (strenger): ab wann der wirtschaftliche Gewinn in Monat 60 nach Gründerzeit à CHF 60/h negativ wird**, d. h. die Gründer verdienen weniger als im Angestelltenjob:
- Preisfaktor: 0.58x · Neukundenrate: <0.05x · Betreuungsstunden: 3.48x

*Lesehilfe: Kumulierter Cash wird selten negativ, weil die Gründerarbeit im Cash nicht als Kosten erscheint. Der eigentliche Verlust im Scheiternsfall ist die Zeit (bis zu ~5'000 h über 5 Jahre bei 20 h/Woche).*

## I237 – Boutique-Liegenschaftsverwaltung kleine MFH/STWEG

| Fall | Payback-Monat | Kunden M36 | Umsatz/Mt M36 | Überschuss/Mt M36 | Überschuss/Mt M60 | wirtsch. Gewinn M60 | FTE M60 | kum. 60 Mt |
|---|---|---|---|---|---|---|---|---|
| Szenario: A_Scheitern | nie | 0.0 | 0 | -350 | -350 | -350 | 0 | -22,500 |
| Szenario: B_Schwach | 24 | 4.2 | 1,943 | 1,366 | -364 | -5,560 | 0.5 | 17,435 |
| Szenario: C_Basis | 9 | 12.7 | 7,326 | 1,780 | 3,809 | -1,387 | 1.5 | 119,411 |
| Szenario: D_Erfolg | 6 | 28.6 | 16,447 | 1,021 | 4,922 | -274 | 5.0 | 93,991 |
| Szenario: E_Aussergewoehnlich | 4 | 64.4 | 44,468 | 8,934 | 41,473 | 36,277 | 17.0 | 443,590 |
| Stresstest: Basis | 9 | 12.7 | 7,326 | 1,780 | 3,809 | -1,387 | 1.5 | 119,411 |
| Stresstest: Entwicklung+50% | 10 | 12.7 | 7,326 | 1,780 | 3,809 | -1,387 | 1.5 | 88,025 |
| Stresstest: Zeitaufwand+50% | 9 | 12.7 | 7,326 | 1,780 | -5,191 | -10,387 | 2.5 | -39,893 |
| Stresstest: Preis-30% | 12 | 12.7 | 5,128 | -395 | -1,971 | -7,167 | 1.5 | 6,476 |
| Stresstest: CAC x2 | 10 | 12.7 | 7,326 | 1,668 | 3,556 | -1,640 | 1.5 | 50,347 |
| Stresstest: Churn x2 | 9 | 11.5 | 6,585 | 1,099 | 1,427 | -3,769 | 1.5 | 113,751 |
| Stresstest: API/Hosting x3 | 10 | 12.7 | 7,326 | 761 | 1,101 | -4,095 | 1.5 | 68,161 |
| Stresstest: Gruenderausfall (10h/Woche) | 9 | 12.7 | 7,326 | 1,780 | 3,809 | 1,211 | 1.5 | -4,332 |
| Stresstest: Kombi: Preis-30% & CAC x2 & Zeit+50% | 13 | 12.7 | 5,128 | -5,008 | -11,224 | -16,420 | 2.5 | -265,970 |
| Zeitbudget: 10h/Woche | 9 | 12.7 | 7,326 | 1,780 | 3,809 | 1,211 | 1.5 | -4,332 |
| Zeitbudget: 20h/Woche | 9 | 12.7 | 7,326 | 1,780 | 3,809 | -1,387 | 1.5 | 119,411 |
| Zeitbudget: 30h/Woche | 9 | 12.7 | 7,326 | 6,280 | 8,309 | 515 | 1.0 | 188,261 |

**Bruchpunkte (ab wann kumulierter Cash nach 60 Monaten negativ wird):**
- Preisfaktor: 0.68x des Basispreises (wiederkehrend; Einmalgebühr unverändert)
- Neukundenrate: 0.06x der Basisannahme
- Betreuungsstunden je Kunde: 1.52x der Basisannahme
- Akquisekosten bar: 18.13x der Basisannahme

**Wirtschaftlicher Bruchpunkt (strenger): ab wann der wirtschaftliche Gewinn in Monat 60 nach Gründerzeit à CHF 60/h negativ wird**, d. h. die Gründer verdienen weniger als im Angestelltenjob:
- Preisfaktor: 1.07x · Neukundenrate: 1.33x · Betreuungsstunden: 0.85x

*Lesehilfe: Kumulierter Cash wird selten negativ, weil die Gründerarbeit im Cash nicht als Kosten erscheint. Der eigentliche Verlust im Scheiternsfall ist die Zeit (bis zu ~5'000 h über 5 Jahre bei 20 h/Woche).*

## I040 – Building Intelligence – Revisionsunterlagen-Service

| Fall | Payback-Monat | Kunden M36 | Umsatz/Mt M36 | Überschuss/Mt M36 | Überschuss/Mt M60 | wirtsch. Gewinn M60 | FTE M60 | kum. 60 Mt |
|---|---|---|---|---|---|---|---|---|
| Szenario: A_Scheitern | nie | 0.0 | 0 | -150 | -150 | -150 | 0 | -9,800 |
| Szenario: B_Schwach | 5 | 13.7 | 968 | 695 | 1,312 | -981 | 0 | 35,392 |
| Szenario: C_Basis | 1 | 47.0 | 3,693 | 3,144 | 1,169 | -4,027 | 0.5 | 115,031 |
| Szenario: D_Erfolg | 1 | 115.5 | 8,896 | 3,277 | 323 | -4,873 | 2.0 | 101,627 |
| Szenario: E_Aussergewoehnlich | 1 | 275.0 | 23,315 | 2,811 | 4,131 | -1,065 | 7.5 | 55,051 |
| Stresstest: Basis | 1 | 47.0 | 3,693 | 3,144 | 1,169 | -4,027 | 0.5 | 115,031 |
| Stresstest: Entwicklung+50% | 2 | 47.0 | 3,693 | 3,144 | 1,169 | -4,027 | 0.5 | 67,930 |
| Stresstest: Zeitaufwand+50% | 1 | 47.0 | 3,693 | -1,356 | 1,169 | -4,027 | 0.5 | 44,093 |
| Stresstest: Preis-30% | 2 | 47.0 | 2,585 | 2,047 | -776 | -5,972 | 0.5 | 57,240 |
| Stresstest: CAC x2 | 2 | 47.0 | 3,693 | 2,764 | 526 | -4,670 | 0.5 | 46,686 |
| Stresstest: Churn x2 | 1 | 33.2 | 3,278 | 2,802 | 401 | -4,795 | 0.5 | 99,679 |
| Stresstest: API/Hosting x3 | 1 | 47.0 | 3,693 | 2,674 | 272 | -4,924 | 0.5 | 93,558 |
| Stresstest: Gruenderausfall (10h/Woche) | 1 | 47.0 | 3,693 | -1,356 | 1,169 | -1,429 | 0.5 | 7,173 |
| Stresstest: Kombi: Preis-30% & CAC x2 & Zeit+50% | 2 | 47.0 | 2,585 | -2,833 | -5,918 | -11,114 | 1.0 | -150,318 |
| Zeitbudget: 10h/Woche | 1 | 47.0 | 3,693 | -1,356 | 1,169 | -1,429 | 0.5 | 7,173 |
| Zeitbudget: 20h/Woche | 1 | 47.0 | 3,693 | 3,144 | 1,169 | -4,027 | 0.5 | 115,031 |
| Zeitbudget: 30h/Woche | 1 | 47.0 | 3,693 | 3,144 | 5,669 | -573 | 0 | 160,931 |

**Bruchpunkte (ab wann kumulierter Cash nach 60 Monaten negativ wird):**
- Preisfaktor: <0.05x des Basispreises (wiederkehrend; Einmalgebühr unverändert)
- Neukundenrate: 0.05x der Basisannahme
- Betreuungsstunden je Kunde: 3.72x der Basisannahme
- Akquisekosten bar: 16.98x der Basisannahme

**Wirtschaftlicher Bruchpunkt (strenger): ab wann der wirtschaftliche Gewinn in Monat 60 nach Gründerzeit à CHF 60/h negativ wird**, d. h. die Gründer verdienen weniger als im Angestelltenjob:
- Preisfaktor: 2.51x · Neukundenrate: 5.00x · Betreuungsstunden: 0.35x

*Lesehilfe: Kumulierter Cash wird selten negativ, weil die Gründerarbeit im Cash nicht als Kosten erscheint. Der eigentliche Verlust im Scheiternsfall ist die Zeit (bis zu ~5'000 h über 5 Jahre bei 20 h/Woche).*

## I049 – Maintenance Intelligence – Prüffristen/Wartungs-SaaS

| Fall | Payback-Monat | Kunden M36 | Umsatz/Mt M36 | Überschuss/Mt M36 | Überschuss/Mt M60 | wirtsch. Gewinn M60 | FTE M60 | kum. 60 Mt |
|---|---|---|---|---|---|---|---|---|
| Szenario: A_Scheitern | nie | 0.0 | 0 | -250 | -250 | -250 | 0 | -16,500 |
| Szenario: B_Schwach | 29 | 13.5 | 1,041 | 595 | 1,801 | -957 | 0 | 27,928 |
| Szenario: C_Basis | 9 | 43.5 | 4,113 | 3,267 | 4,033 | -1,163 | 0.5 | 117,203 |
| Szenario: D_Erfolg | 5 | 103.0 | 9,741 | 3,575 | 8,789 | 3,593 | 2.0 | 140,884 |
| Szenario: E_Aussergewoehnlich | 3 | 240.5 | 26,772 | 9,567 | 36,877 | 31,681 | 8.0 | 402,648 |
| Stresstest: Basis | 9 | 43.5 | 4,113 | 3,267 | 4,033 | -1,163 | 0.5 | 117,203 |
| Stresstest: Entwicklung+50% | 10 | 43.5 | 4,113 | 3,267 | 4,033 | -1,163 | 0.5 | 116,453 |
| Stresstest: Zeitaufwand+50% | 9 | 43.5 | 4,113 | 3,267 | -467 | -5,663 | 1.0 | 47,035 |
| Stresstest: Preis-30% | 14 | 43.5 | 2,879 | 2,045 | 1,005 | -4,191 | 0.5 | 54,361 |
| Stresstest: CAC x2 | 12 | 43.5 | 4,113 | 2,929 | 3,273 | -1,923 | 0.5 | 62,151 |
| Stresstest: Churn x2 | 9 | 34.3 | 3,386 | 2,593 | 1,992 | -3,204 | 0.5 | 83,461 |
| Stresstest: API/Hosting x3 | 10 | 43.5 | 4,113 | 2,832 | 2,935 | -2,261 | 0.5 | 95,676 |
| Stresstest: Gruenderausfall (10h/Woche) | 9 | 43.5 | 4,113 | -1,233 | 4,033 | 1,435 | 0.5 | 38,369 |
| Stresstest: Kombi: Preis-30% & CAC x2 & Zeit+50% | 19 | 43.5 | 2,879 | -2,792 | -4,254 | -9,450 | 1.0 | -100,409 |
| Zeitbudget: 10h/Woche | 9 | 43.5 | 4,113 | -1,233 | 4,033 | 1,435 | 0.5 | 38,369 |
| Zeitbudget: 20h/Woche | 9 | 43.5 | 4,113 | 3,267 | 4,033 | -1,163 | 0.5 | 117,203 |
| Zeitbudget: 30h/Woche | 9 | 43.5 | 4,113 | 3,267 | 8,533 | 1,594 | 0 | 163,103 |

**Bruchpunkte (ab wann kumulierter Cash nach 60 Monaten negativ wird):**
- Preisfaktor: 0.33x des Basispreises (wiederkehrend; Einmalgebühr unverändert)
- Neukundenrate: 0.08x der Basisannahme
- Betreuungsstunden je Kunde: 3.20x der Basisannahme
- Akquisekosten bar: 6.62x der Basisannahme

**Wirtschaftlicher Bruchpunkt (strenger): ab wann der wirtschaftliche Gewinn in Monat 60 nach Gründerzeit à CHF 60/h negativ wird**, d. h. die Gründer verdienen weniger als im Angestelltenjob:
- Preisfaktor: 1.14x · Neukundenrate: 0.14x · Betreuungsstunden: 0.47x

*Lesehilfe: Kumulierter Cash wird selten negativ, weil die Gründerarbeit im Cash nicht als Kosten erscheint. Der eigentliche Verlust im Scheiternsfall ist die Zeit (bis zu ~5'000 h über 5 Jahre bei 20 h/Woche).*

## I023 – Obsolete-Automationsteile-Handel (Marge je aktivem Käufer)

| Fall | Payback-Monat | Kunden M36 | Umsatz/Mt M36 | Überschuss/Mt M36 | Überschuss/Mt M60 | wirtsch. Gewinn M60 | FTE M60 | kum. 60 Mt |
|---|---|---|---|---|---|---|---|---|
| Szenario: A_Scheitern | nie | 0.0 | 0 | -200 | -200 | -200 | 0 | -15,000 |
| Szenario: B_Schwach | 15 | 13.4 | 1,602 | 1,351 | 2,489 | -995 | 0 | 58,287 |
| Szenario: C_Basis | 6 | 49.4 | 7,403 | 7,028 | 8,308 | 3,112 | 0.5 | 224,524 |
| Szenario: D_Erfolg | 4 | 130.1 | 19,511 | 9,875 | 18,596 | 13,400 | 3.0 | 398,232 |
| Szenario: E_Aussergewoehnlich | 3 | 327.0 | 58,858 | 25,973 | 89,859 | 84,663 | 12.5 | 1,488,265 |
| Stresstest: Basis | 6 | 49.4 | 7,403 | 7,028 | 8,308 | 3,112 | 0.5 | 224,524 |
| Stresstest: Entwicklung+50% | 7 | 49.4 | 7,403 | 7,028 | 8,308 | 3,112 | 0.5 | 223,024 |
| Stresstest: Zeitaufwand+50% | 6 | 49.4 | 7,403 | 2,528 | 3,808 | -1,388 | 1.0 | 113,599 |
| Stresstest: Preis-30% | 8 | 49.4 | 5,182 | 4,829 | 4,354 | -842 | 0.5 | 123,999 |
| Stresstest: CAC x2 | 8 | 49.4 | 7,403 | 1,953 | 2,837 | -2,359 | 1.0 | 177,814 |
| Stresstest: Churn x2 | 6 | 30.7 | 4,600 | 4,253 | 2,901 | -2,295 | 0.5 | 165,157 |
| Stresstest: API/Hosting x3 | 6 | 49.4 | 7,403 | 7,028 | 8,308 | 3,112 | 0.5 | 224,524 |
| Stresstest: Gruenderausfall (10h/Woche) | 6 | 49.4 | 7,403 | 2,528 | 3,808 | 1,210 | 1.0 | 97,711 |
| Stresstest: Kombi: Preis-30% & CAC x2 & Zeit+50% | 10 | 49.4 | 5,182 | -246 | -5,617 | -10,813 | 1.5 | -64,856 |
| Zeitbudget: 10h/Woche | 6 | 49.4 | 7,403 | 2,528 | 3,808 | 1,210 | 1.0 | 97,711 |
| Zeitbudget: 20h/Woche | 6 | 49.4 | 7,403 | 7,028 | 8,308 | 3,112 | 0.5 | 224,524 |
| Zeitbudget: 30h/Woche | 6 | 49.4 | 7,403 | 7,028 | 8,308 | 514 | 0.5 | 281,899 |

**Bruchpunkte (ab wann kumulierter Cash nach 60 Monaten negativ wird):**
- Preisfaktor: 0.34x des Basispreises (wiederkehrend; Einmalgebühr unverändert)
- Neukundenrate: <0.05x der Basisannahme
- Betreuungsstunden je Kunde: 2.11x der Basisannahme
- Akquisekosten bar: 40.73x der Basisannahme

**Wirtschaftlicher Bruchpunkt (strenger): ab wann der wirtschaftliche Gewinn in Monat 60 nach Gründerzeit à CHF 60/h negativ wird**, d. h. die Gründer verdienen weniger als im Angestelltenjob:
- Preisfaktor: 0.76x · Neukundenrate: <0.05x · Betreuungsstunden: 1.09x

*Lesehilfe: Kumulierter Cash wird selten negativ, weil die Gründerarbeit im Cash nicht als Kosten erscheint. Der eigentliche Verlust im Scheiternsfall ist die Zeit (bis zu ~5'000 h über 5 Jahre bei 20 h/Woche).*

## I141 – Jobportal Gebäudetechnik-Fachkräfte

| Fall | Payback-Monat | Kunden M36 | Umsatz/Mt M36 | Überschuss/Mt M36 | Überschuss/Mt M60 | wirtsch. Gewinn M60 | FTE M60 | kum. 60 Mt |
|---|---|---|---|---|---|---|---|---|
| Szenario: A_Scheitern | nie | 0.0 | 0 | -150 | -150 | -150 | 0 | -10,000 |
| Szenario: B_Schwach | 44 | 23.3 | 467 | 147 | 362 | -718 | 0 | 3,905 |
| Szenario: C_Basis | 12 | 88.6 | 2,214 | 1,548 | 2,879 | -26 | 0 | 65,700 |
| Szenario: D_Erfolg | 9 | 240.5 | 6,011 | 4,595 | 2,188 | -3,008 | 1.0 | 111,367 |
| Szenario: E_Aussergewoehnlich | 6 | 619.2 | 18,577 | 6,237 | 17,771 | 12,575 | 4.0 | 295,595 |
| Stresstest: Basis | 12 | 88.6 | 2,214 | 1,548 | 2,879 | -26 | 0 | 65,700 |
| Stresstest: Entwicklung+50% | 14 | 88.6 | 2,214 | 1,548 | 2,879 | -198 | 0 | 65,200 |
| Stresstest: Zeitaufwand+50% | 12 | 88.6 | 2,214 | 1,548 | 2,879 | -1,479 | 0 | 65,700 |
| Stresstest: Preis-30% | 19 | 88.6 | 1,550 | 890 | 1,717 | -1,187 | 0 | 35,437 |
| Stresstest: CAC x2 | 43 | 88.6 | 2,214 | 602 | 1,279 | -2,311 | 0 | 13,218 |
| Stresstest: Churn x2 | 16 | 52.7 | 1,318 | 697 | 1,290 | -812 | 0 | 28,874 |
| Stresstest: API/Hosting x3 | 14 | 88.6 | 2,214 | 1,371 | 2,566 | -339 | 0 | 57,554 |
| Stresstest: Gruenderausfall (10h/Woche) | 12 | 88.6 | 2,214 | 1,548 | -1,621 | -4,219 | 0.5 | 24,603 |
| Stresstest: Kombi: Preis-30% & CAC x2 & Zeit+50% | nie | 88.6 | 1,550 | -56 | -4,382 | -9,578 | 0.5 | -41,213 |
| Zeitbudget: 10h/Woche | 12 | 88.6 | 2,214 | 1,548 | -1,621 | -4,219 | 0.5 | 24,603 |
| Zeitbudget: 20h/Woche | 12 | 88.6 | 2,214 | 1,548 | 2,879 | -26 | 0 | 65,700 |
| Zeitbudget: 30h/Woche | 12 | 88.6 | 2,214 | 1,548 | 2,879 | -26 | 0 | 65,700 |

**Bruchpunkte (ab wann kumulierter Cash nach 60 Monaten negativ wird):**
- Preisfaktor: 0.35x des Basispreises (wiederkehrend; Einmalgebühr unverändert)
- Neukundenrate: 0.12x der Basisannahme
- Betreuungsstunden je Kunde: 3.24x der Basisannahme
- Akquisekosten bar: 3.91x der Basisannahme

**Wirtschaftlicher Bruchpunkt (strenger): ab wann der wirtschaftliche Gewinn in Monat 60 nach Gründerzeit à CHF 60/h negativ wird**, d. h. die Gründer verdienen weniger als im Angestelltenjob:
- Preisfaktor: 1.01x · Neukundenrate: 4.74x · Betreuungsstunden: 0.99x

*Lesehilfe: Kumulierter Cash wird selten negativ, weil die Gründerarbeit im Cash nicht als Kosten erscheint. Der eigentliche Verlust im Scheiternsfall ist die Zeit (bis zu ~5'000 h über 5 Jahre bei 20 h/Woche).*

## Qualitative Stresstests (nicht modellierbar)

| Risiko | I054 ETIM-Service | I239 MVO-Portal | I237 Verwaltung |
|---|---|---|---|
| Verlust grösster Kunde | hoch: früh 1–3 Projektkunden = >50 % Umsatz | mittel: viele kleine Abos | mittel: 1 Mandat = 5–10 % |
| Neue Konkurrenz | ITEK & Co. haben bereits KI-ETIM | Enterprise-CDPs könnten KMU-Tarif lancieren | Bewy (ZH) existiert bereits |
| Preisverfall durch KI | **sehr hoch**: Kernleistung wird automatisierbar | mittel: Hosting/Compliance bleibt | mittel: Druck auf Honorare |
| API-Kosten ×3 | gering (Batch, wenige CHF/Projekt) | gering | gering |
| Regulatorik | ETIM-Versionen → Folgeaufträge (positiv) | CH-MaschV-Revision offen; digitale BA nur optional | Mietrecht/Haftung, Ticino-Bewilligung |
| Plattformabhängigkeit | ETIM-Standard, Händlerportale | Hosting-Anbieter, 10-J-Pflicht = Kontinuitätsrisiko | Banken, ERP-Software |
| Wirtschaftskrise | Hersteller sparen an Daten | Maschinenbau zyklisch | robust (Mieten laufen) |
| Ausfall eines Gründers | Kapazität halbiert, Projekte verspätet | Abo-Betrieb läuft weiter | **kritisch**: Mandanten erwarten Erreichbarkeit |

