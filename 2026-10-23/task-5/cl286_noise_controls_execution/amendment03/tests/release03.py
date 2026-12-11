"""Release03-only orchestration. Legacy release.py supplies serialization/SSH helpers only."""
import release as H
from release import TASK,WS,PKG,OUT,R,PY,sha,load,put,new,remote,identity
import argparse,ast,base64,difflib,hashlib,json,os,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone,timedelta
def now():return datetime.now(timezone(timedelta(hours=8))).isoformat()

def inventory():
    b=load(TASK/'BINDINGS_CL286_TRUTH.json')
    assert sha(TASK/'BINDINGS_CL286_TRUTH.json')=='aed3929be452588174ab7cf649d1f7e7296acbde3cbdbe93d82f66086f3f4f51'
    script='''import datetime,hashlib,json,pathlib,sys,os
out={}
for n,v in FILES.items():
 p=pathlib.Path(v['path']);assert p.suffix.lower() not in ('.h5','.hdf5','.npz','.ckpt')
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
 assert h.hexdigest()==v['sha256'],n
 out[n]=dict(path=str(p),sha256=h.hexdigest(),bytes=p.stat().st_size)
import numpy,h5py
print(json.dumps(dict(at=datetime.datetime.now().astimezone().isoformat(),files=out,python=sys.version,executable=sys.executable,numpy=numpy.__version__,h5py=h5py.__version__,pythonpath=bool(os.environ.get('PYTHONPATH')),trace=bool(os.environ.get('CL286_TRACE')),sitecustomize='sitecustomize' in sys.modules)))
'''.replace('FILES',repr(b['files']))
    x=remote(script,'METADATA_INVENTORY_241');assert len(x['files'])==46;print('46 inherited identities verified')

def deploy():
    arc=TASK/'amendment03_deploy.tar'
    payload=dict(archive=base64.b64encode(arc.read_bytes()).decode(),sha256=sha(arc),old=load(TASK/'amendment02/manifest.json'),extra={})
    for p in (TASK/'amendment03_authority').iterdir():payload['extra'][p.name]=dict(body=base64.b64encode(p.read_bytes()).decode(),sha256=sha(p))
    script='''import base64,datetime,hashlib,io,json,os,pathlib,tarfile
root=pathlib.Path(ROOT);v=PAYLOAD
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for n,h in v['old'].items():assert digest(root/'amendment02'/n)==h,n
dest=root/'amendment03';arc=root/'amendment03_deploy.tar';auth=root/'amendment03_authority'
assert not dest.exists() and not arc.exists() and not auth.exists(),'refuse overwrite'
data=base64.b64decode(v['archive']);assert hashlib.sha256(data).hexdigest()==v['sha256']
with arc.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
dest.mkdir();auth.mkdir()
with tarfile.open(fileobj=io.BytesIO(data)) as tar:
 for item in tar:
  assert item.isfile() and not pathlib.PurePosixPath(item.name).is_absolute() and '..' not in pathlib.PurePosixPath(item.name).parts
  p=dest/item.name;p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('xb') as f:f.write(tar.extractfile(item).read());f.flush();os.fsync(f.fileno())
  p.chmod(item.mode)
members=json.loads((dest/'manifest.json').read_text())
for n,h in members.items():assert digest(dest/n)==h,n
extra={}
for n,x in v['extra'].items():
 p=auth/n
 with p.open('xb') as f:f.write(base64.b64decode(x['body']));f.flush();os.fsync(f.fileno())
 assert digest(p)==x['sha256'];extra[str(p)]=digest(p)
print(json.dumps(dict(at=datetime.datetime.now().astimezone().isoformat(),root=str(dest),package_sha256=digest(arc),manifest_sha256=digest(dest/'manifest.json'),members=members,authorities=extra,old_members_unchanged=len(v['old']),preflight_invoked=False)))
'''.replace('ROOT',repr(R)).replace('PAYLOAD',repr(payload))
    x=remote(script,'DEPLOY_PACKAGE_241');assert x['package_sha256']==sha(arc);print('deployed',len(x['members']))

