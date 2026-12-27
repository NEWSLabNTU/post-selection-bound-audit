# -*- coding: utf-8 -*-
import io,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p=os.path.join(R,'tools','build_report.py'); s=io.open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r("    V['QLIST']=rdx('qlist.md');","""    cat=[l.rstrip('\\n').split('|') for l in io.open(os.path.join(M,'a_cat.txt'),encoding='utf-8') if l.strip()]
    ak=[k for c_ in cat for k in c_[1].split()]; assert sorted(ak)==sorted(c['key'] for c in by['A']),set(ak)^{c['key'] for c in by['A']}
    V['ACAT']='\\n'.join('- %s：%d 篇，%s'%(c_[0],len(c_[1].split()),'、'.join(sorted(tags[k] for k in c_[1].split()))) for c_ in cat)
    da=[c for c in by['A'] if '直接作答' in (c['sub'] or '')]; V['ASUB:直接作答']=str(len(da)); V['AFIX']=str(len(by['A'])-len(da)-1)
    V['DN']=str(sum(1 for l in 'AB' for c in by[l] if c.get('D')))
    for t_ in ('time','agents','idnote','slips'): V[t_.upper()]=rdx(t_+'.md')
    V['QLIST']=rdx('qlist.md');""")
r("""    txt=fill(rd('sec1_answers.md'))""","""    for k in ('A_NOTE','DEPTH','CSTAR','CNONE'): V[k]=fill(V[k])
    txt=fill(rd('sec1_answers.md'))""")
io.open(p,'w',encoding='utf-8',newline='\n').write(s); print('build ok')
