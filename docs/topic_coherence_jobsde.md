# Topic coherence (C_NPMI) and topic diversity of the clusters: jobsde

Reference corpus: 12,243 titles with a title (boolean document co-occurrence, one title = one document). Top 10 words per cluster by class-based tf-idf; clusters with at least 20 titles; diversity over the top 25 words. NPMI is -1 when two words never occur together and +1 when they always do.

| input | clusters | noise (postings with a title) | median C_NPMI | mean C_NPMI weighted by postings | topic diversity |
|---|---|---|---|---|---|
| A | 79 | 29.5% | -0.456 | -0.400 | 0.755 |

### A: the 10 clusters with the lowest C_NPMI

| cluster | titles | C_NPMI | top words |
|---|---|---|---|
| 36 | 51 | -0.806 | accountant buchhalter kalkulator bilanzbuchhalter buchhaltung rent debitorenbuchhalter abrechner buchhalterin erfahrene |
| 31 | 118 | -0.791 | operations team teamassistenz leader teamleitung projektassistenz assistance teamleiter airport gruppenleiter |
| 9 | 42 | -0.777 | caretaker hausmeister mehrere erziether hennef hausmeisterin hausmeisterinnen festanstellung platzwart tier |
| 39 | 48 | -0.759 | designer media medientechnologe print drucker druck mediengestalter printing konstrukteur visual |
| 50 | 41 | -0.759 | processing sachbearbeitung genehmigungsverfahren bürokauffrau commercial management businesses leistungsabrechnung kassen empfangskraft |
| 10 | 44 | -0.731 | verkäufer teilzeit tourismuskaufmann voll tradesman bachmann salesman salad vollzeit bar |
| 32 | 66 | -0.722 | quality assurance qualitätsmanager qualitätsbeauftrager dosenfertigung inspector qualitätssicherung analyst healthcare examiner |
| 61 | 76 | -0.722 | head abteilungsleiter leitung department fachbereichsleitung abteilung leiterin fleischabteilung leiter films |
| 13 | 62 | -0.714 | student werkstudent working work werksstudent studentische werkstudenten werkstudentin intern adac |
| 51 | 45 | -0.709 | assistant assistenz geschäftsführung management executive cinema stadionwarts vorstandsassistenz geschäftsleitung assistent |
