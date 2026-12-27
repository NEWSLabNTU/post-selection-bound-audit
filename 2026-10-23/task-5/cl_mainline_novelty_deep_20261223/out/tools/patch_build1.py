# -*- coding: utf-8 -*-
import io
p='records/main/sec1_answers.md'; s=io.open(p,encoding='utf-8').read()
if 'fentazi2026audit' not in s:
    s=s.replace('- {{yoro2026reprogram}}（2026）：主张先弄清','- {{fentazi2026audit}}（Fentazi，2026）：建议评测时间序列的测试时适配方法时，必须带上闭式的输出修正作基线。\n- {{lindas2025wind}}（Lindas，2025）：讨论风电预报的后处理该放在哪一步，依据 Phipps 等人的结果和自己未列出的实验，只修输出。\n- {{kit1000084411}}（Ehret，2012）：观点文章，批评对气候模型输出做偏差订正；文中指出，按同样的理由，合乎逻辑的一步是只修正水文模型的结果。\n- {{yoro2026reprogram}}（2026）：主张先弄清')
    s=s.replace('- {{kit1000084411}}（Ehret，2012）：批评对气候模型输出做偏差订正这一做法本身。\n\n其余见 D 级卡片。','- {{hardt2016equality}}（Hardt，2016）：主张先投入更好的特征和数据，做不到时才用输出后处理。\n\n')
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
p='tools/build_report.py'; s=io.open(p,encoding='utf-8').read()
if 'def special' not in s:
    s=s.replace("def build():","""def rdx(n):
    p=os.path.join(M,n); return io.open(p,encoding='utf-8').read().strip() if os.path.exists(p) else '（待写：%s）'%n
def special(by,tags):
    '''values computed from the cards, the counts and the search log'''
    import glob,collections
    V={}
    row={l.split('|')[0]:l.rstrip('\\n').split('|') for l in io.open(os.path.join(M,'a_rows.txt'),encoding='utf-8') if l.strip()}
    t=['| 编号 | 论文 | 改输入的一侧 | 改输出的一侧 | 数值方向 |','|---|---|---|---|---|']
    for c in by['A']:
        r=row[c['key']]; t.append('| %s | %s，%s | %s | %s | %s |'%(tags[c['key']],c['id_']['author'],c['id_'].get('year',''),r[1],r[2],r[3]))
    assert set(row)=={c['key'] for c in by['A']},set(row)^{c['key'] for c in by['A']}
    V['ATABLE']='\\n'.join(t)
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
    t.append('| 合计 | %d | %d | %d | %d / %d | %d |'%(T['op'],T['co'],T['did'],T['A'],T['B'],T['co']-T['did'])); V['DENOM']='\\n'.join(t)
    q=collections.Counter(); q8=set()
    for f in glob.glob(os.path.join(R,'records','searchlog','*.jsonl')):
        for l in io.open(f,encoding='utf-8'):
            r=json.loads(l)
            if r.get('kind')!='search': continue
            q[str(r.get('scope'))]+=1
            if r.get('who')=='main_recent8w': q8.add(r['query'])
    V['Q:1']=str(q['1']); V['Q8']=str(len(q8))
    V['QLIST']=rdx('qlist.md'); V['A_NOTE']=rdx('a_note.md'); V['DEPTH']=rdx('depth.md')
    return V
def build():""")
    s=s.replace("    def fill(s):\n        def f(m):\n            k=m.group(1)\n","    V=special(by,tags)\n    def fill(s):\n        def f(m):\n            k=m.group(1)\n            if k in V: return V[k]\n")
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
print('ok')
