"""PC source tracing only. No project import, site activity, control event or real input."""
import ast, csv, hashlib, io, json, re, zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
def need(test,key):
    if not test:raise ValueError(key)
def sha(b):return hashlib.sha256(b).hexdigest()
def get(p,h):
    b=Path(p).read_bytes()
    print('source',p,sha(b),'expected',h,flush=True)
    need(sha(b)==h,p)
    return b
def txt(b):return b.decode('utf-8-sig').replace('\r\n','\n')
def sequence(name,src,*keywords):
    ix=0
    for key in keywords:
        j=src.find(key,ix)
        need(j>=0,(name,key))
        ix=j+len(key)
        print(name,src.count('\n',0,j)+1,key)
def const(src,name):
    v,=[n.value for n in ast.parse(src).body if isinstance(n,ast.Assign) and
        any(isinstance(x,ast.Name) and x.id==name for x in n.targets)]
    return ast.literal_eval(v)
get('cl1323_keyan10/OWNER_CL1323.txt','68e35102bbe03686a1a1f65547908ad7f3c674613713f0a3be27f6d5cc38c3a0')
get('cl1322_keyan10/SUMMARY_CL1322.md','085591c47758221bb9a7812bc0affd02e3f6b4aea09f52c51c5df4bf4278efd4')
get('cl1307_keyan10/REQUEST_HP_CL1307.md','12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672')
glue=txt(get(D/'server_call.py','b3db8c799479d9800b7cdab9df2b122247ff5ec359673ddcb549fa88de1125de'))
ast.parse(glue,feature_version=(3,10))
B=Path('cl1321_hp_origin/bytes_delta')
spec=json.loads(get(B/'projection.json',const(glue,'PROJECTION')))
get('cl1321_keyan10/work/rhp21c.txt',const(glue,'REVIEW'))
pins=txt(get(B/'T5/cl1312_keyan10/hp/pins.tsv',const(glue,'PINS')))
need(spec['pins']==const(glue,'PINS'),'PC pins')
S={}; roles={}
def overlay(p,h):
    p=p.replace('\\','/')
    if p not in S:
        path=B/'T5'/p if p in spec['files'] else Path(p)
        S[p]=get(path,h)
    need(sha(S[p])==h,p)
    return S[p]
for h,p in csv.reader(pins.splitlines(),delimiter='\t'):overlay(p,h)
for role,ref in spec['modules'].items():
    roles[role]=txt(overlay(ref['path'],ref['sha256']))
need(len(roles)==10 and len(pins.splitlines())==11,'binding')
with zipfile.ZipFile(io.BytesIO(S['cl1312_hp_origin/code_only.zip'])) as z:
    manifest=json.loads(S['cl1312_hp_origin/files.json'])
    need(len(manifest)==51 and z.read('files.json')==S['cl1312_hp_origin/files.json'],'manifest')
    guest={k:z.read(k) for k in manifest}
    need({k:sha(v) for k,v in guest.items()}==manifest,'guest')
    for n in ('entry.py','cl1307_keyan10/hp/controller.py','cl1307_keyan10/hp/dispatch.py',
              'cl1306_keyan10/auto/core/runner.py','cl1306_keyan10/auto/core/policy.py','cl1306_keyan10/auto/core/pair.py'):
        print('guest',n,manifest[n])
dispatch=txt(guest['cl1307_keyan10/hp/dispatch.py'])
sequence('controller',txt(guest['cl1307_keyan10/hp/controller.py']),'def execute(','dispatch(parent.Authority(site))')
sequence('dispatch',dispatch,'run.start_cpu_only(','proc.preflight_result()','interface.barrier(',
         'run.confirm_all_three_historical_checks()', 'run.confirm_mtr06_released_and_lease_241_gpu0()',
         'proc.authorize_device_once()', 'transport.receive(', 'proc.reconcile_terminal(',
         'observe.aggregate(', 'run.commit_restricted_summary_only(', 'run.durable_pending_pc()')
sequence('pair',txt(guest['cl1306_keyan10/auto/core/pair.py']),'def group(', 'O,tags,layout=predict(', 'unit,_,stride=predict(')
sequence('origin_once',roles['activation'],'def origin_once(', 'adapter.compose(', 'exchange(', 'adapter.bind(', 'o.stage(', 'o.invoke(', 'observe()', 'adapter.project(')
sequence('holder',roles['holder_call'],'def before_p(', 'limits18.pre_p(', 'def after_p(', 'phase.continue_once(')
sequence('server_call',glue,'desktop.Desk(','.before_p(', 'raw = registry.commit_prefix(', 'desk.prefix(', 'holder.activated(',
         'pa = registry.commit_continuation(', 'desk.continuation(', 'origin, outer = after_p(', 'holder.attest(', 'registry.receipts(', 'desk.close(', 'registry.finish(')
for p in [*S]:
    if p.endswith('.py'):
        for node in ast.walk(ast.parse(S[p])):
            if isinstance(node,ast.FunctionDef) and node.name in ('check_live_original','authenticate_original','same_original_exchange','commit_prefix','commit_continuation'):
                print('provider definition',p,node.name)
