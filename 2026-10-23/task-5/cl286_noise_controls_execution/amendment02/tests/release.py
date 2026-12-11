"""Build, deploy, sign and document the reviewed release; never invoke a study/preflight entry."""
import argparse
import ast
import base64
from datetime import datetime
import hashlib
import io
import json
from pathlib import Path
import shlex
import subprocess
import sys
import tarfile

TASK=Path(__file__).resolve().parents[2];WS=TASK.parent;PKG=TASK/'amendment02';OUT=TASK/'amendment02_checks'
R='/home/thsxw/cl131/cl286_noise_controls_execution'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
SSH=r'C:\Windows\System32\OpenSSH\ssh.exe'
def now():return datetime.now().astimezone().isoformat()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def put(p,o):Path(p).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def new(p,text):
    with Path(p).open('x',encoding='utf-8',newline='\n') as f:f.write(text)
def identity(p):return f'`{p}` — `{sha(p)}`'
def fnlines(file):
    return [(n.name,n.lineno,n.end_lineno) for n in ast.walk(ast.parse((PKG/file).read_text(encoding='utf-8'))) if isinstance(n,(ast.FunctionDef,ast.ClassDef))]
def remote(script,label):
    argv=[SSH,'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','PreferredAuthentications=publickey',
          '-o','ConnectTimeout=30','-o','ServerAliveInterval=30','-o','ServerAliveCountMax=6','thsxw@10.4.42.241',shlex.quote(PY)+' -B -']
    done=subprocess.run(argv,input=script.encode(),capture_output=True)
    (OUT/(label+'.stderr.txt')).write_bytes(done.stderr)
    if done.returncode:raise RuntimeError(f'{label}: {done.returncode}: '+done.stderr.decode('utf-8','replace'))
    result=json.loads(done.stdout);put(OUT/(label+'.json'),result);return result


def package():
    acceptance=load(OUT/'ACCEPTANCE.json');assert acceptance['passed'] and acceptance['legacy_scenarios_passed']==17
    for file,record in load(OUT/'LINE_AND_BRANCH_EVIDENCE.json')['files'].items():assert sha(PKG/file)==record['sha256'],file
    old=load(TASK/'amendment01/manifest.json')
    for name,want in old.items():assert sha(TASK/'amendment01'/name)==want
    files=[p for p in sorted(PKG.rglob('*')) if p.is_file() and p.name!='manifest.json' and '__pycache__' not in p.parts]
    manifest={p.relative_to(PKG).as_posix():sha(p) for p in files};put(PKG/'manifest.json',manifest)
    tar=TASK/'amendment02_deploy.tar'
    with tarfile.open(tar,'x') as out:
        for p in files+[PKG/'manifest.json']:
            raw=p.read_bytes();info=tarfile.TarInfo(p.relative_to(PKG).as_posix());info.size=len(raw)
            info.mode=0o755 if p.name=='ssh_stub.py' else 0o644;info.mtime=0;info.uid=info.gid=0
            out.addfile(info,io.BytesIO(raw))
    put(OUT/'PACKAGE.json',dict(at=now(),manifest_sha256=sha(PKG/'manifest.json'),package_sha256=sha(tar),
                              package_bytes=tar.stat().st_size,files=manifest))
    print('package',sha(tar))


def deploy():
    archive=TASK/'amendment02_deploy.tar';record=load(OUT/'PACKAGE.json')
    payload=dict(archive=base64.b64encode(archive.read_bytes()).decode(),archive_sha=sha(archive),
                 manifest_sha=sha(PKG/'manifest.json'),old=load(TASK/'amendment01/manifest.json'),extra={})
    for folder in ('amendment02_authority','amendment02_inputs'):
        for p in sorted((TASK/folder).iterdir()):payload['extra'][folder+'/'+p.name]=dict(body=base64.b64encode(p.read_bytes()).decode(),sha256=sha(p))
    script='''import base64,datetime,hashlib,io,json,os,pathlib,sys,tarfile
P=PAYLOAD
root=pathlib.Path(ROOT)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert root.is_dir()
for name,want in P['old'].items():
 assert digest(root/'amendment01'/name)==want,('old package changed',name)
dest=root/'amendment02';arc=root/'amendment02_deploy.tar'
assert not dest.exists() and not arc.exists(),'new deployment already exists; refuse overwrite'
for folder in ('amendment02_authority','amendment02_inputs'):assert not (root/folder).exists(),folder
raw=base64.b64decode(P['archive']);assert hashlib.sha256(raw).hexdigest()==P['archive_sha']
with arc.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
dest.mkdir()
with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
 for item in tar:
  p=dest/item.name
  assert item.isfile() and not pathlib.PurePosixPath(item.name).is_absolute() and '..' not in pathlib.PurePosixPath(item.name).parts
  p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('xb') as f:f.write(tar.extractfile(item).read());f.flush();os.fsync(f.fileno())
  p.chmod(item.mode)
assert digest(dest/'manifest.json')==P['manifest_sha']
manifest=json.loads((dest/'manifest.json').read_text())
for name,want in manifest.items():assert digest(dest/name)==want,name
extra={}
for name,item in P['extra'].items():
 p=root/name;p.parent.mkdir(parents=True,exist_ok=True);body=base64.b64decode(item['body'])
 with p.open('xb') as f:f.write(body);f.flush();os.fsync(f.fileno())
 assert digest(p)==item['sha256'];extra[name]=digest(p)
print(json.dumps(dict(at=datetime.datetime.now().astimezone().isoformat(),root=str(dest),package_sha256=digest(arc),
 manifest_sha256=digest(dest/'manifest.json'),members=manifest,extra=extra,old_members_verified=len(P['old']),
 runtime=dict(executable=sys.executable,version=sys.version,pythonpath_present=bool(os.environ.get('PYTHONPATH')),
 cl286_trace_present=bool(os.environ.get('CL286_TRACE')),sitecustomize_present='sitecustomize' in sys.modules),
 development_h5_opens=0,development_gets=0,new_forwards=0)))
'''.replace('PAYLOAD',repr(payload)).replace('ROOT',repr(R))
    out=remote(script,'DEPLOY_PACKAGE_241');assert out['package_sha256']==record['package_sha256']
    print('deployed',len(out['members']),'members')


