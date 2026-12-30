"""No program import or data access. Emit software identities, code line numbers and comparison booleans."""
from pathlib import Path, PurePosixPath
import ast
import hashlib
import re

T5=Path(__file__).resolve().parents[3]
U=T5/'cl_mainline_coord_resume_20261226/takeover'
N=T5/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n'
D=T5/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n'
AB=T5/'cl436_womd_reader_implementation/s12/records/p12_29h'
P=T5/'cl1329_keyan11'
R=P/'ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
CL=T5/'cl250_womd_eval_ledger_forward'
A=T5/'cl279_womd_analysis_port/port'
W=T5/'cl1328_wf_origin/p12_29h'
names={
 'nd':N/'reference_n.py','dt':D/'REQUEST_DENSE_29N_01.sh',
 'parent':R/'parent30.py','base':P/'b2_1226/b2_item4b_01.py','g':P/'four_tables_28g/job_g.py',
 'ab':AB/'autobot_p12.py','adapt':A/'adapters.py','window':CL/'window_candidates_cl250.py',
 'build':CL/'prepare_inputs_cl250.py','wf':W/'wire29h.py','prim':R/'primitives.py',
 'r9':R/'r9_input.py','read':N/'reader_n.py','pre':N/'preflight_n.py'}
def eq(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want:
        raise AssertionError(label)
def sha(b):
    return hashlib.sha256(b).hexdigest()
for stem in ('DISPATCH_PRIMARY_29N','PRIMARY_BIND_AND_PREP_29N','P12_WOMD_29A_EVIDENCE'):
    lines=(U/('CLAIMS_'+stem+'.txt')).read_text(encoding='utf8').splitlines()
    eq(stem+'.receipt',sha((U/(stem+'.md')).read_bytes()),lines[1].split()[-1])
    eq(stem+'.result',lines[-1],'RESULT: PASS')
data={k:p.read_bytes() for k,p in names.items()}
nodes={}
for k,b in data.items():
    print(k,'software',names[k].relative_to(T5).as_posix(),sha(b))
    text=b.decode('utf-8-sig')
    if k=='dt':
        text='\n'*4+'\n'.join(text.splitlines()[4:-1])
    nodes[k]=ast.parse(text)
def single(seq):
    a,=seq
    return a
def value(key,name):
    return single([n.value for n in nodes[key].body if isinstance(n,ast.Assign)
       and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id==name])
def lit(key,name):
    return ast.literal_eval(value(key,name))
def pin(x):
    return type(x) is str and re.fullmatch('[0-9a-f]{64}',x) is not None
def same(x,y):
    return pin(x) and pin(y) and x==y
def closed(d):
    return isinstance(d,ast.Call) and isinstance(d.func,ast.Name) and d.func.id=='dict' and not d.args and all(a.arg for a in d.keywords)
def exact(d):
    return closed(d) and tuple(a.arg for a in d.keywords)==(
        'window_id','scenario_id','superset_index','status','meta_file','npz_file',
        'meta_sha256','npz_sha256','native','deletion','replacement','order')
def expr(raw):
    return ast.parse(raw,mode='eval').body
eq('equal test-only constants',same('a'*64,'a'*64),True)
eq('mutated test-only constant',same('a'*64,'a'*63+'b'),False)
eq('explicit fixture row',closed(expr('dict(w=sid)')),True)
eq('spread fixture row',closed(expr('dict(w=sid,**other)')),False)
cl=single([n for n in ast.walk(nodes['build']) if isinstance(n,ast.Assign) and n.lineno==194])
eq('producer row at 194',exact(cl.value),True)
print('CLOSED_ROW',','.join(t.arg for t in cl.value.keywords))
print('FIELD_INPUTS',','.join(ast.unparse(t.value) for t in cl.value.keywords))
row=single([n for n in ast.walk(nodes['window']) if isinstance(n,ast.Assign) and n.lineno==179])
eq('separate stage0 row at 179',closed(row.value),True)
print('STAGE0_ROW',','.join(t.arg for t in row.value.keywords))
print('STAGE0_HAS_REQUIRED_KEYS',{'roster','pose','anchor','window_id','actions'} <= {k.arg for k in row.value.keywords})
nd=lit('nd','REFERENCE')['INPUTS']
pa=lit('parent','INPUTS')
base=PurePosixPath(ast.literal_eval(value('dt','H').args[0]))
for role,dname,ref,dr in [('native','NATIVE','roster','INDEX'),('cache','CACHE','cache_sha','CACHE_SHA'),('features','FEATURES','features_sha','FEATURES_SHA')]:
    path_expr=value('dt',dname)
    eq('path expression '+role,isinstance(path_expr,ast.BinOp) and isinstance(path_expr.op,ast.Div) and
       isinstance(path_expr.left,ast.Name) and path_expr.left.id=='H',True)
    path=str(base/ast.literal_eval(path_expr.right))
    eq('role pins formatted '+role,all(pin(v) for v in (nd[ref],pa[ref],lit('dt',dr))),True)
    print('REFERENCE',role,'PATHS_EQUAL',nd[role]==pa[role]==path,'PINS_EQUAL',
          same(nd[ref],pa[ref]) and same(pa[ref],lit('dt',dr)))
print('AB_ADAPTER_WRITER_MATCH',same(lit('ab','FEATURE_WRITER'),sha(data['adapt'])))
print('CL279_WOMD_CACHE_PIN_MATCH',same(lit('adapt','WOMD_CACHE_SHA'),nd['cache_sha']))
for k in ('base','g'):
    print('K31',k,'PATH_MATCH',lit(k,'K31')==nd['features'],'PIN_MATCH',same(lit(k,'K31_SHA'),nd['features_sha']))
print('WF_HIST_SCHEMA',lit('wf','BASE'))
print('END STATIC REFERENCES. No file attestation.')
