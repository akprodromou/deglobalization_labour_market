# Topic coherence (C_NPMI) and topic diversity of the clusters: lesjeudis

Reference corpus: 22,468 titles with a title (boolean document co-occurrence, one title = one document). Top 10 words per cluster by class-based tf-idf; clusters with at least 20 titles; diversity over the top 25 words. NPMI is -1 when two words never occur together and +1 when they always do.

| input | clusters | noise (postings with a title) | median C_NPMI | mean C_NPMI weighted by postings | topic diversity |
|---|---|---|---|---|---|
| A | 182 | 25.5% | -0.409 | -0.364 | 0.552 |

### A: the 10 clusters with the lowest C_NPMI

| cluster | titles | C_NPMI | top words |
|---|---|---|---|
| 82 | 45 | -0.902 | sysops sevops ops syps netops secops sysnet osk aws ingenior |
| 30 | 77 | -0.801 | technician independent cazaux trainer logistics vas interventions dpmt driving belt |
| 24 | 67 | -0.782 | production operations producer manufacturing vtom scanning awm built bioproduction catering |
| 94 | 50 | -0.741 | coordinator qhse trice coord meditwin cordinator igc pki jointing technique |
| 15 | 48 | -0.731 | workstation dsi windows workstations station mac work television packager posts |
| 133 | 64 | -0.726 | mobilisights data platform plaform technos preventing cma cgm modeler architecte |
| 90 | 111 | -0.709 | low code etl unreal developer information scada apparel skywise designer |
| 14 | 85 | -0.701 | business ivalua commercial representative developper apple trainee course training engineered |
| 122 | 186 | -0.691 | payroll recruitment park manager business fleet sas category relations resources |
| 181 | 92 | -0.683 | consultant strategy maximo edi advantage gmao usercube consulting msbi cio |
