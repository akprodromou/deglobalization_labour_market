# Topic coherence (C_NPMI) and topic diversity of the clusters: lesjeudis

Reference corpus: 22,468 titles with a title (boolean document co-occurrence, one title = one document). Top 10 words per cluster by class-based tf-idf; clusters with at least 20 titles; diversity over the top 25 words. NPMI is -1 when two words never occur together and +1 when they always do.

| input | clusters | noise (postings with a title) | median C_NPMI | mean C_NPMI weighted by postings | topic diversity |
|---|---|---|---|---|---|
| A | 182 | 25.5% | -0.409 | -0.364 | 0.552 |
| Dv2 | 106 | 25.7% | -0.457 | -0.338 | 0.594 |
| Dv3 | 131 | 30.5% | -0.370 | -0.317 | 0.579 |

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

### Dv2: the 10 clusters with the lowest C_NPMI

| cluster | titles | C_NPMI | top words |
|---|---|---|---|
| 67 | 44 | -0.975 | wms chef hcm confirmed motherboard lecturer perl skrub committee debt |
| 3 | 72 | -0.948 | irve aeronautical quality fpga infrastructure php procurement powerapps sds doa |
| 34 | 40 | -0.914 | vsi place door csv cybersecurite search valorization subject bull perfumer |
| 43 | 47 | -0.912 | adjustment ait workplace hcm wealth khrono sals calls tenders faucet |
| 60 | 80 | -0.897 | writer wlan alert lan iam netcore core backend hardware survey |
| 83 | 42 | -0.888 | chambéry dba grenoble banking mobility databricks cib obernai techniciencne maniaging |
| 56 | 127 | -0.886 | theodo incident improvement esr process continuous compliance informatique unesco inclusion |
| 46 | 53 | -0.871 | gtm epm cyberark iam administrator purchasing innovations ingémes batiment montbonnot |
| 18 | 135 | -0.808 | seo vehicle used server driver kitchen datacenter ussraf college himing |
| 50 | 69 | -0.801 | visual université documentation drafter cds euro inria studio quantitative writer |

### Dv3: the 10 clusters with the lowest C_NPMI

| cluster | titles | C_NPMI | top words |
|---|---|---|---|
| 37 | 52 | -0.792 | server diver breakfast booker hairdresser heavy manicurist makeup preparator plongeur |
| 41 | 52 | -0.782 | workstation workplace workstations mac television packager macos chrome intuune zibra |
| 94 | 67 | -0.776 | writer application documentation field div plc mri applications mes artist |
| 3 | 105 | -0.711 | buyer supplier group purchaser seo sea advertising purchase industrial pii |
| 87 | 69 | -0.706 | community developer skywise designer edi powerbuilder editic shell crew automation |
| 85 | 47 | -0.703 | integrator application integrators applications web ops parameters operating html scada |
| 55 | 53 | -0.661 | technician correspond specialist mill technology connectivity technologies tech |
| 14 | 54 | -0.657 | salesforce configurator ouen veeva deloitte lead strong revenue sage technical |
| 31 | 50 | -0.621 | artificial intelligence research researcher vision programmer trusted photonic biometry biometrics |
| 64 | 79 | -0.612 | expert active directory observability alert openshift dynatrace landing zone alm |
