# Topic coherence (C_NPMI) and topic diversity of the clusters: lesjeudis

Reference corpus: 22,468 titles with a title (boolean document co-occurrence, one title = one document). Top 10 words per cluster by class-based tf-idf; clusters with at least 20 titles; diversity over the top 25 words. NPMI is -1 when two words never occur together and +1 when they always do.

| input | clusters | noise (postings with a title) | median C_NPMI | mean C_NPMI weighted by postings | topic diversity |
|---|---|---|---|---|---|
| A | 171 | 25.0% | -0.422 | -0.335 | 0.568 |
| Dv2 | 104 | 24.3% | -0.464 | -0.333 | 0.603 |
| Dv3 | 137 | 30.6% | -0.405 | -0.327 | 0.583 |

### A: the 10 clusters with the lowest C_NPMI

| cluster | titles | C_NPMI | top words |
|---|---|---|---|
| 101 | 43 | -0.902 | sysops sevops ops syps sysnet osk secops aws matlab ingenior |
| 32 | 63 | -0.836 | server supplier diver breakfast approval adjuster booker heavy preparator approver |
| 72 | 72 | -0.801 | technician independent cazaux trainer vas interventions driving informaticien scada technology |
| 159 | 51 | -0.781 | coordinator qhse trice coord meditwin cordinator igc jointing process logistics |
| 157 | 43 | -0.737 | commerce luxe fmcg omnichannel ecommerce charge success kam bazar hoxton |
| 24 | 47 | -0.736 | dsi rssi cdi experienced adjoint network capacity essi dga rsm |
| 14 | 48 | -0.731 | workstation workstations windows station mac work dsi television packager posts |
| 146 | 79 | -0.725 | park fleet category manager career compensation knowledge atios gross annually |
| 152 | 49 | -0.710 | team leader growth consulting search inspire loading advertised tower robotical |
| 131 | 122 | -0.699 | expert seo active directory openshift big alert sas middleware son |

### Dv2: the 10 clusters with the lowest C_NPMI

| cluster | titles | C_NPMI | top words |
|---|---|---|---|
| 3 | 73 | -0.948 | irve aeronautical quality infrastructure procurement fpga php powerapps sds doa |
| 91 | 40 | -0.914 | htb hta collection malakoff rabat hoxton procedure academic secretary inér |
| 80 | 58 | -0.907 | azure electrician psirt syps diver founder cloud cto ems interconnect |
| 77 | 43 | -0.888 | chambéry grenoble dba banking mobility cib databricks obernai techniciencne maniaging |
| 22 | 51 | -0.885 | startup coordination edition cto api seo mill distributor hec escp |
| 43 | 59 | -0.871 | gtm epm cyberark iam administrator purchasing achats ingémes batiment montbonnot |
| 61 | 47 | -0.852 | writer netcore core backend power survey positioning certificate adcs sme |
| 44 | 68 | -0.836 | visual université documentation drafter cds inria studio low hcm quantitative |
| 63 | 43 | -0.823 | game documents artist rice brain division microsoft ssis referant actuated |
| 70 | 42 | -0.794 | sap dpi functional hana hcm leadership rsm pharmacovigilance netsuite cpm |

### Dv3: the 10 clusters with the lowest C_NPMI

| cluster | titles | C_NPMI | top words |
|---|---|---|---|
| 30 | 58 | -0.789 | ivv integrator brainwave segment run citrix sol windows kubernetes electronic |
| 102 | 61 | -0.788 | pmo budget generalist monetic mco offres budgetary mop import committee |
| 85 | 66 | -0.777 | writer application documentation field div mes plc mri applications artist |
| 4 | 100 | -0.769 | buyer supplier group purchaser industrial purchase pii buyers approver supplies |
| 73 | 63 | -0.763 | correspondent technician mill dpmt laboratory print technology unit technologies computer |
| 15 | 49 | -0.752 | workstation workstations station mac workplace work intune television packager macos |
| 28 | 44 | -0.717 | server diver breakfast booker heavy manicurist makeup preparator plongeur extra |
| 25 | 46 | -0.703 | alternation recruitment sbs aeronautics lyon edition public alternative alternance services |
| 106 | 83 | -0.679 | devops devsecops aws segment kubernes typescipt énergies secops finops applicatif |
| 77 | 105 | -0.665 | sql code low developer etl bouscat skywise designer community edi |