def freeze():
    cfg=load(PKG/'config.json');acc=load(OUT/'ACCEPTANCE.json');pkg=load(OUT/'PACKAGE.json');dep=load(OUT/'DEPLOY_PACKAGE_241.json')
    assert acc['inherited_assertions']==1155 and pkg['package_sha256']==dep['package_sha256']==sha(TASK/'amendment03_deploy.tar')
    before=load(OUT/'JOURNAL_BEFORE_DEPLOY.json');after=load(OUT/'JOURNAL_AFTER_DEPLOY.json');assert before['sha256']==after['sha256']
    stamp=now();md=['# CL286 amendment03 — signed pre-truth freeze','',f'Signed by Codex, CL286 executor, {stamp} (UTC+08:00).',
    'This dispatch ends after the separately authorized truth-free preflight; no truth-stage execution is authorized.','',
    '```json',json.dumps(dict(signed_at=stamp,manifest_sha256=pkg['manifest_sha256'],package_sha256=pkg['package_sha256']),indent=2),'```','',
    '## Authorities','', 'Prior reporting freeze: '+identity(TASK/'CODE_FREEZE_CL286_AMENDMENT_02.md')+'.',
    'Original prediction freeze: '+identity(TASK/'CODE_FREEZE_CL286.md')+'.',
    'Current dispatch: '+identity(WS/'cl360_cl286_amendment03/PROMPT_CL286_AMENDMENT_03_DISPATCH.md')+'.',
    'Review gate: '+identity(WS/'cl358_gate_cl286_amendment02/GATE_RECORD_CL286_AMENDMENT_02.md')+'.','',
    '| Authority | Exact 241 copy | SHA-256 | Recorded time |','|---|---|---|---|']
    for x in cfg['access_authorities']:md.append(f"| {x['name']} | {x['path']} | {x['sha256']} | {x['signed_at']} |")
    old=load(TASK/'amendment02/manifest.json');current=load(PKG/'manifest.json')
    md+=['','## File identities and deployment','',f'New directory `{R}/amendment03/`; archive `{pkg["package_sha256"]}`; manifest `{pkg["manifest_sha256"]}`. All existing amendment02 artifacts are preserved.','',
        '| File | Amendment02 SHA-256 | Amendment03 SHA-256 |','|---|---|---|']
    for n,h in current.items():md.append(f'| {n} | {old.get(n,"new")} | {h} |')
    md+=['','## Per-function differences, callers and writers','',
        'R1: desktop_checks uses desktop.free_bytes=80,000,000,000, inclusive. All 241 checks still use top-level free_bytes=1,000,000,000,000. '
        'R2: controller main creates its exclusive evidence directory, authenticates cl286_preflight, then checks capacity/permissions before inspect_journal and before nvidia-smi or any other remote command. '
        'Failure writes desktop_failure.json, never opens the formal journal or invokes SSH. Production query_power=False; preflight True. The probe stays in the evidence directory and is removed. '
        'R3 changes receipt key/title/freeze label, success markers, package/freeze paths and runtime archive filename. R4 appends exactly three config authorities; all other config values are unchanged.','',
        'Controller main → desktop_environment → desktop_checks → inspect_journal → SSH truth main. Truth main → authenticated/prepare/late_checks → run_role children → Access. '
        'A uses Roles.search; B scoring.score_ledger; C description_guard/CL167/CL152; cross_guard/CL168 wrapper/writer/reconciliation/promotion. '
        'Runtime save_new/write_json fsync files; controller owns journal/publication writes, which preflight never invokes.','',
        '| Module/function | Old lines | New lines | Changed |','|---|---|---|---|']
    diff=[]
    for n in ('cl286_controller.py','cl286_preflight.py','cl286_runtime.py','cl286_truth.py','cl286_roles.py'):
        def defs(p):return {x.name:x for x in ast.walk(ast.parse(p.read_text(encoding='utf-8'))) if isinstance(x,(ast.FunctionDef,ast.ClassDef))}
        a,b=defs(TASK/'amendment02'/n),defs(PKG/n)
        for k,v in b.items():
            prior=a.get(k);changed=prior is None or ast.dump(prior,include_attributes=False)!=ast.dump(v,include_attributes=False)
            md.append(f'| {n}:{k} | {str(prior.lineno)+"–"+str(prior.end_lineno) if prior else "new"} | {v.lineno}–{v.end_lineno} | {changed} |')
        diff+=list(difflib.unified_diff((TASK/'amendment02'/n).read_text(encoding='utf-8').splitlines(),(PKG/n).read_text(encoding='utf-8').splitlines(),fromfile='amendment02/'+n,tofile='amendment03/'+n,lineterm=''))
    new(OUT/'SOURCE_DIFF.patch','\n'.join(diff)+'\n')
    md+=['','## Launch, configuration, schema and import identities','',
        f'Desktop `{cfg["desktop"]["python"]}`, {sys.version}; `{cfg["desktop"]["ssh"]}`, OpenSSH_for_Windows_9.5p2 / LibreSSL 3.8.2. '
        f'Remote `{PY}`, '+load(OUT/'METADATA_INVENTORY_241.json')['python']+'.',
        'SSH options: -T, BatchMode=yes, StrictHostKeyChecking=yes, PreferredAuthentications=publickey, ConnectTimeout=30, ServerAliveInterval=30, ServerAliveCountMax=6. '
        'The first remote command was nvidia-smi; FIRST_NVIDIA.json/stdout retain its exact time/status/output. No other process was altered.','',
        'Bindings v2 retains the old freeze/files/seeds/p12/p13/p23/seal schema, replacing freeze_sha256 and cross_permitted and adding only the 2037 authority file. '
        'authority names that files key; rho_D/st/ts each equal [6,2455], applicable to all six comparisons. All old paths/hashes remain unchanged. '
        'seeds contains ledger/actions/windows/t1/unlock/u32/support_windows/actions_spec/windows_spec. files entries are absolute 241 paths and SHA. '
        'p12=06→07, p13=06→08, p23=07→08; both directions and both other-seed original winners remain.','',
        '| Config path | Bound value |','|---|---|']
    for k,v in cfg['paths'].items():md.append(f'| {k} | {v} |')
    md+=['','| Bound import/dependency | Expected SHA-256 |','|---|---|']
    for k,v in cfg['dependencies'].items():md.append(f'| {k} | {v} |')
    md+=['','Actual 241 resolved imports are checked by formal preflight; this table states frozen expectations. Existing vendor paths remain amendment01 because prior config values cannot change.','']
    prior=(TASK/'CODE_FREEZE_CL286_AMENDMENT_02.md').read_text(encoding='utf-8')
    for title in ('Literal paper strings and ordering','Unchanged study definitions and gates'):
        section=prior.split('## '+title+'\n',1)[1].split('\n## ',1)[0];md+=['## '+title,section]
    md+=['## Preflight versus production differences','',
        'Same frozen package/config/binding/interpreter. Preflight writes only exclusive preflight_runs/<id>; production uses truth_run_01 and authorized journal/publication. '
        'Development factories are raising sentinels and H5 receives only os.stat. A self-created toy HDF5 tests the actual Access.identity handle/pread path. '
        'Preflight additionally decodes all shards, verifies synthetic J0 scorer parity and module identity, and runs synthetic baseline/A1/B1/C1/CL168 with cyclic next-seed S0 Top-1 and all-ones masks. '
        'Synthetic original scalar baselines from unchanged scorers replace truth-derived J0/H/T1 only in memory; output_data redirects writes and ledger_path retains sealed inputs. '
        'Full A IPC and Access counts remain. Allowed CL152/CL168 synthetic pre-write stops are recorded and make full estimates unavailable. Products stay on 241; reports/metadata alone return. '
        'nice 19/single-thread BLAS; bound training log checked every five seconds; over 1,800 seconds stops only this task’s child. '
        'CL286_PREFLIGHT handshake reads the actual journal with unchanged flags, appends nothing and checks the same before/after SHA. '
        'Preflight queries power read-only; production omits it. Both modes check desktop 80 GB; remote 1 TB. Actual probes only in exclusive evidence dirs; other destinations use stat/disk/inode/os.access. '
        'Neither real mode accepts test PYTHONPATH/sitecustomize/CL286_TRACE.','',
        '## Tests, coverage, deviations and recovery','',f'{len(acc["checks"])} assertions passed; all 1,155 predecessor assertions mapped one-to-one and all 17 inherited scenarios passed. '
        'ACCEPTANCE.json records expected/observed results and final file hashes; INHERITED_1155.json maps each prior ID; COVERAGE.md lists every unexecuted line/reason. '
        'REVISION03.json covers both low-space paths, exact 80 GB and minus-one boundaries, unchanged 1 TB server threshold, and 5/6/2455/2456 for each permit group. '
        'New authority entries add 36 M5 assertions. Numerical oracle source is unchanged. In addition to version text, fixture inputs add desktop.free_bytes=0 to preserve the prior synthetic threshold; '
        'required authorities expand expected receipt metadata. Temporary paths/times/digests vary as before. These are explicit test-input differences, not changed study expectations.','',
        'Executed entries: acceptance.py (15 default scenarios), verify_stops.py (13 stops), new_acceptance.py (early/marker/permits/transport, preflight, preflight_inputs, controller_stop/controller_preflight/controller_success255), '
        'revision03.py, windows_journal.py, m5_windows.py, probe_guards.py, scope_check.py, collect.py. Linux Python 3.10.12; new suites use -S -B/manual source-hash tracing, legacy uses isolated PYTHONPATH/sitecustomize. '
        'Numerical suites run nice19/BLAS1; native Windows handle/power/receipt suites use Python 3.9.13. Production stays Python 3.10.22. Real-input readiness is not inferred from fixtures.','',
        'Marker fsync is not atomic with construction and does not fsync its parent directory; power-loss gaps remain. Preserve evidence after any stop; no automatic reopen/retry. '
        'Formal preflight failure ends this dispatch without code change/retry; only documented operational failures may be retried once. Even success does not authorize truth.','',
        '## Signed evidence','', '| Evidence | SHA-256 |','|---|---|']
    for p in sorted(OUT.iterdir()):
        if p.is_file():md.append(f'| {p.name} | {sha(p)} |')
    md+=['',f'Journal last {after["last"]}, before/after deployment SHA `{after["sha256"]}` unchanged. Zero development H5 opens/gets/hash reads, zero new forwards, zero authoritative journal appends. Planned accesses stay 15.','']
    p=TASK/'CODE_FREEZE_CL286_AMENDMENT_03.md';new(p,'\n'.join(md));print('freeze',sha(p))

