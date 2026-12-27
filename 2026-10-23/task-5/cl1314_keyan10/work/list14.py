from c14 import *
import ast
def manifest(out):
    first=T/'cl1314_wf_first'
    repl=j(first/'PROPOSED.json')
    rows=[]
    for line in t(z(18)).splitlines():
        d,f=line.split('\t')
        p0=T/f
        assert h(p0)==d
        if f in repl['candidate']:
            assert repl['original'][f]==d
            p0=first/'proposed'/p0.name
            assert h(p0)==repl['candidate'][f]
        rows.append(p0)
    assert len(set(rows))==42
    b=j(RS/'BINDINGS.json')
    assert h(RS/'BINDINGS.json')=='46d8b53b176955e3bcaca47dcc994454d34125cbee4ca342349dd4b156f60099'
    assert b['module']==h(z(16)) and b['addendum']==h(WF)
    for f,d in b['consumer'].items():
        x=T/'cl1308_wf_womd_tables'/f
        assert h(x)==d
        rows.append(x)
    rows.extend([RS/'BINDINGS.json',WF,E,E.with_name(E.name.replace('306','308')),
                 next(T.glob('cl306*'))/'SPEC_CL306_v0_2.md',first/'PROPOSED.json'])
    rows.extend(sorted(first.glob('*.py')))
    rows.extend(sorted((Y/'wf').glob('*.py')))
    assert len(rows)==len(set(rows))
    for x in rows:
        if x.suffix=='.py':ast.parse(t(x),feature_version=9)
    body=''.join(h(x)+'\t'+x.relative_to(T).as_posix()+'\n' for x in rows)
    with out.open('x',encoding='utf8',newline='\n') as f:f.write(body)
    print(out.name,h(out),len(rows))
if __name__=='__main__':manifest(Y/'wf'/sys.argv[1])