MAPPING=[
 ('1','Fixed desktop python/SSH paths, interpreter assertion before directories/remote calls, clean-environment checks, fixed 241 interpreter and all SSH timeouts.','controller main, wrong python/SSH, preflight'),
 ('2','Controller takes the same exclusive writable Windows handle to inspect the journal before any role; preflight repeats it at handshake without writing.','Windows full M5, controller preflight'),
 ('3','Fsynced opened markers on normal/partial constructor completion; EOF recovery distinguishes no marker from opened/unknown reads.','hard kill marker, guard probes'),
 ('4','Production late_checks now precedes A1; preflight parses U32/T1/pairs/permits/specs and decodes all bound shards and cache metadata.','eight early faults; preflight a–g'),
 ('5','Real h5py toy uses the production Access.identity descriptor route and direct hashlib comparison. It proves no development-file identity.','preflight e; guard probes'),
 ('6','All-seed other-seed synthetic-teacher J0 parity; exact prediction/action dtype/shape/order checks; historical source identities recorded with explicit limits.','preflight c/d; actual 241 results pending'),
 ('7','All destination filesystems/space/inodes/permissions, isolated fsync probe, role wall-clock/RSS/bytes, IPC and training monitor.','preflight g/h; Windows power/capacity; training threshold'),
 ('8','Chinese M5 body plus original JSON; authorities, driver/unlock/inputs, expected/observed identity, counts, time, partial products and disposition.','Windows full M5; legacy success/stops'),
 ('9','Exclusive truth_run_01 and outputs remain non-resumable. Preserve receipts/markers; no automatic reopen or retry.','legacy collision behavior and hard-kill stop; recovery policy below'),
 ('10','Concurrent stderr drain, saved exit status, unconditional existence-based retrieval with sha256sum, complete-success validation and deduplicated append.','controller success255/stop/preflight; missing reports; duplicate append'),
 ('11','Untouched CL167 loader SC identity and sentinel visibility; CL168 helper/scorer/reference resolution.','preflight f; real 241 check pending'),
 ('12','Existing CL152/CL168 filters and writer remain unchanged; only permit schema checks are moved earlier. No numeric authority is invented.','four/three/boundary four/cross barred, inclusive range cases'),
 ('13','End-to-end fixture CLI, line/branch evidence, each unexecuted line and substitutions are explicit. No fixture pass is represented as real-data readiness.','ACCEPTANCE.json, COVERAGE.md, LINE_AND_BRANCH_EVIDENCE.json')]

DIFFERENCES='''1. Both modes use the same authenticated release/config/bindings and fixed runtime. Production uses truth_run_01; preflight exclusively creates preflight_runs/<timestamp> on both endpoints. Existing production outputs must still be absent.
2. Preflight real truth factories are raising sentinels; the development H5 receives only os.stat. Production retains the counted A1 same-handle full identity read and normal get calls. The separate toy HDF5 is operator-created and contains no study data.
3. Preflight additionally decodes every cache/formal/noise/N2 shard, checks synthetic J0 parity and module identities. Production keeps sealed-file verification and the moved structural checks, without repeating the extra decoder pass.
4. The rehearsal is isolated synthetic work: cyclic next-seed formal S0 Top-1, mask all ones; fixed seed 20261006 A and first B/C/CL168 only. Disposable synthetic original J_S0/H/T1 scalar tables are generated by unchanged scoring/aggregation so that real truth-derived baselines are not falsely compared with synthetic truth. Predictions, production bindings and config are not edited. Role calls and full A result IPC use run_role/Access; synthetic handles have explicit synthetic identity labels, not measured development-file identities.
5. Rehearsal output_data redirects only writes under preflight_runs/<id>/rehearsal; ledger_path keeps the original sealed input location. The helper/wrapper/scorer/statistical code is unchanged. A CL152/CL168 synthetic pre-write stop is reported, never bypassed; it makes a full-duration estimate unavailable. Files are listed in rehearsal/FILES_FOR_LATER_DELETION.json, retained on 241, not fetched or automatically deleted.
6. Preflight requires nice 19 and single-thread OPENBLAS/OMP/MKL. It polls the bound training timing log every five seconds, checking completed/current epoch duration; a duration above 1,800 seconds stops this task's rehearsal child only. This is bounded polling, not an instantaneous hardware watchdog. No signal is sent to training or another job.
7. Preflight transmits CL286_PREFLIGHT instead of CL286_ACCESS. It inspects the actual journal with the same Windows flags, makes no append, validates nonce/id/hash/number plus desktop capacity/power evidence, checks the journal again and fetches only PREFLIGHT_REPORT_CL286.md. Production journals counted opened roles and publishes REPORT only once.
8. Only preflight performs the capacity probe inside its own directory, h5py toy, power/sleep query and resource rehearsal. Other destination filesystems receive stat/statvfs/disk-usage/os.access checks; the actual create/fsync/delete is confined to the exclusive preflight directory. The 1 TB threshold is never lowered for either real mode. Windows free inode count is explicitly not applicable.
9. Neither real mode accepts PYTHONPATH, CL286_TRACE or a loaded sitecustomize. Tests are a separate package subdirectory and are never put on the real launch path. Linux fixture CLI uses -S to suppress Ubuntu system sitecustomize, synthetic unlocks, zero test disk threshold, seven windows/six replaceable windows and a local SSH subprocess stub; Windows locking is separately tested natively. Local Linux tests run Python 3.10.12, while the pinned production runtime is 3.10.22. These are test substitutions, not changes to production.
'''


