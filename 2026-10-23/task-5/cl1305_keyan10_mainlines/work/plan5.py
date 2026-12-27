from context5 import *
import ast,collections
src=readtsv(identify('UU17'));tbl=[('relative_to_code','phase_required','candidate_on_PC','sha256','previous_sha256','status')]
imports=[('file','line','kind','module','binding')]
keys={r['relative_to_code'] for r in src}
assert len(keys)==len(src)==39 and sum(r['required_by_phase']=='yes' for r in src)==38
for rec in src:
    k=rec['relative_to_code'];prev=rec['sha256']
    p=Path(rec['candidate_on_PC'])
    assert sha(p)==prev
    if k=='apply_session.py':
        assert p==identify('C05')
        p=identify('UU20')
    changed=sha(p)!=prev
    assert changed==(k=='apply_session.py')
    tbl.append((k,rec['required_by_phase'],str(p),sha(p),prev,'reviewed path r5 candidate' if changed else 'unchanged PC only'))
    for node in ast.walk(ast.parse(p.read_text('utf-8-sig'))):
        def add(q,kind):
            val=q.split('.')[0]
            status='in candidate' if val+'.py' in keys or val+'/__init__.py' in keys else 'bind runtime or resolve'
            imports.append((k,node.lineno,kind,q,status))
        if isinstance(node,ast.Import):
            for t in node.names:add(t.name,'import')
        elif isinstance(node,ast.ImportFrom):
            add('.'*node.level+(node.module or ''),'from')
        elif isinstance(node,ast.Call) and getattr(node.func,'attr','') in ('import_module','spec_from_file_location','run_path','exec_module'):
            add(node.func.attr,'dynamic')
tab('wf142/TREE142_r5.tsv',tbl);tab('wf142/IMPORTS.tsv',imports)
print(len(imports)-1,sorted(set(t[3] for t in imports[1:] if t[4]!='in candidate'))[:75])
n=3299254;w=5845;g=4096
d=[('case','disk','free','leave','train','temp','meta','round_upper','max_actions_per_seed','min_disk0','max_disk0','balanced_target','headroom_if_target_B')]
cases=[('relay0202',63679000000,58453000000),('snapshot0211',63676489728,65212108800)]
for name,left,right in cases:
    v=[(left,30000000000,1050000000,250000000,150000000,3*5858*(g-1)),(right,30000000000,0,250000000,150000000,3*5858*(g-1))]
    balance=[r[0]-sum(r[1:]) for r in v]
    c=[b//(w*3) for b in balance]
    lo=max(0,n-c[1]);hi=min(n,c[0])
    target=min(hi,max(lo,(n+c[0]-c[1])//2))
    for i,x in enumerate(v):
        a=n-target if i else target
        d.append((name,i,*x,c[i],lo,hi,a,balance[i]-a*w*3))
tab('dense/DISK.tsv',d)
for r in d:print(r)
print(3*36854*5809)
