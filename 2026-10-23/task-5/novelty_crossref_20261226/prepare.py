from metadata import *
import re,urllib.parse
oa=dl('openalex')
rs={rev[x['DOI'].lower()]:x for f in (b/'records/raw').glob('rerun_p1_crossref*.json') for x in json.loads(f.read_text('utf8'))['message']['items'] if x.get('DOI','').lower() in rev}

p=next(b.glob('REPORT*md')).read_text('utf8').splitlines()
original=next(b.glob('SEARCH_LOG*json'))
def lines_for(l,h):return {rev[m.group(1).lower()]:i for i,s in enumerate(p,1) if l<=i<=h for m in [re.search(r'https://doi.org/([^>]+)>',s)] if m and m.group(1).lower() in rev}
app=lines_for(841,1100); sec=lines_for(442,479)
assert set(app)==set(rs)==set(rows) and len(sec)==15
assert len([u for u in cr if scr[u]['decision']=='打开正文'])==193
assert len({u for x in read if x['status']=='读过正文' for u in x['uids'] if u in cr})==50
oldnotes={648,552,464}
notes={};order={}
for i,l in enumerate((d/'notes.txt').read_text('utf8').splitlines()):
 pri,num,note=l.split(' ',2);k='W%04d'%int(num);notes[k]=(int(pri),note);order[k]=i
assert len(notes)==143 and set(rows)==set(notes),set(rows)^set(notes)
verif=dl('verif')
pdf={u:(v[-1][0],v[-1][2]) for u,v in verif.items() if v and v[-1][1]=='PDF'}
for ext in [dl('extra'),dl('extra2'),dict(dl('extra3'))]:
 for u,z in ext.items():
  if len(z)==2 and isinstance(z[1],int):pdf[u]=z
assert set(pdf)=={f.stem for f in d.glob('W*.txt')} and len(pdf)==15
for k,(url,pg) in pdf.items():
 assert (d/(k+'.txt')).stat().st_size>9000