print('No provider can be inferred from consumer methods. No P, PA or real call.')
H=Path('cl1005_multi_object_autobot_dev/heldout_port')
A=Path('cl1294_autobot_service')
C=Path('cl1321_keyan10/candidate')
src=txt(get(A/'SOURCES_CL1294.tsv','1c1f2549b78447c6486d4c4c6ceb958a2ec0dceb5919130cf51de3312e6dad87'))
lookup={r[0]:r[1:3] for r in csv.reader(src.splitlines(),delimiter='\t') if len(r)>=3}
raw={}
for n in ('C03','C07','C08','C10','C13','C15','C18','C34','C37'):
    path,h=lookup[n]
    f=Path(path[3:])
    need(f.is_relative_to(H),f)
    raw[f.name]=txt(get(f,h))
raw['site_entry.py']=txt(get(A/'site_entry.py','3bf2a96d355b878aed0648ec212544f25a2473e1b6b7e636bab97b46f7df8653'))
entry=txt(get(A/'ENTRY_CL1294.diff','20a13c89ef34296e31950bb57841da7100e3cc418a5658f1358d245ef59bbd99'))
get('cl1321_keyan10/work/rhp21.txt','28d3f5fe0c16cf38604e3739f96bd58b12cfcf60448eeb66ef4a19ff3f1d77d1')
listing=txt(get(C/'MANIFEST.sha256','4db96ac07e6ddbfda6ec2578ce757c0287efd763953f6c11e113afbf45f840e0'))
parts={}
for line in listing.splitlines():
    h,path=line.split()
    if path.startswith(('common/','q6/')):parts[Path(path).name]=txt(get(C/path,h))
def apply(src,patch,filename):
    # Use the reviewed builder's unique preimage rule, preserving blank context.
    sections=[s for s in re.split(r'(?m)^--- ',patch)[1:] if s.splitlines()[1]=='+++ candidate/'+filename]
    need(len(sections)==1,filename)
    hunks=re.split(r'(?m)^@@ [^\n]+\n',sections[0])[1:]
    need(hunks,filename)
    for h in hunks:
        rows=h.splitlines()
        pre='\n'.join(x[1:] for x in rows if x.startswith((' ','-')))
        post='\n'.join(x[1:] for x in rows if x.startswith((' ','+')))
        need(src.count(pre)==1,(filename,pre[:56]))
        src=src.replace(pre,post,1)
    ast.parse(src,feature_version=(3,10))
    return src
common={k:apply(raw[k],entry,k) for k in ('ho_label.py','provider.py','ho_common.py','make_config.py','ho_evidence.py')}
common.update({'site_entry.py':raw['site_entry.py'],'ho_core.py':raw['ho_core.py']})
for k in ('ho_label.py','ho_common.py','site_entry.py'):common[k]=apply(common[k],parts['Q6_21.diff'],k)
for k in ('gain20.py','tables21.py'):common[k]=parts[k]
need(set(('gain20.py','tables21.py'))<=set(const(common['ho_common.py'],'LABEL_FILES')),'label code')
label=common['ho_label.py']
need(label.count('reader.read(pop.keys)')==label.count('R.accounting.start(')==label.count('tables21.q6(')==1,'one pass')
sequence('assembled ho_label',label,'R.accounting.start(', 'R.accounting.link_reader(', 'reader.read(pop.keys)',
          'loss, tab, reg = registered_tables(', '!= 24:', 'RESULTS_MAIN.json','provider.retain(', 'MAIN_SEAL.json',
          'R.main_sealed = True','check_donor_ratio','if not all(identical.values())','R.main_sealed and R.session.phase',
          'gain20.heldout(pop,loss,reg)', 'RESULTS_DESCRIPTIVE.json','tables21.q6(reg,split20)',
          'descriptive_written','single_swap_exploratory','res = {f:', 'RESULTS_DESCRIPTIVE.json','DONE.json','STOP.json')
sequence('assembled evidence',common['ho_evidence.py'],'results_descriptive_sha256','RESULTS_DESCRIPTIVE.json','POST_EXIT.json')
sequence('site',common['site_entry.py'],'def enter_reader(', 'runtime.verify_permissions(', 'runtime.verify_immutable_bundle(', 'ho_label.main(')
sequence('tables',common['tables21.py'],'def q6(', "reg['S-N6']", "return layout('Q6',SEEDS,split,d,True)")
sequence('config',common['make_config.py'],'U.LABEL_FILES',"cfg['code']")
rows=['variant\tfile\tLF_sha256_of_projected_source_only']
for branch in ('AC','OFF'):
    chosen=common.copy()
    for k in ('ho_reader.py','make_release.py','scene.py'):
        chosen[k]=apply(raw[k],parts['Q6_'+branch+'.diff'],k)
    purpose=const(chosen['site_entry.py'],'EXTENDED' if branch=='AC' else 'BASE')
    for k in ('ho_reader.py','make_release.py','scene.py'):
        need(const(chosen[k],'PURPOSE_HELDOUT' if k=='ho_reader.py' else 'PURPOSE')==purpose,(branch,k))
    for k,v in sorted(chosen.items()):
        ast.parse(v,feature_version=(3,10))
        rows.append('\t'.join((branch,k,sha(v.encode()))))
print('text only, both unselected',len(rows)-1)
table=('\n'.join(rows)+'\n').encode()
with (D/'records/Q6_SOURCE_MAP.tsv').open('xb') as stream:stream.write(table)
print('Q6_SOURCE_MAP',sha(table))
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with src.open('rb') as stream:
    for line in stream:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        z=json.loads(line)
        if z.get('ordinal',0)<5088 or z.get('type')!='response_item' or z['payload'].get('type')!='custom_tool_call':continue
        q=z['payload'].get('input','')
        print('tool',z['ordinal'],sha(q.encode()),re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q))
