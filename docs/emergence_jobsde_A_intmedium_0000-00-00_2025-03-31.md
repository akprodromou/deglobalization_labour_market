# Cluster series: jobsde, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

11,894 postings after 2,041 duplicates; 71 clusters plus noise; 0 postings without a label. Noise holds 27.6% of the postings.

Threshold: 100 weighted postings a quarter (adjusted to all calendar days of the quarter) and, as a share version, 0.10% of the quarter. Eligible = crosses the threshold and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 47 of 71.

## Coverage per quarter

| quarter | sampled days | calendar days | weighted postings (sampled days) | usable |
|---|---|---|---|---|
| 2024-Q3 | 47 | 51 | 9,059 | yes |
| 2024-Q4 | 91 | 92 | 18,520 | yes |
| 2025-Q1 | 76 | 76 | 5,953 | yes |

## Occupation Emergence Rate

| quarter | at or above threshold | newly crossing | at or above share threshold | newly crossing (share) | clearly above (interval C) | clearly new (below the line in every earlier quarter) | returning after a dip | clearly below now, clearly above earlier |
|---|---|---|---|---|---|---|---|---|
| 2024-Q3 | 22 | 0 | 49 | 0 | 11 | 0 | 0 | 0 |
| 2024-Q4 | 45 | 0 | 69 | 0 | 13 | 0 | 0 | 0 |
| 2025-Q1 | 6 | 0 | 60 | 0 | 1 | 0 | 0 | 8 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q1.** 8 of the 16 clusters that were clearly above the line earlier are wholly below it in 2025-Q1 (76 of 76 days sampled; clusters 19, 20, 21, 41, 60, 67, 69, 70). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The board has 3 usable periods, not more than the 4 that serve as baseline, so no crossing can be called new; the counts above describe how many clusters are at the line, not how many appear.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 27 | 874 | 2024-Q4 | 1,301 | 6.95% | 2024-Q4 | 1% | energy security 83% | 2% | 0.02 | 1% | - | Elektroniker | Elektriker | Servicetechniker |
| 12 | 561 | 2024-Q4 | 818 | 4.37% | 2024-Q3 | 0% |  0% | 2% | 0.03 | 1% | - | Nursing specialist | Medical assistant | Nursing assistant |
| 58 | 437 | 2024-Q4 | 642 | 3.43% | 2024-Q3 | 0% | trade compliance 100% | 4% | 0.03 | 2% | - | Financial accountant | Clerk internal sales | Tax clerk |
| 41 | 290 | 2024-Q4 | 552 | 2.95% | 2024-Q3 | 0% | trade compliance 100% | 4% | 0.02 | 2% | - | Warehouse logistics specialist | Warehouse employee | Shipping employee |
| 11 | 292 | 2024-Q4 | 499 | 2.67% | 2024-Q3 | 0% |  0% | 3% | 0.06 | 1% | - | Pedagogical specialist | Social worker | Educator |
| 65 | 302 | 2024-Q3 | 433 | 4.40% | 2024-Q3 | 2% | energy security 89% | 2% | 0.04 | 1% | - | Project Manager Electrical Engineering | Project manager | Senior Engineer Process Enginee |
| 69 | 255 | 2024-Q4 | 346 | 1.85% | 2024-Q3 | 1% | energy security 75% | 2% | 0.03 | 2% | - | Electronics technician for industrial technology | Electrician / electronics technician |  |
| 53 | 198 | 2024-Q4 | 293 | 1.57% | 2024-Q4 | 0% |  0% | 2% | 0.03 | 0% | - | Finanzbuchhalter | Kreditorenbuchhalter | Buchhalter/in / Finanzbuchhalter/in Personalsach |
| 70 | 202 | 2024-Q3 | 277 | 2.81% | 2024-Q3 | 1% | reshoring 75% | 2% | 0.02 | 4% | - | Vehicle journeyman/journeyman for vehicle valuations | Electronics engineer / mechatronics |
| 52 | 186 | 2024-Q4 | 269 | 1.44% | 2024-Q4 | 1% | trade compliance 100% | 2% | 0.04 | 1% | - | Personalsachbearbeiter | Sachbearbeiter Einkauf | Personalsachbearbeiter/-in |
| 56 | 194 | 2024-Q4 | 258 | 1.38% | 2024-Q3 | 0% | defense 100% | 2% | 0.02 | 4% | - | IT-Administrator | IT-Systemadministrator | Systemadministrator |
| 20 | 197 | 2024-Q4 | 246 | 1.31% | 2024-Q3 | 0% |  0% | 7% | 0.05 | 5% | - | Sales Manager | Key Account Manager Finanzdienstleistung | Product Manager |
| 21 | 124 | 2024-Q4 | 244 | 1.30% | 2024-Q4 | 0% |  0% | 13% | 0.03 | 0% | - | Verkäuferin / Verkäufer in Teilzeit | Verkäufer/in | Verkäuferin / Verkäufer in Vollzeit |
| 40 | 153 | 2024-Q4 | 242 | 1.29% | 2024-Q4 | 0% |  0% | 3% | 0.03 | 0% | - | Lagermitarbeiter | Ausbildung Fachkraft für Lagerlogistik | Mitarbeiter Bauhöfe und Logist |
| 60 | 116 | 2024-Q3 | 204 | 2.08% | 2024-Q3 | 0% |  0% | 4% | 0.06 | 1% | - | Salesperson / career changer bakery | Salesperson general sales area / cash register | Sal |
| 30 | 114 | 2024-Q4 | 192 | 1.03% | 2024-Q4 | 0% |  0% | 4% | 0.03 | 1% | - | Filialleitung | Führungskraft in der Filiale | Abteilungsleiter Fleischabteilung |
| 31 | 129 | 2024-Q3 | 187 | 1.90% | 2024-Q3 | 0% |  0% | 2% | 0.03 | 1% | - | Professional driver | Truck driver | Truck driver / professional driver |
| 19 | 118 | 2024-Q3 | 178 | 1.81% | 2024-Q3 | 0% |  0% | 5% | 0.03 | 0% | - | Production employee | Productionshelfer | Production assistant block assembly (temporary) |
| 35 | 113 | 2024-Q4 | 174 | 0.93% | 2024-Q4 | 0% |  0% | 4% | 0.03 | 0% | - | Pflegefachkraft | Pflegefachkräfte | Pflegekraft |
| 67 | 142 | 2024-Q3 | 174 | 1.77% | 2024-Q3 | 0% |  0% | 6% | 0.03 | 5% | - | Industrial mechanic | Training to become an industrial mechanic 2025 | Service technician  |
| 8 | 102 | 2024-Q3 | 167 | 1.70% | 2024-Q3 | 0% |  0% | 25% | 0.14 | 2% | - | Job as a driver / parcel delivery person - mini job / temporary worker | Postman - mini jo |
| 6 | 60 | 2024-Q4 | 161 | 0.86% | 2024-Q4 | 0% |  0% | 25% | 0.10 | 0% | - | Salesperson part-time | Salesperson | Salesperson full-time and part-time |
| 49 | 99 | 2024-Q4 | 161 | 0.86% | 2024-Q4 | 0% |  0% | 4% | 0.04 | 1% | - | Service employee | Customer Service Employee | Service worker |
| 18 | 114 | 2024-Q4 | 160 | 0.85% | 2024-Q3 | 0% |  0% | 6% | 0.04 | 0% | - | Deputy nursing management | Deputy branch management | Branch manager / branch manager for |
| 50 | 97 | 2024-Q4 | 159 | 0.85% | 2024-Q4 | 0% |  0% | 2% | 0.07 | 0% | - | Assistant to the management | Office Manager | Administrative employee |
| 63 | 102 | 2024-Q3 | 150 | 1.52% | 2024-Q3 | 0% |  0% | 10% | 0.06 | 3% | - | Sales consultant | Sales representative | Sales representative in the office |
| 54 | 85 | 2024-Q4 | 150 | 0.80% | 2024-Q4 | 0% |  0% | 5% | 0.04 | 0% | - | Commercial employee | Commercial employee in the area of ​​fleet management | Employee for |
| 25 | 105 | 2024-Q4 | 149 | 0.79% | 2024-Q4 | 0% |  0% | 3% | 0.02 | 0% | - | Produktionsmitarbeiter | Maschinenführer | Kranführer |
| 36 | 95 | 2024-Q4 | 149 | 0.79% | 2024-Q4 | 0% |  0% | 5% | 0.08 | 0% | - | Medizinische Fachangestellte | Zahnmedizinische Fachangestellte | Medizinische Fachangeste |
| 28 | 77 | 2024-Q4 | 147 | 0.78% | 2024-Q4 | 0% |  0% | 3% | 0.06 | 0% | - | Physiotherapist | Occupational therapist | Physiotherapeut |
| 26 | 116 | 2024-Q4 | 146 | 0.78% | 2024-Q4 | 0% |  0% | 2% | 0.03 | 0% | - | Hausmeister | Haustechniker | Reinigungskraft |
| 15 | 91 | 2024-Q4 | 145 | 0.77% | 2024-Q3 | 0% |  0% | 3% | 0.05 | 0% | - | House technician | Kitchen helper | Head chef |
| 61 | 96 | 2024-Q3 | 142 | 1.45% | 2024-Q3 | 0% |  0% | 3% | 0.03 | 1% | - | Call Center Agent | Customer advisor* in building cleaning | Customer advisor |
| 44 | 85 | 2024-Q4 | 140 | 0.75% | 2024-Q4 | 0% |  0% | 8% | 0.04 | 3% | - | Salesperson part-time - also career changers | Employee customer service / career changer  |
| 43 | 85 | 2024-Q4 | 134 | 0.72% | 2024-Q4 | 0% |  0% | 2% | 0.05 | 1% | - | Dipl. Sozialpädagog*in / staatl. anerk. Erzieher*in /staatl. anerk. Heilpädagog*in | Pfleg |
| 62 | 65 | 2024-Q4 | 134 | 0.72% | 2024-Q4 | 0% |  0% | 5% | 0.07 | 0% | - | Internal Sales Employee | Employee in internal sales | Employee internal sales |
| 68 | 109 | 2024-Q3 | 133 | 1.36% | 2024-Q3 | 4% | energy security 82% | 4% | 0.03 | 3% | - | Service technician | Service technician in the field | Technical employee |
| 42 | 69 | 2024-Q4 | 127 | 0.68% | 2024-Q4 | 0% |  0% | 7% | 0.07 | 0% | - | Sozialpädagoge - für die Einrichtung Kriwo Wandsbek | Sozialpädagoge:in / Sozialarbeiter:i |
| 59 | 87 | 2024-Q4 | 120 | 0.64% | 2024-Q4 | 0% |  0% | 3% | 0.04 | 0% | - | Machine and plant operator | Machine operator | Machine operator / plant operator |
| 34 | 68 | 2024-Q4 | 117 | 0.63% | 2024-Q4 | 0% |  0% | 6% | 0.07 | 0% | - | Teamassistenz | Serviceassistent | Diätassistent |

