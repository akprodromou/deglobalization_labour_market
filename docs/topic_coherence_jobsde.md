# Topic coherence (C_NPMI) and topic diversity of the clusters: jobsde

Reference corpus: 12,243 titles with a title (boolean document co-occurrence, one title = one document). Top 10 words per cluster by class-based tf-idf; clusters with at least 20 titles; diversity over the top 25 words. NPMI is -1 when two words never occur together and +1 when they always do.

| input | clusters | noise (postings with a title) | median C_NPMI | mean C_NPMI weighted by postings | topic diversity |
|---|---|---|---|---|---|
| A | 82 | 29.7% | -0.274 | -0.131 | 0.667 |

### A: the 10 clusters with the lowest C_NPMI

| cluster | titles | C_NPMI | top words |
|---|---|---|---|
| 6 | 43 | -0.889 | caretaker caretakers erziether several placekeeper cranhouse animal keeper company watchmaker |
| 28 | 40 | -0.804 | electricians electriker electrician electrical bodybuilders workers helpers insulators object skilled |
| 42 | 48 | -0.741 | accountant accountants calculator rent agents treasurer additional cost chemicant experienced |
| 4 | 46 | -0.719 | salesman tourist tourism tradesman salad flight man bar foreman disposition |
| 47 | 44 | -0.625 | customer service employee unsolicited representative support complaint relationship kiosk intervention |
| 45 | 43 | -0.621 | officers staff officer personnel organisation garden enforcement scan equal police |
| 65 | 45 | -0.609 | seller salesperson backshop cashier sellers cassier promoters saleswoman edeka seemann |
| 53 | 42 | -0.593 | processing raft procedures approval invoicing citizen commercial law officer businesses |
| 33 | 133 | -0.569 | team assistance operations leader serviceassistent airport teamassistent group project pool |
| 43 | 64 | -0.567 | quality assurance can officer inspector analyst healthcare examiner manufacturing management |
