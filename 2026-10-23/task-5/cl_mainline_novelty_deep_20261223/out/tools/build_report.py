"""Build the report from the card data files and the hand-written sections. Reads only files under out."""
import io,json,os,sys,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards,locate
R=cards.ROOT; M=os.path.join(R,'records','main')
SC={'1':'范围 1：轨迹预测、运动预测与自动驾驶','2':'范围 2：冻结大模型的上下文选择、检索与文本','3':'范围 3：其他带固定预测器的输入选择','4':'范围 4：预测后处理与统计学'}
def authors(key,i):
    p=os.path.join(R,'fulltext',key,'meta.json'); al=[]
    if os.path.exists(p):
        for k,v in json.load(io.open(p,encoding='utf-8')).get('citation_meta',[]):
            if k in('citation_author','citation_authors'):
                for a in v.split(';'):
                    a=a.strip()
                    if ',' in a: l,f=a.split(',',1); a=(f.strip()+' '+l.strip()).strip()
                    if a and a not in al: al.append(a)
    if al: return '、'.join(al[:3])+(' 等' if len(al)>3 else '')
    return i.get('author','')+' 等（只核对了第一作者）'
def esc(s): return s.replace('|','\\|') if s else s
def ident(c):
    i=c['id_']; idn=(i.get('id') or '').replace('doi:','')
    if idn.startswith('10.'): idn='doi:'+idn
    v=i.get('venue') or ('arXiv' if 'arXiv' in idn else '')
    return '；'.join(x for x in [authors(c['key'],i),str(i.get('year','')),v,idn,'<%s>'%i['url'] if i.get('url') else ''] if x)
def card(c,tag):
    c={**c,**locate.fix(c)}
    L=['#### %s　%s'%(tag,c['id_']['title']),'']
    L.append('- 标识：'+ident(c))
    L.append('- 核实状态：读过正文（存档 `out\\fulltext\\%s`）　领域：%s'%(c['key'],c['field']))
    L.append('- 预测器是否冻结：'+c['fz']); L.append('- 输入侧做法：'+c['i']); L.append('- 输出侧做法：'+c['o'])
    L.append('- 是否共用同一份信息或打分器：'+c['s']); L.append('- 比较目的（转述）：'+c['p']); L.append('- 结果：'+c['r'])
    lv=c['level']+('（%s）'%c['sub'] if c['sub'] else '')
    L.append('- 级别：%s。与第 2 节设定的差别：%s'%(lv,c['d']))
    if c.get('D'): L.append('- 兼有 D 级主张：'+c['D'])
    return L+['']
TI={'zhang2025panicl':'PANICL: Mitigating Over-Reliance on Single Prompt in Visual In-Context Learning','he2026retrievalnotenough':'FreshCast: Timely and Complementary Retrieval for Frozen Time Series Forecasters',
'egusphere2026d393':'Enhancing hydrological hazard early warning: A 60-day streamflow forecasting framework integrating deep learning and process-based modeling',
'hess2025d2023':'Deep-learning-based sub-seasonal precipitation and streamflow ensemble forecasting over the source region of the Yangtze River',
'turmakhan2026cascaded':'Cascaded Retrieval with Cross-Modal Query Refinement for Efficient Visual Document Search','guo2026onlineresidual':'Deploying Embodied Model with Online Residual Imitation',
'tang2026preferenceflow':'PreferenceFlow: Test-Time Guidance of Flow-Matching Robot Policies from Human Interventions','sepsis2026harmon':'A machine learning model for in-hospital mortality prediction in patients with sepsis-related myocardial injury',
'zhou2026qgf':'Test-Time Gradient Guidance of Flow Policies in Reinforcement Learning','safetta2026':'SAFE-TTA: Selective Agreement-Aware Fusion for Enhanced Test-Time Augmentation',
'kang2008koreascience':'Pre- and Post-Processors of Ensemble Streamflow Prediction System（韩文）'}
AU={'zhang2025panicl':'Jiahao Zhang','egusphere2026d393':'Zhijie Liu','hess2025d2023':'Ningpeng Dong','kang2008koreascience':'Tae-Ho Kang'}
def rdx(n):
    p=os.path.join(M,n); return io.open(p,encoding='utf-8').read().strip() if os.path.exists(p) else '（待写：%s）'%n