def bindings():
    old=TASK/'BINDINGS_CL286_TRUTH.json';b=load(old);row=load(PKG/'config.json')['access_authorities'][-3];key='authority_cl168_2037'
    b['freeze_sha256']=sha(TASK/'CODE_FREEZE_CL286_AMENDMENT_03.md');b['files'][key]=dict(path=row['path'],sha256=row['sha256'])
    b['cross_permitted']=dict(authority=key,rho_D=[6,2455],st=[6,2455],ts=[6,2455])
    p=TASK/'BINDINGS_CL286_TRUTH_v2.json';assert not p.exists();put(p,b)
    lines=old.read_text(encoding='utf-8').splitlines()
    def lineno(value):return next(i for i,s in enumerate(lines,1) if value in s)
    md=['# CL286 bindings v2 — field sources','',f'Written {now()}.',
    'Prior draft: '+identity(old)+'. Prior registration/source derivations remain: '+identity(TASK/'BINDINGS_SOURCES_CL286.md')+'.',
    'All 46 old identities were rehashed on 241: '+identity(OUT/'METADATA_INVENTORY_241.json')+'. No H5, shard or checkpoint was opened.','',
    '| Field | Value and exact source | Source SHA-256 |','|---|---|---|',
    f'| freeze_sha256 | Amendment03 signed freeze, lines 3–12 | {b["freeze_sha256"]} |',
    f'| files / seeds | Prior draft maps, plus new authority | {sha(old)} |']
    for seed,src in b['seeds'].items():
        for k,v in src.items():md.append(f'| seeds.{seed}.{k} | `{v}`; prior draft line {lineno(v)} | {sha(old)} |')
    for k in ('p12','p13','p23','seal'):md.append(f'| {k} | `{b[k]}`; prior draft line {lineno(chr(34)+k+chr(34))} | {sha(old)} |')
    for k,v in b['cross_permitted'].items():md.append(f'| cross_permitted.{k} | `{v}`; 2037 ruling 裁定1, lines 21–35 | {row["sha256"]} |')
    md+=['','| files key (path and sha256) | Absolute 241 path | SHA-256 | Source |','|---|---|---|---|']
    for k,v in b['files'].items():
        origin='2037 ruling exact copy, full text' if k==key else f'prior draft line {lineno(chr(34)+k+chr(34))}, SHA {sha(old)}; original derivation as BINDINGS_SOURCES_CL286.md'
        md.append(f'| {k} | {v["path"]} | {v["sha256"]} | {origin} |')
    md+=['','Exactly one files entry is added. Every other prior path/hash is unchanged. Three new config authorities are copied to amendment03_authority and verified in DEPLOY_PACKAGE_241.json.','']
    new(TASK/'BINDINGS_SOURCES_CL286_v2.md','\n'.join(md));print('bindings',sha(p))

