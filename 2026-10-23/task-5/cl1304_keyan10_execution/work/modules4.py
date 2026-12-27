from context4 import *
import difflib
wanted=set()
t=ast.parse(identify("C12").read_text("utf8"))
for n in ast.walk(t):
 if isinstance(n,ast.Assign) and any(getattr(x,'id','')=='required' for x in n.targets):wanted.update(ast.literal_eval(n.value))
 if isinstance(n,ast.Call) and getattr(n.func,'attr','') in ('add','update') and getattr(n.func.value,'id','')=='required':
    a=ast.literal_eval(n.args[0]);wanted.update(a if isinstance(a,list) else [a])
base={}
for rec in readtsv(identify('Z21')):
 name=rec['deploy_below_code']
 link=rec['existing_reference']
 if link.startswith('B21 / '):f=wanu/'fit241/code'/link.split(' / ')[1]
 elif link.startswith('r3 / '):f=E/'wf142/r3'/link.split(' / ')[1]
 else:f=identify(link)
 assert sha(f)==rec['sha256'],(name,f)
 base[name]=f
for k in 'F38 F41 F42 F43 F44 F45 F46 F47 F68 F75 UU12 UU13 UU14 UU15 C01 C05 C11 C12'.split():
 p=identify(k)
 key=('wfledger/' if p.parent.name=='wfledger' else '')+p.name
 base[key]=p
assert not(wanted-base.keys()),wanted-base.keys()
for k in 'C01 C05 C11 C12'.split():
 p=identify(k)
 assert any(x['file']==p.name and x['r4']==sha(p) for x in readtsv(identify('C13')))
# App uses private authority before phase inserts HERE into sys.path. Require already pinned imports.
# The science code consumes no direct vehicle/date. Keep those fields and verify separately.
uses=[]
for k in ['F50','C11']:
 for n in ast.walk(ast.parse(identify(k).read_text('utf8'))):
    if isinstance(n,ast.Attribute) and getattr(n.value,'id','')=='batch':uses.append((k,n.lineno,n.attr))
assert not {'vehicle','date'} & {x[-1] for x in uses}
tab("wayformer/USES.tsv",[('source','line','Batch_attribute')]+sorted(uses))
print(len(wanted),len(base),base.keys()-wanted)
tab('wayformer/TREE142.tsv',[('relative_to_code','required_by_phase','candidate_on_PC','sha256','status')]+[(name,'yes' if name in wanted else 'extra',str(f),sha(f),'source only; no runtime attestation')for name,f in sorted(base.items())])
old=identify('C05').read_text('utf8')
oldline="        need(type(r['excess']) is int and r['excess']==len(row['candidate_ids']))"
assert old.count(oldline)==1
new=old.replace(oldline,"""        # Only from the independently verified roster projection authorized for this purpose.
        # No inference from the recording id and no vehicle/day parsing heuristic.
        need(all(type(group[f]) is str and bool(group[f].strip()) and group[f]==r[f]
                 for f in ('vehicle','date')))
"""+oldline)
ast.parse(new)
out('wayformer/apply_session_r5.py',new)
out('wayformer/METADATA.diff',''.join(difflib.unified_diff(old.splitlines(keepends=True),new.splitlines(keepends=True),'r4/apply_session.py','r5/apply_session.py')))
print(sha(R/'wayformer/apply_session_r5.py'))