def special(by,tags):
    '''values computed from the cards, the counts and the search log'''
    import glob,collections
    V={}
    row={l.split('|')[0]:l.rstrip('\n').split('|') for l in io.open(os.path.join(M,'a_rows.txt'),encoding='utf-8') if l.strip()}
    t=['| 编号 | 论文 | 改输入的一侧 | 改输出的一侧 | 数值方向 |','|---|---|---|---|---|']
    for c in by['A']:
        r=row[c['key']]; t.append('| %s | %s（%s，%s） | %s | %s | %s |'%(tags[c['key']],esc(c['id_']['title']),c['id_']['author'],c['id_'].get('year',''),r[1],r[2],r[3]))
    assert set(row)=={c['key'] for c in by['A']},set(row)^{c['key'] for c in by['A']}
    V['ATABLE']='\n'.join(t)
    n=collections.Counter(c['scope'] for c in by['B'])
    for s_ in '1234': V['BN:'+s_]=str(n[s_])
    nm=lambda c:'%s（%s，%s）'%(tags[c['key']],c['id_']['author'],c['id_'].get('year',''))
    near=lambda subs:'；'.join(nm(c) for c in by['B'] if c['sub'] in subs)
    V['NEARC4']=near(('c4 部分',)); V['NEARC2']=near(('缺 c2',))
    a=[c for c in by['B'] if c['sub'] in('缺 c5','缺 c5 的明确问句','c5 部分')]; p5=[c for c in a if c['sub']!='缺 c5']
    V['NEARA']='共 %d 篇，级别后标“缺 c5”或“c5 部分”。其中目的或结论里有相近的话、但没有明确问到的 %d 篇：%s'%(len(a),len(p5),'；'.join(nm(c) for c in p5))
    d=json.load(io.open(os.path.join(M,'denoms.json'),encoding='utf-8'))
    t=['| 范围 | 打开正文 | 本可以做 | 做了 | 其中 A / B | 没有做 |','|---|---|---|---|---|---|']; T=collections.Counter()
    for s_ in '1234':
        o=collections.Counter(d[s_]); did=o['A']+o['B']+o['C']+o['C*']; T.update({'op':o['opened'],'co':o['could'],'did':did,'A':o['A'],'B':o['B']})
        t.append('| %s | %d | %d | %d | %d / %d | %d |'%(SC[s_],o['opened'],o['could'],did,o['A'],o['B'],o['could']-did))
    t.append('| 合计 | %d | %d | %d | %d / %d | %d |'%(T['op'],T['co'],T['did'],T['A'],T['B'],T['co']-T['did'])); V['DENOM']='\n'.join(t)
    q=collections.Counter(); q8=set()
    for f in glob.glob(os.path.join(R,'records','searchlog','*.jsonl')):
        for l in io.open(f,encoding='utf-8'):
            r=json.loads(l)
            if r.get('kind')!='search': continue
            q[str(r.get('scope'))]+=1
            if r.get('who')=='main_recent8w': q8.add(r['query'])
    V['Q:1']=str(q['1']); V['Q8']=str(len(q8))
    import subprocess
    o=subprocess.run([sys.executable,'-I',os.path.join(R,'tools','denoms.py'),'-l'],capture_output=True).stdout.decode('utf-8','replace')
    need=[l.split()[2] for l in o.splitlines() if l.startswith('C*')]
    say={l.split('|')[0]:l.rstrip('\n').split('|')[1] for l in io.open(os.path.join(M,'cstar.txt'),encoding='utf-8') if l.strip()}
    miss=[k for k in need if k not in say]
    if miss: print('CSTAR missing',miss)
    m=json.load(io.open(os.path.join(R,'records','merged.json'),encoding='utf-8')); t=[]; t2=[]
    for k in need+[x for x in say if x not in need]:
        p=next((p for p in m['papers'].values() if k in p['keys']),None)
        if not p or k not in say: continue
        q0=p['opened_by'][0]; i=[x for x in p['ids'] if x][:1]; ti=TI.get(k,p['title']); au=AU.get(k,q0.get('first_author') or '')
        i0=(i[0] if i else ''); i0=('arXiv:'+i0) if re.match(r'^\d{4}\.\d{4,5}$',i0) else i0
        (t if k in need else t2).append('- %s（%s，%s；%s）：%s。'%(ti,au,q0.get('year',''),i0,say[k]))
    V['CSTAR']='\n'.join(t); V['CNONE']='\n'.join(t2); V['UNREAD']=rdx('unread_list.md')
    cat=[l.rstrip('\n').split('|') for l in io.open(os.path.join(M,'a_cat.txt'),encoding='utf-8') if l.strip()]
    ak=[k for c_ in cat for k in c_[1].split()]; assert sorted(ak)==sorted(c['key'] for c in by['A']),set(ak)^{c['key'] for c in by['A']}
    V['ACAT']='\n'.join('- %s：%d 篇，%s'%(c_[0],len(c_[1].split()),'、'.join(sorted(tags[k] for k in c_[1].split()))) for c_ in cat)
    da=[c for c in by['A'] if '直接作答' in (c['sub'] or '')]; V['ASUB:直接作答']=str(len(da)); V['AFIX']=str(len(by['A'])-len(da)-1)
    V['DN']=str(sum(1 for l in 'AB' for c in by[l] if c.get('D')))
    for t_ in ('time','agents','idnote','slips','cites','api'): V[t_.upper()]=rdx(t_+'.md')
    V['QLIST']=rdx('qlist.md'); V['A_NOTE']=rdx('a_note.md'); V['DEPTH']=rdx('depth.md')
    return V