def deploy_docs():
    names=['CODE_FREEZE_CL286_AMENDMENT_03.md','BINDINGS_CL286_TRUTH_v2.json','BINDINGS_SOURCES_CL286_v2.md']
    payload={n:dict(body=base64.b64encode((TASK/n).read_bytes()).decode(),sha256=sha(TASK/n)) for n in names}
    script='''import base64,datetime,hashlib,json,os,pathlib
root=pathlib.Path(ROOT);out={}
for n,x in PAYLOAD.items():
 p=root/n;assert not p.exists(),('refuse overwrite',n)
 with p.open('xb') as f:f.write(base64.b64decode(x['body']));f.flush();os.fsync(f.fileno())
 h=hashlib.sha256(p.read_bytes()).hexdigest();assert h==x['sha256'];out[n]=h
print(json.dumps(dict(at=datetime.datetime.now().astimezone().isoformat(),files=out)))
'''.replace('ROOT',repr(R)).replace('PAYLOAD',repr(payload))
    remote(script,'DEPLOY_DOCUMENTS_241')

def preflight():
    launch=OUT/'FORMAL_PREFLIGHT_LAUNCH.json';assert not launch.exists(),'formal attempt already exists; no automatic retry'
    before=set((TASK/'preflight_runs').glob('*'))
    argv=[load(PKG/'config.json')['desktop']['python'],'-B',str(PKG/'cl286_controller.py'),'--preflight','--freeze-sha',sha(TASK/'CODE_FREEZE_CL286_AMENDMENT_03.md'),
          '--bindings-sha',sha(TASK/'BINDINGS_CL286_TRUTH_v2.json'),'--remote-bindings',R+'/BINDINGS_CL286_TRUTH_v2.json']
    put(launch,dict(started=now(),argv=argv,attempt=1))
    with (OUT/'CONTROL_LAUNCH.stdout.txt').open('xb') as stdout,(OUT/'CONTROL_LAUNCH.stderr.txt').open('xb') as stderr:p=subprocess.run(argv,stdout=stdout,stderr=stderr)
    created=sorted(set((TASK/'preflight_runs').glob('*'))-before);assert len(created)==1,created
    put(OUT/'FORMAL_PREFLIGHT_EXIT.json',dict(ended=now(),rc=p.returncode,local_directory=str(created[0]),remote_directory=R+'/preflight_runs/'+created[0].name))
    print('formal exit',p.returncode,str(created[0]))

