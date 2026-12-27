import io,sys
sys.stdout.reconfigure(encoding='utf-8')
def sub(f,pairs):
    p='records/main/cards/'+f; s=io.open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
sub('c2_B_text.txt',[
 ('T: Regularizing Query-Based Retrieval Scores|Fernando Diaz|2007|Information Retrieval（期刊信息以 meta 为准）||','T: Regularizing Query-Based Retrieval Scores|Fernando Diaz|2007|Information Retrieval 10，531–562（刊期来自 Crossref；打开的是 CIIR 主页 PDF）|10.1007/s10791-007-9034-8|https://ciir-publications.cs.umass.edu/getpdf.php?id=739'),
 ('2010|AMTA/JEC workshop（以 meta 为准）||','2010|Second Joint EM+/CNGL Workshop (JEC 2010)|ACL Anthology 2010.jec-1.4|https://aclanthology.org/2010.jec-1.4/'),
 ('2009|MT Summit XII（以 meta 为准）||','2009|MT Summit XII|ACL Anthology 2009.mtsummit-papers.14|https://aclanthology.org/2009.mtsummit-papers.14/'),
])
sub('c4_B_ts.txt',[
 ('2026|arXiv 预印本|（见 fulltext/meyer2025cross/meta.json）|','2026|arXiv 预印本|arXiv:2612.07602|https://arxiv.org/abs/2612.07602'),
 ('T: COSA: Context-aware Output-Space Adapter for Test-Time Adaptation in Time Series Forecasting|Jeonghwan Im|2026|ICLR 2026|（见 fulltext/im2026cosa/meta.json）|','T: COSA: Context-Aware Output-Space Adapter for Test-Time Adaptation in Time Series Forecasting|Jeonghwan Im|2026|ICLR 2026||https://iclr.cc/virtual/2026/poster/10010061'),
 ('||（见 fulltext/bell2001part2/meta.json）','||https://nora.nerc.ac.uk/id/eprint/7474/1/Comparison_of_Rainfall-Runoff_Models_For_Flood_Forecasting_Part_2.pdf'),
 ('|（见 fulltext/vermuyten2018lirias/meta.json）|','||https://lirias.kuleuven.be/server/api/core/bitstreams/1399a704-adc3-4e10-9fd6-a2c24b6ed330/content'),
 ('2023|预印本|（见 fulltext/tian2023ensemble/meta.json）|','2023|Research Square 预印本|10.21203/rs.3.rs-3169470/v1|https://www.researchsquare.com/article/rs-3169470/v1'),
 ('|（见 fulltext/pena2026/meta.json）|','|egusphere-2026-5966|https://egusphere.copernicus.org/preprints/2026/egusphere-2026-5966/egusphere-2026-5966.pdf'),
 ('|（见 fulltext/dinga2020/meta.json）|','|10.1101/2020.08.17.255034|https://www.biorxiv.org/content/biorxiv/early/2020/08/18/2020.08.17.255034.full.pdf'),
 ('Journal of the Operational Research Society（以 meta 为准）|（见 fulltext/trapero2015promo/meta.json）|','Journal of the Operational Research Society（打开的是 Lancaster 机构库手稿）||https://eprints.lancs.ac.uk/id/eprint/67669/1/identpromo83.pdf'),
 ('rainfall–runoff forecasts|（见原文首页）|','rainfall–runoff forecasts|Bob E. Saint-Fleur|'),
 ('@li2018comparison|B|缺 c5，c4 部分|4|水文集合预报\n','@li2018comparison|B|缺 c5，c4 部分|4|水文集合预报\nT: Comparison of Precipitation and Streamflow Correcting for Ensemble Streamflow Forecasts|Yilu Li|2018|Water 10(2), 177|10.3390/w10020177|https://www.mdpi.com/2073-4441/10/2/177\n'),
])
print('ok')
