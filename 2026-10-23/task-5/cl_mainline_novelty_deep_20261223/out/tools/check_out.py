# -*- coding: utf-8 -*-
"""Checks on the finished report and log. Usage: check_out.py REPORT.md LOG.json ; prints one line per check, exit 1 on any failure."""
import io,json,os,re,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards
R=cards.ROOT; M=os.path.join(R,'records','main'); rep=io.open(sys.argv[1],encoding='utf-8').read(); log=json.load(io.open(sys.argv[2],encoding='utf-8')); bad=0
def ck(n,ok,info=''):
    global bad; bad+=not ok; print('PASS' if ok else 'FAIL',n,info)
cs=cards.load(); by=collections.Counter(c['level'] for c in cs)
ck('no placeholder left',not re.search(r'\{\{|\}\}|待写|TODO|（待',rep))
ck('no replacement character','\ufffd' not in rep)
blocks=re.findall(r'^#### ([ABCD]\d+)　(.+?)\n(.*?)(?=^#### |^### |^\*\*范围|^## )',rep,re.S|re.M)
ck('one block per card',len(blocks)==len(cs)==len({c['key'] for c in cs}),(len(blocks),len(cs)))
F=['标识','核实状态','预测器是否冻结','输入侧做法','输出侧做法','是否共用同一份信息或打分器','比较目的（转述）','结果','级别']
miss=[(t,f) for t,_,b in blocks for f in F if not re.search(r'^- %s：\s*\S'%re.escape(f),b,re.M)]
ck('nine fields filled in every card',not miss,miss[:5])
sh=[(t,m.group(1)[:20]) for t,_,b in blocks for m in [re.search(r'^- 是否共用同一份信息或打分器：(.*)$',b,re.M)] if not re.match(r'(是|否|部分)',m.group(1))]
ck('shared-information field starts with 是/否/部分',not sh,sh[:8])
ck('limits C<=15 D<=10',by['C']<=15 and by['D']<=10,dict(by))
d=json.load(io.open(os.path.join(M,'denoms.json'),encoding='utf-8'))
ck('denominator levels equal card counts',all(sum(d[s].get(l,0) for s in d)==by[l] for l in 'ABCD'),{l:sum(d[s].get(l,0) for s in d) for l in 'ABCD'})
tg=set(re.findall(r'\b([ABCD]\d{2,3})\b',rep.split('## 二　卡片')[0]))-{t for t,_,_ in blocks}
ck('every tag used in part 1 is a card',not {t for t in tg if re.match(r'[A-D]\d+$',t)},sorted(tg)[:8])
emp=[c['key'] for c in cs if not any(os.path.exists(os.path.join(R,'fulltext',c['key'],f)) and os.path.getsize(os.path.join(R,'fulltext',c['key'],f))>3000 for f in('text.txt','page.txt','html.txt'))]
ck('saved original exists for every card',not emp,emp[:8])
long=[]
for t,_,b in blocks:
    for l in b.split('\n'):
        if l.startswith('- 标识') or l.startswith('- 核实'): continue
        for m in re.finditer(r"(?:[A-Za-z][A-Za-z'’\-]*[ ,;]+){14,}[A-Za-z]+",l): long.append((t,m.group(0)[:80]))
ck('no English run of 15 words or more in a card',not long,long[:5])
urls=[(t,'<http' in b) for t,_,b in blocks]; ck('link in every card',all(u for _,u in urls),[t for t,u in urls if not u][:8])
need=('n','time','by','type','query','channel','date_range','hits','returned','status','refused_sites')
rs=log['records']; ck('log records complete',all(all(k in r for k in need) and r['query'] and r['channel'] for r in rs),len(rs))
ck('unanswered searches have empty hits and a refused site',all(r['hits'] is None and r['refused_sites'] for r in rs if r['type']!='web_search' and r['status']!='200'))
ck('answered index searches have a hit count',all(r['hits'] is not None for r in rs if r['type']=='keyword_search' and r['status']=='200'),sum(1 for r in rs if r['type']=='keyword_search' and r['status']=='200' and r['hits'] is None))
ck('recent-eight-weeks searches carry dates',all(r['date_range']['from'] for r in rs if r['by']=='main_recent8w'),sum(1 for r in rs if r['by']=='main_recent8w'))
txt=json.dumps(log,ensure_ascii=False)
ck('no personal data in the log',not re.search(r'yatming|@gmail|Yiming|NewsLab|12254',txt)); h=re.findall(r'yatming|@gmail|NewsLab|12254|Yiming \w+',rep); au={x for c in cs for x in re.findall(r'Yiming \w+',__import__('build_report').authors(c['key'],c['id_'])+' '+c['id_']['title'])}
ck('no personal data in the report (paper authors named Yiming are listed)',all(x in au for x in h),h)
print('chars',len(rep),'failures',bad); sys.exit(1 if bad else 0)