def freeze():
    pkg=load(OUT/'PACKAGE.json');dep=load(OUT/'DEPLOY_PACKAGE_241.json');cfg=load(PKG/'config.json');acc=load(OUT/'ACCEPTANCE.json')
    assert dep['package_sha256']==sha(TASK/'amendment02_deploy.tar')==pkg['package_sha256']
    assert dep['manifest_sha256']==sha(PKG/'manifest.json')
    journal_before=load(OUT/'JOURNAL_BEFORE_DEPLOY.json');journal_after=load(OUT/'JOURNAL_AFTER_DEPLOY.json')
    assert (journal_before['sha256'],journal_before['last'])==(journal_after['sha256'],journal_after['last'])
    stamp=now();identity_block=dict(signed_at=stamp,manifest_sha256=pkg['manifest_sha256'],package_sha256=pkg['package_sha256'])
    old=load(TASK/'amendment01/manifest.json');newmap=load(PKG/'manifest.json')
    md=['# CL286 amendment 02 — signed pre-truth code freeze','',
        f'Signed by **Codex, CL286 executor**, at `{stamp}` (UTC+08:00).',
        '**等待点：cross_permitted = null。19:16 裁定要求等待新的许可依据；旧 [5,2915] 不使用。正式 preflight 未运行，未授权开始真值。**','',
        '```json',json.dumps(identity_block,indent=2),'```','',
        '## Authority','',f'This dispatch: {identity(WS/"cl351_cl286_amendment02/PROMPT_CL286_AMENDMENT_02_DISPATCH.md")}.',
        f'Prior amendment freeze: {identity(TASK/"CODE_FREEZE_CL286_AMENDMENT_01.md")}.',
        f'Prediction-producing freeze: {identity(TASK/"CODE_FREEZE_CL286.md")}.',
        f'Review: {identity(WS/"cl350_review_cl286_amendment01/REVIEW_CODEX_CL286_AMENDMENT_01.md")}.','',
        '| Authority | 241 copy | SHA-256 | Recorded signature/time |','|---|---|---|---|']
    for a in cfg['access_authorities']:md.append(f"| {a['name']} | {a['path']} | {a['sha256']} | {a['signed_at']} |")
    md+=['','## Exact file identities','',f'New deployment root `{R}/amendment02/`; {len(newmap)} manifest members, archive {pkg["package_bytes"]} bytes. '
          'amendment01, its records and all sealed predictions are retained. The new config only adds top-level fields; every earlier value is identical. '
          'Existing vendor paths still point to amendment01 by the immutable config; the copies in amendment02 have identical bytes.','',
          '| File | Amendment 01 SHA-256 | Amendment 02 SHA-256 |','|---|---|---|']
    for name,got in sorted(newmap.items()):md.append(f'| {name} | {old.get(name,"new")} | {got} |')
    md+=[f'| manifest.json | {sha(TASK/"amendment01/manifest.json")} | {sha(PKG/"manifest.json")} |','',
         '## Launch and bound environment','',f'Desktop Python: `{cfg["desktop"]["python"]}`, CPython 3.9.13. '
         f'SSH: `{cfg["desktop"]["ssh"]}`, OpenSSH_for_Windows_9.5p2, LibreSSL 3.8.2. '
         f'Remote Python: `{PY}`, '+load(OUT/'METADATA_INVENTORY_241.json')['python']+'. '
         'numpy '+load(OUT/'METADATA_INVENTORY_241.json')['numpy']+', h5py '+load(OUT/'METADATA_INVENTORY_241.json')['h5py']+'.','',
         'SSH: -T; BatchMode=yes; StrictHostKeyChecking=yes; PreferredAuthentications=publickey; '
         'ConnectTimeout=30; ServerAliveInterval=30; ServerAliveCountMax=6. First remote command of this dispatch was exactly nvidia-smi '
         '(server clock 2026-11-19 19:29:21 UTC+08:00; transcript observed GPU0 vLLM PID 1923480 and GPU1 training PID 588710). No process was altered.','',
         'Future command shape (DO NOT RUN until the separately supplied support authority and binding digest are approved):','',
         '```text',cfg['desktop']['python']+' -B '+str(PKG/'cl286_controller.py')+' --preflight --freeze-sha <this-freeze-sha> --bindings-sha <final-bindings-sha> --remote-bindings '+R+'/BINDINGS_CL286_TRUTH.json','```','',
         'The separate truth dispatch removes --preflight only after an accepted real preflight. No such dispatch is inferred here.','',
         '## Changes and review items 1–13','', '| Review item | Change / retained limit | Test evidence |','|---|---|---|']
    for n,change,evidence in MAPPING:md.append(f'| {n} | {change} | {evidence} |')
    md+=['','## Functions, callers and writers','',
          'Controller main → desktop_environment → exclusive journal inspection → SSH truth main. '
          'Truth main → run_preflight or run_truth_stage → authenticated/prepare/late_checks → independent run_role children → Access. '
          'A calls Roles.search; B calls unchanged scoring.score_ledger; C uses description_guard → CL167 main → CL152 run; '
          'CL168 uses cross_guard → unchanged wrapper → unchanged cross writer → reconciliation → promotion. '
          'Runtime save_new/write_json fsync receipts/markers; controller owns journal appends and report retrieval/publication.','',
          '| Module | Actual function/class | Lines |','|---|---|---|']
    for f in ('cl286_controller.py','cl286_truth.py','cl286_roles.py','cl286_runtime.py','cl286_preflight.py'):
        for name,a,b in fnlines(f):md.append(f'| {f} | {name} | {a}–{b} |')
    md+=['','## Configuration, schema and bound import identities','',
          f'Configuration SHA-256 `{sha(PKG/"config.json")}`. H5 expected SHA-256 `{cfg["h5_sha256"]}` is inherited, not measured in this dispatch. '
          'Binding schema: freeze_sha256; files.<label>.path/sha256; seeds.<seed>.ledger/actions/windows/t1/unlock/u32/support_windows/actions_spec/windows_spec; '
          'p12/p13/p23/seal; cross_permitted (null while held, then authority plus exactly two ordered integer bounds for rho_D/st/ts). '
          'The separate binding digest is externally supplied. Access receipts retain their JSON fields and add the M5 provenance and marker/read-state fields.','',
          '| Config paths key | Bound absolute path |','|---|---|']
    for key,value in cfg['paths'].items():md.append(f'| {key} | {value} |')
    md+=['','These are expected production import/file identities inherited unchanged from amendment01; '
          'the actual 241 resolved-import checks remain part of the held preflight. They are not claimed to have run during deployment.','',
          '| Bound dependency | Expected SHA-256 |','|---|---|']
    for path,value in cfg['dependencies'].items():md.append(f'| {path} | {value} |')
    md+=['','## Literal paper strings and ordering','',
          'The following literals are extracted without execution from the unchanged analysis source. Negative witnesses are ordered by '
          '20261006, 20261007, 20261008, with S before S′ within each seed. The prerequisite branch precedes all witnesses; '
          'then the all-six-band 0.80, 0.50 and near-zero predicates retain their existing order.','']
    for node in ast.parse((PKG/'cl286_analysis.py').read_text(encoding='utf-8')).body:
        if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('HIGH','QUALIFICATION','LOW','NEG_S','NEG_PRIME','RETAIN_80','RETAIN_HALF','NEAR_ZERO'):
            md.append(f'- {node.targets[0].id} (line {node.lineno}): '+ast.literal_eval(node.value))
    md+=['','## Unchanged study definitions and gates','',
          'Roster: 20261006/20261007/20261008, 2,915 windows and 2,455 replaceable windows. N1/N1b amplitudes 0.1/0.3/1.0/3.0 m; N2 0.01/0.1 m. '
          'p12 is 06→07, p13 06→08, p23 07→08; both directions remain available. Each perturbed target joins both other original winners to its scored D; own-seed original→perturbed retest remains separate. '
          'M averages windows→recordings→vehicle-days equally. Ratios are ratios of aggregated means; zero denominators propagate the existing quantity-specific NA rules; T=1 invalidates its dependent S. '
          'The unchanged DayBundle/stat_inference uses seed 20261021, 10,000 city-stratified day bootstrap draws; nominal 98.75% percentile endpoints 0.00625/0.99375. '
          'No point, denominator, NA, cutoff or paper sentence changed. The complete approved strings and ordering remain byte-identical in cl286_analysis.py and are checked against the frozen specification by the inherited tests.','',
          'Original prediction tar SHA-256 f2495d824980be7a568ea0c8a00868d73eda2c1ef1acc3d1ec283f2da0e075b4. '
          'Seal: 76,470 files / 132,790,457,160 bytes; manifest ff2e85dbe32f4386345d5a18e8dc16ed9040eefedc0a13dd33e040de57104588. '
          'Its metadata hash was reverified; full sealed-file reread is deferred to the authorized preflight. No sealed prediction was modified.','',
          '| Existing gate | Remote record | SHA-256 | Relevance |','|---|---|---|---|']
    relevance={'P':'zero-amplitude byte identity','T':'positive tensor transformations','U':'registered random vectors','K':'storage and action keys',
               'PSEUDOTRUTH':'original synthetic scorer/reducers; affected constructed tests rerun','R':'formal S0 tolerance','V':'N2 prerequisite','SEAL':'positive prediction inventory'}
    for path,hash_ in cfg['gates'].items():
        key=Path(path).stem.removeprefix('GATE_');md.append(f'| {key} | {path} | {hash_} | {relevance[key]} |')
    md+=['','## Preflight versus production — complete differences','',DIFFERENCES,'',
         '## Acceptance, coverage and deviations','',f'{len(acc["checks"])} final assertions passed, including all 17 inherited scenarios. '
         'Detailed expected/observed values and evidence identities are in ACCEPTANCE.json; every unexecuted executable line and reason is in COVERAGE.md.','',
         'Executed synthetic entry points: `tests/acceptance.py` (all 15 default cases), `tests/verify_stops.py` (13 independent stop replays), '
         '`tests/new_acceptance.py` with `early marker permits transport`, `preflight`, `preflight_inputs`, and '
         '`controller_stop controller_preflight controller_success255`; native `tests/windows_journal.py`, `tests/probe_guards.py`, '
         '`tests/m5_windows.py`; `tests/scope_check.py`; then `tests/collect.py`. '
         'New Linux suites used `nice -n 19 python3 -S -B`, OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=MKL_NUM_THREADS=1, '
         'and test-only CL286_TEST_TRACE. Legacy suites used their isolated test PYTHONPATH/sitecustomize trace harness. '
         'Windows suites used the configured Python with -B. The exact final result files and their hashes are recorded in ACCEPTANCE.json.final_parts; '
         'the completed exclusive fixture destinations must not be reused.','',
         'The existing cross unknown scenario necessarily changes from a post-C1 stop to zero opens under M3. This is the sole substantive change to an old scenario’s expected timing/counts; '
         'its now-unreachable per-role stop comparisons are absent. Stop JSON adds read_state/error; receipt text/fields expand under M4/M5. '
         'Fixture ledger storage dtypes/header now match the actual writer; arithmetic oracles and expected numeric results do not change. '
         'This required M3 timing change is the explicit exception to the test paragraph’s request that old expectations change only for text/new fields.','',
         'Production preflight a–j, the full 2,455-window/eight-share rehearsal, native SSH protocol against formal inputs, actual destination capacity and real H5 identity are NOT passed or claimed here. '
         'The requested waiting point supersedes running them. Full 15-access duration/RSS/write-volume estimates remain unavailable.','',
         'Recovery: do not delete/reset truth_run_01, reopen H5 or rerun the command after a stop. Preserve draft/opened/actual/interrupted records, SSH status and journal acknowledgements; reconcile counted openings and remaining budget under a new explicit dispatch. '
         'Draft without marker is classified 未打开 by the prescribed convention; marker without actual receipt is 已打开，读取数≤计划数，确切数未知. '
         'The marker is not an atomic transaction with the H5 constructor: death/fsync failure in that gap is a residual limitation, not a proven zero physical opens. '
         'A silent application-level stall is not solved by SSH keepalive; interruption requires reconciliation, not an automatic restart.','',
         'Development fixture attempts are retained under amendment02_work, including a test-harness exception-class correction and exclusion of Ubuntu system sitecustomize with -S. '
         'Those are synthetic development tests, not a failed/retried formal preflight. No production preflight retry has occurred.','',
         '## Signed evidence identities','', '| Evidence | SHA-256 |','|---|---|']
    for name in ('ACCEPTANCE.json','COVERAGE.md','LINE_AND_BRANCH_EVIDENCE.json','STOP_EVIDENCE.json','SCOPE.json','WINDOWS_JOURNAL.json','WINDOWS_M5.json','GUARD_PROBES.json','METADATA_INVENTORY_241.json','DEPLOY_PACKAGE_241.json','PACKAGE.json','JOURNAL_BEFORE_DEPLOY.json','JOURNAL_AFTER_DEPLOY.json'):
        md.append(f'| amendment02_checks/{name} | {sha(OUT/name)} |')
    md+=['',f"Read-only journal snapshots before/after deployment agree: last entry {journal_after['last']}, SHA-256 {journal_after['sha256']}. These are byte-read snapshots, not the deferred formal preflight handshake."]
    md+=['','Zero development H5 opens, zero development gets, zero new model forwards, zero authoritative-journal appends during this dispatch. Planned truth budget remains 3 A + 6 B + 6 C = 15.','']
    path=TASK/'CODE_FREEZE_CL286_AMENDMENT_02.md';new(path,'\n'.join(md))
    b=load(TASK/'BINDINGS_CL286_TRUTH.json');b['freeze_sha256']=sha(path);put(TASK/'BINDINGS_CL286_TRUTH.json',b)
    print('freeze',sha(path))