## Clearly new clusters (interval C wholly above the threshold now, wholly below it in every earlier usable period)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first clearly new | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| - | | none | | | | | |

## Largest rise in share, first usable period (2024-Q3) to last (2025-Q1)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 27 | 874 | 0.99% (0.68% to 1.42%) | 10.33% (4.08% to 16.42%) | yes | 1% | 2% | 0% | eligible | Elektroniker | Elektriker | Servicetechniker |
| 12 | 561 | 5.30% (3.54% to 7.36%) | 9.26% (0.97% to 23.32%) | no | 0% | 2% | 0% | eligible | Nursing specialist | Medical assistant | Nursing assistant |
| 1 | 43 | 0.00% (0.00% to 0.00%) | 2.52% (0.00% to 5.91%) | no | 0% | 93% | 0% | not eligible | Ausbildung Verkäufer / Kaufleute im Einzelhandel | Ausbildung zum Fachwirt für V |
| 16 | 119 | 0.04% (0.00% to 0.14%) | 1.95% (0.44% to 3.31%) | yes | 0% | 7% | 0% | eligible | Finanzkaufmann Vertrieb | Versicherungskaufmann / Versicherungsmakler gesucht |  |
| 53 | 198 | 0.02% (0.00% to 0.08%) | 1.81% (0.89% to 2.84%) | yes | 0% | 2% | 0% | eligible | Finanzbuchhalter | Kreditorenbuchhalter | Buchhalter/in / Finanzbuchhalter/in Pe |
| 52 | 186 | 0.07% (0.00% to 0.22%) | 1.66% (0.70% to 2.54%) | yes | 1% | 2% | 0% | eligible | Personalsachbearbeiter | Sachbearbeiter Einkauf | Personalsachbearbeiter/-in |
| 39 | 69 | 0.01% (0.00% to 0.04%) | 1.48% (0.16% to 2.92%) | yes | 0% | 3% | 0% | not eligible | Berufskraftfahrer | LKW-Fahrer | LKW Fahrer |
| 14 | 42 | 0.00% (0.00% to 0.00%) | 1.28% (0.00% to 5.03%) | no | 0% | 76% | 0% | not eligible | weitere pädagogische Fachkraft für die Tageseinrichtung für Kinder Schwabstr. 95 |
| 35 | 113 | 0.02% (0.00% to 0.07%) | 1.13% (0.44% to 1.78%) | yes | 0% | 4% | 0% | eligible | Pflegefachkraft | Pflegefachkräfte | Pflegekraft |
| 36 | 95 | 0.00% (0.00% to 0.00%) | 1.09% (0.38% to 1.78%) | yes | 0% | 5% | 0% | eligible | Medizinische Fachangestellte | Zahnmedizinische Fachangestellte | Medizinische F |
| 40 | 153 | 0.31% (0.09% to 0.56%) | 1.36% (0.33% to 2.29%) | no | 0% | 3% | 0% | eligible | Lagermitarbeiter | Ausbildung Fachkraft für Lagerlogistik | Mitarbeiter Bauhöfe  |
| 26 | 116 | 0.15% (0.00% to 0.30%) | 1.16% (0.42% to 1.90%) | yes | 0% | 2% | 0% | eligible | Hausmeister | Haustechniker | Reinigungskraft |
| 24 | 59 | 0.00% (0.00% to 0.00%) | 0.77% (0.16% to 1.43%) | yes | 0% | 8% | 0% | not eligible | Versicherung Vertrieb Außendienst | Versicherungsfachmann Außendienst | Vertrieb |
| 21 | 124 | 0.04% (0.00% to 0.15%) | 0.79% (0.29% to 1.24%) | yes | 0% | 13% | 0% | eligible | Verkäuferin / Verkäufer in Teilzeit | Verkäufer/in | Verkäuferin / Verkäufer in  |
| 43 | 85 | 0.00% (0.00% to 0.00%) | 0.74% (0.28% to 1.16%) | yes | 0% | 2% | 0% | eligible | Dipl. Sozialpädagog*in / staatl. anerk. Erzieher*in /staatl. anerk. Heilpädagog* |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 27 | 874 | 13 | 1% | energy security 83% | 6.95% | 2024-Q4 | 2% | 0.02 | 1% | - | Elektroniker | Elektriker | Servicetechniker |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 1 | 43 | 150 | 93% | 0% | 0% | Ausbildung Verkäufer / Kaufleute im Einzelhandel | Ausbildung zum Fachwirt für Vertrieb im |
| 4 | 74 | 130 | 78% | 0% | 0% | Postbote für Pakete und Briefe | Paketzusteller | Post/Paketbote, Zusteller |

## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