author={
648:('耿亮主页','https://science.hbut.edu.cn/info/1122/3785.htm'),
552:('向作者索取','https://www.researchgate.net/publication/388090586_ARNet_Adaptive_Refinement_Network_Using_Context_Filter_for_Motion_Forecasting'),
464:('Sehra 主页','https://wlu.ca/academics/faculties/faculty-of-science/faculty-profiles/sukhjit-sehra/index.html'),
586:('Xiuxian Li 主页','https://see-en.tongji.edu.cn/info/1016/1153.htm'),
664:('向作者索取','https://www.researchgate.net/publication/408918076_Graph-CFRNet_contextual_fusion_refinement_for_multi-agent_trajectory_prediction_in_autonomous_driving'),
323:('作者组书目','https://xbchen82.github.io/publications/'),
647:('作者主页','https://faculty.bjtu.edu.cn/7922/'),
}
sources={
378:('SciX 摘要','https://scixplorer.org/abs/2026SPIE14293E..0OW/abstract?ads_compat=1&fromADS=true'),
313:('索引题录','https://www.semanticscholar.org/paper/e76ae165b23dec3f4bdc84b40abcc8e5ca5358b0'),
468:('出版社摘要','https://www.sciencedirect.com/science/article/abs/pii/S1566253526005166'),
647:('摘要转载','https://www.canyam.com/en/article/trajdiffrefine-refinement-of-spatio-temporal-stochastic-trajectory-prediction-via-diffusion/59580026'),
652:('SSRN 摘要','https://ssrn.com/abstract=6115036'),
664:('出版社摘要','https://link.springer.com/article/10.1007/s00530-026-02452-1'),
701:('出版页节选','https://www.sciencedirect.com/science/article/pii/S0378437126009945'),
786:('港科大摘要','https://researchportal.hkust.edu.hk/en/studentTheses/advancing-human-trajectory-prediction-through-multimodal-efficien/'),
999:('校库记录','https://pdxscholar.library.pdx.edu/open_access_etds/5628/'),
258:('已读 W0263','https://doi.org/10.3390/app15020745'),
491:('已读 W1782','https://arxiv.org/abs/2205.05404'),
121:('已读 W0129','https://doi.org/10.2514/6.2026-1792')}
org={'1109':'IEEE Xplore','23919':'IEEE Xplore','2514':'AIAA','1016':'ScienceDirect','1007':'Springer','1117':'SPIE','2139':'SSRN','1145':'ACM','1061':'ASCE','1115':'ASME','1002':'Wiley','1155':'Wiley','1108':'Emerald','1201':'Taylor & Francis','1080':'Taylor & Francis','1093':'OUP','7717':'PeerJ','7287':'PeerJ','3389':'Frontiers','70675':'法国学位库','17760':'东北大学校库','52202':'会议文集','21236':'DTIC','14711':'港科大校库','5204':'QUT 校库','15760':'PDXScholar','20944':'Preprints.org','32920':'TMU 校库','5821':'UPC 校库'}
repo={233:'慕尼黑工大',237:'挪威 NVA',811:'挪威 NVA',683:'HKÜ 校库',673:'HKÜ 校库',786:'港科大校库',999:'PDXScholar',422:'QUT 校库',252:'东北大学校库',643:'东北大学校库',235:'港大校库'}
inst={233:dl('extra')['W0233'][0],673:dl('extra')['W0673'][0],683:dl('extra')['W0683'][0],999:sources[999][1],422:dl('extra')['W0422'][0],235:'https://hub.hku.hk/handle/10722/61945'}
for n in [237,811]:inst[n]=oa['W%04d'%n]['open_access']['oa_url']
fmt={'dissertation':'学位论文','report':'研究报告','component':'单图','dataset':'补充材料','posted-content':'预印本','journal-article':'期刊','proceedings-article':'会议','book-chapter':'书章'}
paper=[]
for u,r in rows.items():
 n=int(u[1:]);x=oa.get(u,{});o=x.get('open_access',{});raw=rs[u];di=doi[u];reg='https://doi.org/'+di
 pub=raw['resource']['primary']['URL']; pref=di.split('/')[0].split('.')[1];pubname=org[pref];pid,note=notes[u]
 if pref=='2139':pub='https://ssrn.com/abstract='+di.rsplit('.',1)[-1]
 if pref=='1016':pub='https://www.sciencedirect.com/science/article/pii/'+pub.rsplit('/',1)[1]
 if pref=='1007':pub='https://link.springer.com/article/'+di
 if pub.startswith('http:'):pub=reg
 typ={121:'勘误',156:'勘误',646:'会议摘要',209:'校库项目',999:'学位论文'}.get(n,fmt[raw['type']])
 isabs=len(x.get('abstract','') or '')>100
 evid='原表摘要' if r['status']=='只读过摘要' else '题名'
 if n in oldnotes:evid='12月24日已核摘要'
 elif isabs and evid=='题名':evid='索引摘要'
 if n in [468,652,664,701,786,647,999]:evid=sources[n][0]
 if n==378:evid='论文摘要'
 source=sources.get(n,('OpenAlex',x['id']) if x else ('Crossref','https://api.crossref.org/works/'+di))
 if n in [258,491]:evid='关联版本'
 if n in [121,156,269,423,532,533,646]:evid=typ
 primary=(pubname,pub);alt=author.get(n,('DOI 入口',reg))
 if n in [258,491,121]:alt=sources[n]
 if n in [269,423,532,533]:alt=('母记录',pub.rsplit('/',1)[0])
 if n==156:alt=('母文',reg[:-3])
 if n==378:alt=sources[n]
 status='待取正文'
 if u in pdf:
  group=1;status='已核相关章节';route='已取公开正文';c=0;evid='正文选读'
  primary=('正文 %s 页'%pdf[u][1],pdf[u][0]);alt=(pubname,pub)
 elif pid==4:
  group=2;status='仅查版本差异' if n in [258,491] else '不单独取文'
  route='关联已读版' if n in [258,491] else '查母文或题录';c=6
 else:
  group=0
  if n in repo:
   primary=(repo[n],inst.get(n,pub));c=1;route='校库或机构库'
   if n in [237,811,683,673,235]:alt=(pubname,pub)
  elif pref=='2139':c=1;route='预印本平台'
  elif o.get('is_oa'):c=1;route='开放标记待核'
  elif pref=='1145':c=2;route='出版平台先查'
  elif n in author and n!=323:c=3;route='作者与馆藏'
  else:c=4;route='馆藏或馆际互借'
  if n==468:primary=('出版方 PDF',o['oa_url']);alt=('出版页',pub)
  if n==786:alt=sources[786];route='校库需验证'
  if n==323:route='馆藏或馆际互借'
  if n==378:route='SPIE 馆藏'
  if n==235:primary=(repo[n],o['oa_url']);route='校库待核'
  if n==999:route='校库有下载页'
  if n==652:route='预印本有下载页'
  if n in [464,648,552,586,664,647]:
   primary=author[n];alt=(pubname,pub)
 if n in [786,999] and alt[1]==primary[1]:alt=('DOI 入口',reg)
 name=raw.get('author',[{}])[0]; by=' '.join(filter(None,[name.get('given'),name.get('family')])) or '未列'
 yr=2020 if n==999 else int(r['year'] or x.get('publication_year') or 0) or None
 venue=r['venue'] or ('SSRN' if pref=='2139' else next((l['raw_source_name'] for l in x.get('locations',[]) if l.get('raw_source_name')),None) or raw.get('publisher') or pubname)
 if n in [532,533]:venue='PeerJ Preprints'
 loc=raw.get('page') or raw.get('article-number') or ''
 if n==378:loc='14293, 142930O'
 if n==664:loc='32, 389'
 title=r['title'] if n not in [532,533] else r['venue']
 if n==533:title+=' (v1)'
 if n in [552,648,464]:source=('OpenAlex 摘要',x['id'])
 ch=app[u];assert r['status'] in p[ch-1] and reg in p[ch-1].lower()
 oldreason=p[ch-1].split('|')[-2].replace('[C04]','').strip()
 routenote=''
 if group==0:
  if c==3:routenote='先查作者可分享稿或馆藏。无订阅时向图书馆申请文献传递。'
  elif c==4:routenote='用 DOI 查机构订阅。无馆藏时申请文献传递或向作者索取可分享稿。'
  elif c==2:routenote='先查 ACM 出版页。无开放版时核对馆藏或联系作者。'
  else:routenote='先查公开版本，核对题名与版本。受限时咨询馆员或作者。'
  if n==786:routenote='港科大页面要求人工验证。用正常浏览器进入校库，或联系馆员。'
  if n==378:routenote='用卷号 14293 和文章号 142930O 查 SPIE Digital Library。无订阅时申请文献传递。'
  if n==648:routenote='可经合著者所在学院询问可分享稿，或在 IEEE Xplore 查 11801745。'
  if n==552:routenote='作者索取页有请求按钮。也可在 IEEE Xplore 查 10830267。'
  if n==468:routenote='出版页标有临时访问，PDF 未获取。先用正常浏览器试读。'
  if n==313:routenote='按 DOI 或文章号 135899 查 Neurocomputing，不与同作者 W0468 合并。'
 else:routenote='无需另取。' if group==1 else '保留原记录供核对。'
 sort=(group, pid if group!=2 else (0 if n in [258,491] else 1),c,order[u])
 paper.append(dict(sort=sort,uid=u,rank='P'+str(pid) if pid!=4 else '归档',title=title,status=status,route=route,primary=primary,note=note,alt=alt,ev=evid,source=source,doi=di,by=by,yr=yr,venue=venue,loc=str(loc),old=r['status'],sec='是' if u in sec else '否',line=ch,typ=typ,oa=o.get('oa_status','未匹配'),reason=oldreason,next=routenote,origTitle=r['title'],pub=pub,yr0=r['year']))
paper.sort(key=lambda q:q['sort'])
for i,a in enumerate(paper,1):a['i']=i
dump('records',paper)
cnt=collections.Counter((t['status'],t['rank']) for t in paper)
print(cnt,collections.Counter(t['ev'] for t in paper),collections.Counter(t['route'] for t in paper))
for t in paper[:14]:print(t['i'],t['uid'],t['ev'],t['primary'][0],t['source'][0])
print('section',len(sec),'DOI',len(rev),'old',collections.Counter(t['old'] for t in paper))