def sources():
    b=load(TASK/'BINDINGS_CL286_TRUTH.json');cfg=load(PKG/'config.json');spec=TASK/'SPEC_CL286_v0_3.md'
    inv=OUT/'METADATA_INVENTORY_241.json';oldcfg=TASK/'amendment01/config.json'
    def line_of(p,value):
        return next((i for i,line in enumerate(p.read_text(encoding='utf-8').splitlines(),1) if value in line),'see file')
    md=['# CL286 truth bindings — sources and waiting point','',f'Written {now()}. **Draft only: cross_permitted is null / 待定。** '
        'The 19:08 [5,2915] range was voided at 19:16. No replacement numeric interval or permission authority was invented. '
        'When a new authority arrives, copy its exact bytes into the task directory, verify its independently supplied hash, add it to files, fill authority/rho_D/st/ts and dispatch the resulting binding digest.','',
        'Every path in BINDINGS_CL286_TRUTH.json is an absolute 241 path. support_windows intentionally references each seed’s own authenticated original scoring windows; '
        'the U32 selector validates unique IDs and exact L>=32 matched support, not a resampled or new study estimate.','',
        '| Key | Source record and lines | Source SHA-256 / derivation |','|---|---|---|',
        f'| freeze_sha256 | CODE_FREEZE_CL286_AMENDMENT_02.md, signed identity block lines 3–13 | {b["freeze_sha256"]} |',
        f'| files | SPEC_CL286_v0_3.md §2 lines 11–46; review Bindings table lines 160–184 | {sha(spec)}; metadata inventory {sha(inv)} |',
        f'| seeds | SPEC_CL286_v0_3.md lines 20,29–33; frozen registration line 22 | {sha(spec)} |',
        f'| cross_permitted | RULINGS_2026-11-19_1916_cl168_permits_to_round28.md; entire ruling | {sha(WS/"cl351_cl286_amendment02/RULINGS_2026-11-19_1916_cl168_permits_to_round28.md")}; 待定 |',
        '| cross_permitted.authority / rho_D / st / ts | Future separate authority | 待定; absent while parent is null; no production bounds |']
    field_lines={'ledger':'20','actions':'27–31','windows':'27–31','t1':'29–31','unlock':'23','u32':'40','support_windows':'29–31,40','actions_spec':'29–31,39–40','windows_spec':'29–31,39–40'}
    for seed,src in b['seeds'].items():
        for field,value in src.items():
            anchor=cfg['input_sha256'][seed].get('windows' if field=='support_windows' else field)
            origin=f'SPEC_CL286_v0_3.md:{field_lines[field]}'
            detail=f'{sha(spec)}; value `{value}`'
            if anchor:detail+=f'; amendment01/config.json:{line_of(oldcfg,anchor)} ({sha(oldcfg)}) pins {anchor}'
            if field.endswith('_spec'):detail+='; ORIGINAL_SCALARS.sha256 is a new six-entry transcription of those immutable expected hashes, not a new expectation chosen from observed values'
            md.append(f'| seeds.{seed}.{field} | {origin} | {detail} |')
    for key in ('p12','p13','p23','seal'):
        origin='SPEC_CL286_v0_3.md:40 / REPORT_CL183.md:31–33' if key!='seal' else 'CODE_FREEZE_CL286.md:306–320'
        md.append(f'| {key} | {origin} | {b[key]}; {cfg["input_sha256"][key]}; old config source {sha(oldcfg)} |')
    md += ['','The following map covers both path and sha256 for every files entry. Published expectations are kept; previously unspecified index hashes '
           'are the read-only measurement explicitly required by SPEC §2, not a directory search or a study-data calculation. '
           'Unlock registration paths were read from the three named unlock JSON files and their Markdown hashes verified. No H5, prediction shard or checkpoint was opened by the binding inventory.','',
           '| files key (path and sha256) | Absolute path | SHA-256 | Source |','|---|---|---|---|']
    for key,item in b['files'].items():
        if key.startswith('authority_'):
            copied=TASK/'amendment02_authority'/Path(item['path']).name
            source=f'amendment02_authority/{copied.name}:1–{len(copied.read_text(encoding="utf-8").splitlines())}; exact-byte authority copy, SHA {sha(copied)}'
        elif key=='original_scalar_sha_list':source=f'new transcription from amendment01/config.json input_sha256; source SHA {sha(oldcfg)}'
        elif key.endswith('_registration'):source=f'SPEC:23; named unlock JSON registration_path; METADATA_INVENTORY_241.json:{line_of(inv,chr(34)+"registration"+chr(34))} SHA {sha(inv)}'
        else:source=f'SPEC §2; METADATA_INVENTORY_241.json:{line_of(inv,chr(34)+key+chr(34))} SHA {sha(inv)}'
        md.append(f'| {key} | {item["path"]} | {item["sha256"]} | {source} |')
    md += ['','Historical extra path evidence: cl189_cross_seed_wrappers/cl189_real_tests.py:13–24 fixes p23 at cl168_cross_seed/out; '
           f'SHA {sha(WS/"cl189_cross_seed_wrappers/cl189_real_tests.py")}. '
           'cl182_seed1_scoring_store_b6/s2_posthoc.sh:9–13,129–132 fixes seed06 U32 at posthoc/s1/cl155_A/out; '
           f'SHA {sha(WS/"cl182_seed1_scoring_store_b6/s2_posthoc.sh")}. '
           'cl169_seed3_posthoc_replication/s_launch.template.sh:8,87–90 fixes seed08 U32 at cl169_posthoc_s3/s3/cl155_A/out; '
           f'SHA {sha(WS/"cl169_seed3_posthoc_replication/s_launch.template.sh")}. '
           'Seed07 cl155_posthoc/out follows the CL182 input alias O155 at s2_posthoc.sh:11; all three exact table hashes matched the immutable config.','',
           'No schema/late-check or full-shard verification on production inputs is represented as completed: those belong to the held preflight. '
           'Binding JSON is outside the code archive so future support authority can be added without changing frozen executable bytes; its digest must be supplied separately.','']
    new(TASK/'BINDINGS_SOURCES_CL286.md','\n'.join(md));print('binding sources written')