def build():
    cs=cards.load(); by={l:[c for c in cs if c['level']==l] for l in 'ABCD'}
    key=lambda c:(c['scope'],str(c['id_'].get('year','')),c['key'])
    by['A'].sort(key=lambda c:(str(c['id_'].get('year','')),c['key'])); by['B'].sort(key=key)
    assert len(by['C'])<=15 and len(by['D'])<=10,(len(by['C']),len(by['D']))
    tags={}; body=[]
    for n,c in enumerate(by['A'],1): tags[c['key']]='A%02d'%n
    for n,c in enumerate(by['B'],1): tags[c['key']]='B%03d'%n
    for n,c in enumerate(by['C'],1): tags[c['key']]='C%02d'%n
    for n,c in enumerate(by['D'],1): tags[c['key']]='D%02d'%n
    body+=['### A 级（%d 张）'%len(by['A']),'']
    for c in by['A']: body+=card(c,tags[c['key']])
    body+=['### B 级（%d 张）'%len(by['B']),'']
    last=None
    for c in by['B']:
        if c['scope']!=last: last=c['scope']; body+=['**%s**'%SC[last],'']
        body+=card(c,tags[c['key']])
    body+=['### C 级（%d 张，上限 15）'%len(by['C']),'']
    for c in by['C']: body+=card(c,tags[c['key']])
    body+=['### D 级（%d 张，上限 10）'%len(by['D']),'']
    for c in by['D']: body+=card(c,tags[c['key']])
    def rd(n):
        p=os.path.join(M,n); return io.open(p,encoding='utf-8').read() if os.path.exists(p) else '（待写：%s）\n'%n
    V=special(by,tags); NM={c['key']:'%s（%s，%s）'%(tags[c['key']],c['id_']['author'],c['id_'].get('year','')) for l in by for c in by[l]}
    def fill(s):
        def f(m):
            k=m.group(1)
            if k in V: return V[k]
            if k.startswith('#'): return str(len(by[k[1]]))
            if k.startswith('@'): return NM[k[1:]]
            assert k in tags,('unknown key',k); return tags[k]
        return re.sub(r'\{\{([^}]+)\}\}',f,s)
    for k in ('A_NOTE','DEPTH','CSTAR','CNONE','IDNOTE','SLIPS'): V[k]=fill(V[k])
    txt=fill(rd('sec1_answers.md'))+'\n## 二　卡片\n\n'+fill(rd('sec2_note.md'))+'\n'+'\n'.join(body)+'\n'+fill(rd('sec3_unread.md'))+'\n'+fill(rd('sec4_time.md'))
    return txt,by,tags
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else os.path.join(M,'draft_report.md')
    t,by,tags=build(); io.open(out,'w',encoding='utf-8',newline='\n').write(t)
    print({k:len(v) for k,v in by.items()},'chars',len(t),'->',out)
    json.dump(tags,io.open(os.path.join(M,'tags.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
