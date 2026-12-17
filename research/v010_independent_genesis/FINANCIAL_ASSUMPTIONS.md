# FINANCIAL ASSUMPTIONS – V010

Alle Modellparameter stehen in `models/candidates.py`, die Logik in `models/finmodel.py` (Tests: `models/test_finmodel.py`, 6/6 bestanden). **Jeder Parameter ist eine Annahme (A).** Wo eine Annahme an einen recherchierten Preis angelehnt ist, steht die Quelle dabei (alle E3).

## Globale Annahmen
| Parameter | Wert | Begründung |
|---|---|---|
| Gründer-Zeitbudget | 20 h/Woche gemeinsam (Varianten 10/30) | Auftrag |
| Opportunitätskosten Gründerzeit | CHF 60/h | A: grob Bruttolohn + Sozialabgaben eines jungen EFZ-Berufsmanns, nicht verifiziert |
| Personal-Vollkosten | CHF 9'000/FTE/Mt, 150 produktive h | A: CH-Lohn ~CHF 85–95k + Sozialabgaben |
| Gewinnsteuer | 15 % effektiv | R_E: Zug 11,85 %, Luzern 11,66 %, Zürich 19,61 %, Bern 20,54 % (KPMG/PwC, E3) |
| Zahlungsausfall | 1 % | A |
| Startkapital Gründung GmbH | **nicht enthalten** | CHF 20'000 Mindestkapital + ~2–5k Kosten (R_E) → zu Beginn nicht vorgesehen, Start als Einzelfirma/einfache Gesellschaft mit Vertrag |

## Kandidatenparameter (Basisszenario C)
| ID | Einmalgebühr | ARPA/Mt | Neukunden/Mt J1 | Churn/Mt | Onboarding h | Betreuung h/Kd/Mt | Vertrieb h/Kd | Preisanker (Quelle) |
|---|---|---|---|---|---|---|---|---|
| I054 ETIM-Service | 3'000 | 250 | 0,5 | 2 % | 30 | 2,0 | 15 | ITEK Check-up 200 € pauschal, Vollklassifizierung auf Offerte (R_I) – **kein Artikelpreis öffentlich** |
| I239 MVO-Portal | 500 | 99 | 1,0 | 0,8 % | 4 | 0,3 | 6 | CDP-Preise nur „auf Anfrage“ (R_I); CHF 99 bewusst unter Enterprise, über DIY |
| I237 Verwaltung | 0 | 575 | 0,25 | 0,8 % | 25 | 6,0 | 25 | 4–5 % Mietertrag (UBS), STWEG CHF 350–500/Einheit + ~2'500 Grundgebühr (Beobachter) → ~CHF 860/Einheit/J × 8 (R_H) |
| I040 Building Intelligence | 900 | 30 | 1,5 | 3 % | 10 | 0,3 | 8 | Pilot 490 CHF (V007, nicht validiert) |
| I049 Maintenance | 300 | 79 | 1,0 | 2 % | 6 | 0,5 | 6 | CMMS USD 20–75/User, Balu CHF 75–350/Mt (R_B) |
| I023 Teilehandel | 0 | 150 (Rohertrag/aktiver Käufer) | 2,0 | 5 % | 1 | 1,5 | 2 | keine Margendaten gefunden (R_D) |
| I141 Jobportal | 0 | 25 | 4,0 | 6 % | 0,5 | 0,2 | 1 | Inserate CHF 250–420 regional (R_G) |
| übrige | siehe `models/candidates.py` | | | | | | | |

## Bekannte Schwächen des Modells
1. **Neukundenraten sind der grösste Unsicherheitsfaktor** und durch nichts gemessen. Es gibt null Kundengespräche.
2. Stationäre Profitziel-Rechnung (`scaling_requirements.csv`) ignoriert Einmalgebühren. Für Projektgeschäfte (I040, I020) unterschätzt sie den Umsatz, deshalb dort „nicht erreichbar“.
3. Bei Zeitüberschreitung stellt das Modell Personal ein, statt das Wachstum zu bremsen (siehe STRESS_TESTS.md).
4. Keine Saisonalität, keine Zahlungsfristen (Working Capital), keine Preisinflation.
5. Gründerlöhne werden nicht ausbezahlt. *Überschuss vor Gründerlöhnen* ≠ persönliches Einkommen (AHV ~10 %, Einkommenssteuer, Reinvestition gehen noch ab).

## Begriffe (nie verwechseln)
1. **Umsatz**: Rechnungsbetrag. 2. **Überschuss vor Gründerlöhnen**: Umsatz − variable − fixe − Personalkosten. 3. **Wirtschaftlicher Gewinn**: Überschuss − Gründerzeit × CHF 60. 4. **Gewinn nach Unternehmenssteuern**: Überschuss − 15 %. 5. **Ausschüttbarer Cashflow**: nach Steuern, Reinvestitionen und Reserven, im Modell nicht separat. 6. **Persönliches Einkommen**: nach AHV und Einkommenssteuer der Gründer, im Modell nicht berechnet.

## Kernergebnis (Basisszenario C, 20 h/Woche)
| ID | Umsatz/Mt M36 | Überschuss/Mt M36 | Überschuss/Mt M60 | wirtsch. Gewinn M60 | Personal M60 |
|---|---|---|---|---|---|
| I054 | 7'884 | 7'112 | 6'423 | 1'227 | 1,0 FTE |
| I239 | 6'781 | 5'457 | 11'879 | 6'683 | 0,5 FTE |
| I237 | 7'326 | 1'780 | 3'809 | −1'387 | 1,5 FTE |
| I040 | 3'693 | 3'144 | 1'169 | −4'027 | 0,5 FTE |

**Lesart:** Selbst im Basisszenario erreicht kein Kandidat innert 5 Jahren nebenberuflich einen Überschuss, der zwei Vollzeitlöhne ersetzt (grob CHF 15–18k/Mt inkl. Sozialabgaben, A). Das Ziel „Jobs ersetzen“ erfordert Szenario D/E **und** einen Wechsel auf Vollzeit.