def final_docs():
    acc=load(OUT/'ACCEPTANCE.json');cfg=load(PKG/'config.json');dep=load(OUT/'DEPLOY_PACKAGE_241.json')
    journal=load(OUT/'JOURNAL_AFTER_DEPLOY.json')
    fixture=load(TASK/'amendment02_work/final/preflight_v2/preflight_None/preflight_runs/fixture/PREFLIGHT.json')
    pf=['# CL286 preflight status — 等待许可，未运行正式预检','',f'Recorded {now()}.',
        '19:16 裁定规定在收到许可依据及 rho_D/st/ts 区间前停下。cross_permitted = null；旧 [5,2915] 作废。'
        '本文件不是正式预检通过报告，也不是开始真值的许可。','',
        '| M2 | 本机 / 241 正式状态 | 已完成的合成验证 |','|---|---|---|']
    labels={'a':'认证、导入、prepare、封存、八闸','b':'U32/T1/配对/许可/SHA 结构','c':'全部分片解码','d':'另一种子 S0 的合成 J0 一致性',
            'e':'h5py toy 句柄与 pread','f':'CL167/CL168 模块同一性','g':'容量、inode、可写性','h':'完整规模合成彩排','i':'真实 SSH 与日志握手','j':'电源与睡眠'}
    for key,label in labels.items():pf.append(f'| {key}. {label} | 未执行：等待许可依据 | Fixture {fixture["checks"][key]["status"]}; see ACCEPTANCE.json / native Windows M5 evidence |')
    pf+=['','合成夹具不是正式 2,915/2,455 窗输入：只有 7/6 窗，测试空间门为 0；生产门保留 1,000,000,000,000 字节。'
         '真实 SSH 只用于命名元数据核验与部署，未用于启动正式预检。正式日志没有追加；合成日志使用独立临时文件。','',
         '## Fixture-only resource observations','', '| Role | Status | Seconds | Peak RSS bytes | Written bytes |','|---|---|---:|---:|---:|']
    for role,v in fixture['checks']['h']['evidence']['roles'].items():pf.append(f'| {role} | {v["status"]} | {v["seconds"]:.6f} | {v["peak_rss_bytes"]} | {v["written_bytes"]} |')
    pf+=['','这些仅是小型夹具时长，不能外推正式运行。完整规模彩排时长、峰值资源、写盘量及 15 次访问全程时长估计均为 **待实测 / 不可用**。'
         '若将来合成 CL152/CL168 触发允许的写前停止，记录停止并将完整估计标为不可用，不绕过。','',
         '未来彩排保留文件清单位于 241 preflight_runs/<id>/rehearsal/FILES_FOR_LATER_DELETION.json；输出不取回本机。'
         '训练计时每 5 秒检查一次，epoch 超过 30 分钟则停本任务的彩排，不触碰训练进程。','',
         '电源条件：桌面及服务器保持供电和稳定网络；运行期间不睡眠、休眠、重启或关闭控制端；不要依赖断网后自动恢复。'
         '电源查询只读，不改设置。预检应保留 desktop.json 和握手中的摘要。','',
         f'Fixture evidence: {identity(OUT/"ACCEPTANCE.json")}.',
         f'Code freeze: {identity(TASK/"CODE_FREEZE_CL286_AMENDMENT_02.md")}.','']
    new(TASK/'PREFLIGHT_REPORT_CL286.md','\n'.join(pf))
    report=['# CL286 amendment 02 — 执行回报','',f'Written {now()}.',
            '**修改、合成测试、241 新目录部署与重新冻结已完成。已按等待点停止；许可区间待定，正式 preflight 未运行。**','',
            '开发集 H5 打开 0、get 0、新前向 0、权威访问日志追加 0。未覆盖 amendment01、第二阶段记录或封存预测。'
            '旧配置全部字段保持不变（包括 1 TB），分析/构造算例期望值/vendor/研究辅助模块未改。','',
            '## Deliverables','', '| Artifact | Absolute local path | SHA-256 |','|---|---|---|']
    for name in ('CODE_FREEZE_CL286_AMENDMENT_02.md','amendment02_deploy.tar','BINDINGS_CL286_TRUTH.json','BINDINGS_SOURCES_CL286.md','PREFLIGHT_REPORT_CL286.md'):
        p=TASK/name;report.append(f'| {name} | {p} | {sha(p)} |')
    report+=['','Deployment root: `'+R+'/amendment02/`. Archive/members/authority copies/metadata list verified against local hashes. '
             'The later receipt deployment record also binds the freeze and draft bindings.','',
             '## Changes','', '| File | Old SHA-256 | New SHA-256 |','|---|---|---|']
    old=load(TASK/'amendment01/manifest.json');manifest=load(PKG/'manifest.json')
    for name,want in manifest.items():
        if old.get(name)!=want:report.append(f'| {name} | {old.get(name,"new")} | {want} |')
    report+=['','M1–M5 implementations, review items 1–13, exact functions/lines, the unchanged statistics and all preflight/production differences are in the signed freeze.','',
             '## Test results','',f'Final assertions: **{len(acc["checks"])} passed**, zero final exceptions. **17/17 inherited scenarios passed.**','',
             '| Case | Passed assertions |','|---|---:|']
    for name,count in acc['counts'].items():report.append(f'| {name} | {count} |')
    report+=['',f'Complete expected/observed ledger: {identity(OUT/"ACCEPTANCE.json")}.',
             f'Executed/unexecuted lines and reasons: {identity(OUT/"COVERAGE.md")}.',
             f'Per-case executable lines/transitions: {identity(OUT/"LINE_AND_BRANCH_EVIDENCE.json")}.','',
             f"Authoritative journal read-only snapshots before/after deployment: last entry {journal['last']}, identical SHA-256 `{journal['sha256']}`.",
             '## Explicit differences from the dispatch wording and limits','',
             '- Formal preflight a–j and full-size rehearsal are deferred by the explicit waiting point, not represented as passes. No production duration/resource estimate is fabricated.',
             '- cross unknown must now stop before A1 under M3. This changes that old case’s expected timing/open counts despite the test paragraph’s text/new-fields-only wording. All numerical oracles remain unchanged.',
             '- Controller end-to-end tests use an actual subprocess SSH stub on local Linux and a test-only flock substitute; native Windows exclusive handles, full success/failure M5 entries and duplicate publication are tested separately. Real Windows→241 preflight remains pending.',
             '- Linux fixture CLI uses -S to exclude the distro system sitecustomize. Local numerical tests use Python 3.10.12 with numpy/h5py versions matching 241; production is fixed to the recorded Python 3.10.22 path. Production accepts none of the test PYTHONPATH/sitecustomize/CL286_TRACE mechanisms.',
             '- The opened marker follows the requested classification rule; constructor→fsync is not atomic. Hard exit after the marker is tested; hardware failure inside that gap remains a limitation.',
             '- The training epoch check is bounded at five-second polls. Physical file identity, real historical J_S0 reproduction and observed CL168 supports remain runtime checks, not claims inferred from fixture line coverage.',
             '- Earlier development attempts and superseded traces are retained; final acceptance uses only listed passing runs, with controller/preflight version filtering documented in COVERAGE.md. No formal preflight failed or was retried.',
             '', '## Waiting point','',
             '需要后续提供许可依据文件及三组区间；当前 cross_permitted 为 null。收到后先核 SHA、原样复制依据、补入 files 与许可键、重新给绑定摘要，再以同一冻结包执行正式 --preflight。'
             '正式预检任何失败按派发停止报告；不自行改代码重跑。仅有据的操作性问题可说明后重跑一次。不能删除 truth_run_01 或自动重读真值。','']
    new(TASK/'REPORT_CL286_AMENDMENT_02.md','\n'.join(report));print('final reports written')


