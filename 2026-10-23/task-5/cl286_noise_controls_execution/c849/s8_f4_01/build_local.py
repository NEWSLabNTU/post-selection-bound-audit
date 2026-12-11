"""Generate S8 desktop-only adaptation; preserve S7 remote authority and bytes."""
from pathlib import Path
import json,difflib
R=Path(__file__).resolve().parent;S7=R.parent/'s7_f4_01'
for name in ('cl822_scope.py','f4_check.py','f4_predicates.py','SYNTHETIC_BASELINE.md'):
    with (R/name).open('xb') as f:f.write((S7/name).read_bytes())
plan=json.loads((S7/'PLAN.json').read_bytes())
plan['local_roots']['F4a']=str(R.parents[1]/'c849F4aS8')
with (R/'PLAN.json').open('x',encoding='utf-8') as f:json.dump(plan,f,indent=2)
text=(S7/'native_driver.py').read_text(encoding='utf-8')
a=text.index('def gate(');b=text.index('\ndef ssh_argv',a)
replacement='''S7=C.parent/'s7_f4_01'
S8_AUTHORITY='a10206afdcc15be094b909666c7e2837b722a95d896925155933e89e3a9da83a'
REMOTE_APPROVAL='6d893bc25a20fc47552c58fcb43b9e1dffcdf430a491ccd7eab4266a4db32175'
def validate_time(a,now):
    import datetime
    if not datetime.datetime.fromisoformat(a['not_before_utc'])<=now<datetime.datetime.fromisoformat(a['expires_at_utc']):raise ValueError('original approval time window')
def validate_binding(local):
    if local['s8_sha256']!=S8_AUTHORITY:raise ValueError('S8 authority')
    if local['remote_approval_sha256']!=REMOTE_APPROVAL or sha(S7/'APPROVAL.json')!=REMOTE_APPROVAL:raise ValueError('original remote approval')
    a=load(S7/'APPROVAL.json');plan=load(C/'PLAN.json');prior=load(S7/'PLAN.json')
    if a['driver_sha256']!=sha(S7/'native_driver.py'):raise ValueError('original driver identity')
    required=('native_driver.py','f4_guard.py','PLAN.json','SYNTHETIC_BASELINE.md','f4_check.py','f4_predicates.py','cl822_scope.py','run_s8.py','remote_readonly_probe.py')
    if set(local['local_pins'])!=set(required):raise ValueError('local pin set')
    for name in required:
        if local['local_pins'][name]!=sha(C/name):raise ValueError('local identity '+name)
    expected=copy.deepcopy(prior);expected['local_roots']['F4a']=str(B/'c849F4aS8')
    if plan!=expected:raise ValueError('case mapping')
    if sha(C/'SYNTHETIC_BASELINE.md')!=sha(S7/'SYNTHETIC_BASELINE.md'):raise ValueError('baseline identity')
    payload=S7/'payload'
    if a['payload_manifest_sha256']!=sha(payload/'PAYLOAD_MANIFEST.json'):raise ValueError('remote manifest identity')
    for rel,value in load(payload/'PAYLOAD_MANIFEST.json').items():
        if sha(payload/rel)!=value:raise ValueError('original member '+rel)
    if a['uploader_sha256']!=sha(S7/'p14_upload_small_cl562.py'):raise ValueError('original uploader identity')
    if not (a['approved'] is True and a['synthetic_f4_authorized'] is True and a['ruling_sha256']=='5bd475a3c35c20d20ad22df480ff0eb3e00b95c6740ae6a8bdeb0f3bd1add79e' and a['governing_sha256']=='a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111'):raise ValueError('remote authorization chain')
    if a['training_watch']!=load(payload/'RESOURCE_CONFIG.json')['training_watch']:raise ValueError('training binding')
    return a,plan
def gate(path,starting=False):
    import datetime
    if Path(path).resolve()!=S7/'APPROVAL.json':raise ValueError('remote approval path')
    a,plan=validate_binding(load(C/'LOCAL_CONTINUATION.json'))
    if starting:validate_time(a,datetime.datetime.now(datetime.timezone.utc))
    if os.name!='nt':raise ValueError('native desktop required')
    if (C/'STOP_AFTER_CURRENT').exists():raise RuntimeError('STOP_AFTER_CURRENT set')
    if shutil.disk_usage(B).free<80000000000:raise ValueError('desktop free capacity')
    return a,plan
def prepared_records():
    text=(S7/'ssh_records_retry_01/03_prepare_once.stdout.txt').read_text(encoding='utf-8')
    return [json.loads(line[len('P14_PREPARED '):]) for line in text.splitlines() if line.startswith('P14_PREPARED ')]
def verify_archive(info):
    data=base64.b64decode(info['archive_base64'],validate=True)
    if hashlib.sha256(data).hexdigest()!=info['archive_sha256']:raise ValueError('archive identity')
    result={}
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:') as tar:
        for member in tar.getmembers():
            name=member.name
            if not member.isfile() or Path(name).is_absolute() or '..' in Path(name).parts or name in result:raise ValueError('archive member path')
            raw=tar.extractfile(member).read()
            if hashlib.sha256(raw).hexdigest()!=info['members'].get(name):raise ValueError('archive member identity')
            result[name]=raw
    if set(result)!=set(info['members']):raise ValueError('archive member set')
    return result
'''
text=text[:a]+replacement+text[b:]
a=text.index('def local_case(');b=text.index('\ndef case_main',a)
text=text[:a]+'''def local_case(info,plan,approval):
    files=verify_archive(info)
    root=Path(plan['local_roots'][info['case']])
    if root.exists():raise ValueError('local root occupied')
    root.mkdir();task=root/'task';task.mkdir()
    for name,raw in files.items():
        dest=task/name
        if not dest.resolve().is_relative_to(task.resolve()):raise ValueError('archive destination')
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as f:f.write(raw)
    log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()
    with log.open('xb') as f:f.write((C/'SYNTHETIC_BASELINE.md').read_bytes())
    save(root/'PREPARED.json',info)
    return root
''' +text[b:]
needle="    calls=[];snapshots=[];original=CT.ShortConnections.call;ack=CT.acknowledge_snapshot;cfg=load(code/'config.json')"
text=text.replace(needle,needle+'''
    original_main=CT.main
    def timed_main(*args,**kwargs):
        gate(approval_path,starting=True)
        return original_main(*args,**kwargs)
    CT.main=timed_main
''')
with (R/'native_driver.py').open('x',encoding='utf-8') as f:f.write(text)
diff=''.join(difflib.unified_diff((S7/'native_driver.py').read_text(encoding='utf-8').splitlines(True),text.splitlines(True),fromfile='S7/native_driver.py',tofile='S8/native_driver.py'))
with (R/'NATIVE_DRIVER.diff').open('x',encoding='utf-8') as f:f.write(diff)
print('Created S8 desktop source and mapping; no tests or SSH')