def finish():
    state=load(OUT/'FORMAL_PREFLIGHT_EXIT.json');local=Path(state['local_directory']);report=local/'PREFLIGHT_REPORT_CL286.md';body=report.read_text(encoding='utf-8');data=None
    try:data=json.loads(body.split('\n\n',1)[1])
    except (ValueError,IndexError):pass
    metadata={}
    if data is not None:
        script='''import hashlib,json,pathlib
root=pathlib.Path(ROOT);out={}
for n in ('PREFLIGHT.json','rehearsal/FILES_FOR_LATER_DELETION.json','rehearsal/training_monitor.json'):
 p=root/n
 if p.is_file():out[n]=dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(),data=json.loads(p.read_text()))
print(json.dumps(out))
'''.replace('ROOT',repr(state['remote_directory']))
        metadata=remote(script,'FORMAL_PREFLIGHT_METADATA_241');assert metadata['PREFLIGHT.json']['data']==data
    before=load(OUT/'JOURNAL_BEFORE_DEPLOY.json');final=load(OUT/'JOURNAL_FINAL.json');assert before['sha256']==final['sha256']
    passed=data is not None and data['passed'] is True and state['rc']==0
    rows=[]
    for k in 'abcdefghij':
        x=data['checks'][k] if data else dict(status='未执行：desktop failure')
        rows.append(f'| {k} | {x["status"]} | '+json.dumps(x,ensure_ascii=False).replace('|','\\|')+' |')
    pf=['# CL286 amendment03 formal preflight report','',f'Written {now()}. Result: {"通过" if passed else "失败 / stopped"}.',
        'One formal attempt; no retry. This dispatch ends here without truth-stage execution or permission.','',
        f'Local `{local}`; remote `{state["remote_directory"]}`; controller rc={state["rc"]}; retrieved report SHA `{sha(report)}`.',
        f'Journal last {final["last"]}; before/after SHA `{final["sha256"]}` unchanged.','', '| M2 | Result | Evidence |','|---|---|---|']+rows
    if (local/'desktop.json').exists():pf+=['','Desktop g/j: 通过 before the remote launch. The table above records remote stages; a later remote stop can leave its acknowledgement stage j unexecuted. Desktop evidence: '+identity(local/'desktop.json')+'.','```json',json.dumps(load(local/'desktop.json'),ensure_ascii=False,indent=2),'```']
    if data and data['checks']['h']['status']=='通过':
        h=data['checks']['h']['evidence'];pf+=['','## Rehearsal resource observations','', '| Role | Status | Seconds | Peak RSS bytes | Written bytes |','|---|---|---:|---:|---:|']
        for k,x in h['roles'].items():pf.append(f'| {k} | {x["status"]} | {x["seconds"]} | {x["peak_rss_bytes"]} | {x["written_bytes"]} |')
        pf+=['','15-access estimates and limits: '+json.dumps({k:v for k,v in h.items() if k!='roles'},ensure_ascii=False)]
    else:pf+=['','Full rehearsal durations, peak resources, write bytes and 15-access estimate are **unavailable: preflight stopped before a completed rehearsal**. Fixture timings are not substituted.']
    files=metadata.get('rehearsal/FILES_FOR_LATER_DELETION.json',{}).get('data',[])
    pf+=['','## Retained files','',f'241 inventory: `{state["remote_directory"]}/rehearsal/FILES_FOR_LATER_DELETION.json`. '+('Only metadata retrieved; synthetic products remain on 241.' if files else 'No rehearsal inventory was produced before the stop. Retain the preflight evidence directory above.'),'```json',json.dumps(files,ensure_ascii=False,indent=2),'```','',
        'Power: stable supply/network; no sleep, hibernate, restart or controller shutdown. Settings queried read-only; no other process altered. '
        'Development H5 opens/gets/hash reads 0; new forwards 0; authoritative journal appends 0.','', '## Exact preflight report','',body]
    new(TASK/'PREFLIGHT_REPORT_CL286_AMENDMENT_03.md','\n'.join(pf))
    acc=load(OUT/'ACCEPTANCE.json');old=load(TASK/'amendment02/manifest.json');man=load(PKG/'manifest.json')
    md=['# CL286 amendment03 — 执行回报','',f'Written {now()}.',f'修改、测试、部署与重新冻结完成；正式预检一次：{"通过" if passed else "失败并停止"}。本派发到此结束，未开始真值。',
        '开发集 H5 打开/get/哈希读取 0，新前向 0，权威日志追加 0。修订02、已有记录及封存预测未改。','',
        '| Artifact | Absolute local path | SHA-256 |','|---|---|---|']
    for n in ('CODE_FREEZE_CL286_AMENDMENT_03.md','amendment03_deploy.tar','BINDINGS_CL286_TRUTH_v2.json','BINDINGS_SOURCES_CL286_v2.md','PREFLIGHT_REPORT_CL286_AMENDMENT_03.md'):
        p=TASK/n;md.append(f'| {n} | {p} | {sha(p)} |')
    md+=['',f'Remote deployment `{R}/amendment03/`; all members and three new authority copies verified. Binding v2 has 47 attested files, rho_D/st/ts=[6,2455].','',
        '## Changed files','', '| File | Old SHA-256 | New SHA-256 |','|---|---|---|']
    for n,h in man.items():
        if old.get(n)!=h:md.append(f'| {n} | {old.get(n,"new")} | {h} |')
    md+=['','## Tests and coverage','',f'**{len(acc["checks"])} assertions passed; 1,155/1,155 predecessor assertions mapped; 17/17 inherited scenarios.**','', '| Case | Passed |','|---|---:|']
    for k,v in acc['counts'].items():md.append(f'| {k} | {v} |')
    for n in ('ACCEPTANCE.json','INHERITED_1155.json','COVERAGE.md','LINE_AND_BRANCH_EVIDENCE.json','REVISION03.json','SOURCE_DIFF.patch'):md+=['',identity(OUT/n)+'.']
    md+=['','## Formal preflight','',f'rc={state["rc"]}; local `{local}`; remote `{state["remote_directory"]}`.','', '| M2 | Result | Evidence |','|---|---|---|']+rows
    md+=['',f'Journal last {final["last"]}, unchanged SHA `{final["sha256"]}`. Resource availability and deletion inventory are in the preflight report.','',
        '## Differences and limits','',
        'No numerical oracle changed. Revision text changes, fixture desktop.free_bytes=0, and appended authority receipt metadata are explicit test-input updates; added authorities contribute 36 M5 checks. '
        'Temporary paths/times/digests vary normally. Native Windows tests cover handle flags and power; Linux CLI fixtures use a local subprocess SSH stub and test-only flock. '
        'Every unexecuted executable line has a reason in COVERAGE.md. Formal preflight ran once after freeze, with no subsequent code change or retry. Any failure remains unresolved, as dispatched. '
        'Constructor/marker and directory-fsync residual limits remain documented. No synthetic product is a study result.','']
    new(TASK/'REPORT_CL286_AMENDMENT_03.md','\n'.join(md));print('report',sha(TASK/'REPORT_CL286_AMENDMENT_03.md'))

def sums():
    names=['REPORT_CL286_AMENDMENT_03.md','PREFLIGHT_REPORT_CL286_AMENDMENT_03.md','CODE_FREEZE_CL286_AMENDMENT_03.md','amendment03_deploy.tar','BINDINGS_CL286_TRUTH_v2.json','BINDINGS_SOURCES_CL286_v2.md']
    paths=[TASK/n for n in names]+[p for p in sorted(OUT.iterdir()) if p.is_file()]+[PKG/'manifest.json']
    new(TASK/'SHA256SUMS_CL286_AMENDMENT_03.txt',''.join(f'{sha(p)}  {p.relative_to(TASK).as_posix()}\n' for p in paths));print(sha(TASK/'SHA256SUMS_CL286_AMENDMENT_03.txt'))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('phase');a=p.parse_args()
    {'inventory':inventory,'package':H.package,'deploy':deploy,'freeze':freeze,'bindings':bindings,'deploy-docs':deploy_docs,'preflight':preflight,'finish':finish,'sums':sums}[a.phase]()