def deploy_docs():
    names=['CODE_FREEZE_CL286_AMENDMENT_02.md','BINDINGS_CL286_TRUTH.json','BINDINGS_SOURCES_CL286.md','PREFLIGHT_REPORT_CL286.md','REPORT_CL286_AMENDMENT_02.md']
    payload={n:dict(body=base64.b64encode((TASK/n).read_bytes()).decode(),sha256=sha(TASK/n)) for n in names}
    script='''import base64,datetime,hashlib,json,os,pathlib
root=pathlib.Path(ROOT);payload=PAYLOAD;out={}
for name,item in payload.items():
 p=root/name;data=base64.b64decode(item['body'])
 assert not p.exists(),('refuse overwrite',name)
 with p.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
 got=hashlib.sha256(p.read_bytes()).hexdigest();assert got==item['sha256'];out[name]=got
print(json.dumps(dict(at=datetime.datetime.now().astimezone().isoformat(),files=out,preflight_invoked=False)))
'''.replace('ROOT',repr(R)).replace('PAYLOAD',repr(payload))
    remote(script,'DEPLOY_DOCUMENTS_241');print('documents deployed; no preflight invoked')


def sums():
    names=['REPORT_CL286_AMENDMENT_02.md','CODE_FREEZE_CL286_AMENDMENT_02.md','amendment02_deploy.tar',
           'BINDINGS_CL286_TRUTH.json','BINDINGS_SOURCES_CL286.md','PREFLIGHT_REPORT_CL286.md']
    paths=[TASK/n for n in names]+[p for p in sorted(OUT.iterdir()) if p.is_file()]+[PKG/'manifest.json']
    new(TASK/'SHA256SUMS_CL286_AMENDMENT_02.txt',''.join(f'{sha(p)}  {p.relative_to(TASK).as_posix()}\n' for p in paths))
    print(sha(TASK/'SHA256SUMS_CL286_AMENDMENT_02.txt'))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('phase',choices=['package','deploy','freeze','sources','docs','deploy-docs','sums']);opt=parser.parse_args()
    {'package':package,'deploy':deploy,'freeze':freeze,'sources':sources,'docs':final_docs,'deploy-docs':deploy_docs,'sums':sums}[opt.phase]()
