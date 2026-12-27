"""CL1285. Offline hashes, exact tar diffs and timing arithmetic. No entry import."""
from pathlib import Path as P
import ast,datetime as dt,hashlib,tarfile,json,difflib
OUT=P(__file__).resolve().parent
T=OUT.parent
refs={
 "C14": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\REPORT_CL1206C_142.md",
  "efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1"
 ],
 "C15": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\host142r2\\phase.py",
  "43a2ee41efa82fc7412bb6078a106d0e5505ee0a45cf74ee84bda898bb5a3b78"
 ],
 "C16": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\host142r2\\forward142.py",
  "88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b"
 ],
 "C17": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\host142r2\\census.py",
  "234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635"
 ],
 "C18": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\host142r2\\inventory.review.json",
  "27c19cd9613da37cc873073dc7bbb5524ddf3a771ff4e71c0766a9a83943039a"
 ],
 "C19": [
  "cl788_wayformer_ledger_stage_b\\records\\full02_r6_package\\CL788_FULL02_R6.tar",
  "6934865bbc312877016188100590bf1b928591e6e5b2bfd2e211f690f6c2ee71"
 ],
 "C20": [
  "cl788_wayformer_ledger_stage_b\\records\\FULL02_DEPLOY_AND_LAUNCH_06_RAW.txt",
  "d7f1b9bf9c27413258bb414982fc912bfaacc10b818bd2c728c5d383066f42c5"
 ],
 "C21": [
  "cl788_wayformer_ledger_stage_b\\records\\FULL02_R7_SEQUENCE_LAUNCH_RAW.txt",
  "2b02f373aaf2fdc507428737d28d51c950ef5949ddad6d6d65eda51a3324a158"
 ],
 "C22": [
  "cl788_wayformer_ledger_stage_b\\SHA256SUMS_CL788_CODE_r6.txt",
  "34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a"
 ],
 "C23": [
  "cl788_wayformer_ledger_stage_b\\code\\run_stage_b_r6.py",
  "0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4"
 ],
 "C24": [
  "cl788_wayformer_ledger_stage_b\\records\\s20261006_formal_first_readback\\formal_header.json",
  "147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b"
 ],
 "C25": [
  "cl788_wayformer_ledger_stage_b\\records\\S07_FOUR_FLIPS_READBACK_20261206_02_RAW.txt",
  "0f41b6a70858cbf531e8c19a04bf1f767edc8019b8cbbd2d5070be6b256b7887"
 ],
 "C26": [
  "cl788_wayformer_ledger_stage_b\\records\\S08_STATUS_20261205_03_RAW.txt",
  "1a8eb75d2782252776042048f6e5dc4bd01f2d5bfed9a6c5eceb0e10bbb10a1a"
 ],
 "C27": [
  "cl788_wayformer_ledger_stage_b\\records\\S08_PACKING_INVESTIGATION_20261206_01.json",
  "dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb"
 ],
 "C28": [
  "cl788_wayformer_ledger_stage_b\\code\\model.py",
  "1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7"
 ],
 "C29": [
  "cl788_wayformer_ledger_stage_b\\code\\project_r2.py",
  "a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07"
 ],
 "C30": [
  "cl788_wayformer_ledger_stage_b\\code\\production_ledger_r3.py",
  "cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6"
 ],
 "C31": [
  "cl788_wayformer_ledger_stage_b\\code\\production_ledger_r6.py",
  "dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9"
 ],
 "C32": [
  "cl788_wayformer_ledger_stage_b\\code\\prechecks_r2.py",
  "13b88bf6c610f2247997552a8a518219338ae4e9d10534d3415889388e05f5fc"
 ],
 "C33": [
  "cl788_wayformer_ledger_stage_b\\code\\controls_r5.py",
  "28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82"
 ],
 "C34": [
  "cl788_wayformer_ledger_stage_b\\code\\r6_scope.py",
  "f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7"
 ],
 "C35": [
  "cl471_wayformer_training\\cl787_stage_a\\wfledger\\__init__.py",
  "1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782"
 ],
 "C36": [
  "cl471_wayformer_training\\cl787_stage_a\\wfledger\\adapter.py",
  "21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a"
 ],
 "C37": [
  "cl471_wayformer_training\\cl787_stage_a\\wfledger\\history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "C38": [
  "cl471_wayformer_training\\cl787_stage_a\\wfledger\\ledger.py",
  "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"
 ],
 "C39": [
  "cl471_wayformer_training\\cl787_stage_a\\wfledger\\storage.py",
  "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
 ],
 "C40": [
  "cl471_wayformer_training\\cl787_stage_a\\wfledger\\preflight.py",
  "bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2"
 ],
 "C46": [
  "cl788_wayformer_ledger_stage_b\\records\\s20261006_formal_first_readback\\formal_gpu.json",
  "454abe58bee86252fa9da18dc5c5849aa22b258539d76b551051d8c9c76d866b"
 ],
 "C47": [
  "cl788_wayformer_ledger_stage_b\\records\\S07_FORMAL_AVAILABLE_BINDINGS_20261205.json",
  "37728d09cc86370983e06b2e290ffd05a2cf64e1bfae60f525df468472571722"
 ],
 "C49": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\host142r2\\build142.py",
  "88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13"
 ],
 "C59": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\host142\\forward142.py",
  "88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b"
 ],
 "C65": [
  "cl1206_wf_nuplan_7b_142_dispatch\\SUPPLEMENT_CL1206C_CONVERSION_AND_LOG_r2.md",
  "4ef4fded8ce6f371e5489bf11e370ae7f8c3e94a00d3bd9a66f0592a27c858df"
 ],
 "C66": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\CLAIMS_REPORT_CL1206C_142.txt",
  "1e3fe2aaba4ce22e0d81144769edea98677b68ad833ec21fd3df533532c3e180"
 ]
}
def H(b):return hashlib.sha256(b).hexdigest()
def path(i):return T/refs['C'+str(i)][0]
def data(i):return path(i).read_bytes()
def obj(i):return json.loads(data(i))
def record(i,l):return json.loads(data(i).splitlines()[l-1].split(b' ',1)[1])
def ts(i):
    return dt.datetime.fromtimestamp(path(i).stat().st_mtime,dt.timezone(dt.timedelta(hours=8))).isoformat()
def write(f,s):
    with (OUT/f).open('xb') as stream:stream.write((s.rstrip()+'\n').encode())
def table(f,rows):
    write(f,'\n'.join('\t'.join(map(str,row)) for row in rows))
for _,(p,h) in refs.items():
    assert H((T/p).read_bytes())==h,p
s=obj(18)['sources']
files=[['role','source','dev_member','dev_sha256','review_sha256','bytes_review','diff','review_line_count']]
patch=[]
def row(i,name,devpath=None,role='GPU path'):
    old=tar.extractfile(devpath).read() if devpath else None
    raw=data(i)
    assert H(raw)==s[name],name
    delta='absent' if old is None else ('equal' if old==raw else 'different')
    files.append([role,'C'+str(i),devpath or '-',H(old) if old is not None else '-',H(raw),len(raw),delta,len(raw.splitlines())])
    if old!=raw:
        patch.extend(difflib.unified_diff([] if old is None else old.decode().splitlines(),raw.decode().splitlines(),
            devpath or '/dev/null','review/'+name,lineterm=''))
with tarfile.open(path(19),'r') as tar:
    for i in (23,22):
        assert tar.extractfile(path(i).relative_to(T).as_posix()).read()==data(i)
    for i in range(28,41):
        name=('wfledger/' if i>=35 else '')+path(i).name
        row(i,name,path(i).relative_to(T).as_posix(),'projection support' if i==29 else 'forward dependency')
    for i in (15,16,17,49):
        name=path(i).name
        assert not any(P(f).name==name for f in tar.getnames())
        row(i,name,None,{15:'stage',16:'stage',17:'require helper imported',49:'upstream project'}[i])
    base=path(35).relative_to(T).parent
    package={P(f).name:H(tar.extractfile(f).read()) for f in tar.getnames() if P(f).parent==base and f.endswith('.py')}
def fingerprint(x):
    return H(json.dumps(sorted(x.items()),ensure_ascii=False,separators=(',',':')).encode())
six={k.split('/')[1]:v for k,v in s.items() if k.startswith('wfledger/')}
dev=fingerprint(package)
h6=fingerprint(six)
head0=obj(24)
head1=record(25,2)['value']['headers']['formal']
head2=obj(27)['scope_and_headers']['header_identity']
records=record(26,10)['records']
meta={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(data(16)).body if isinstance(n,ast.Assign)}
times=[obj(46),obj(47)['formal_step']['gpu'],records['formal.step.json']['gpu']]
runs=[['seed','dev_evidence','dev_hold','location','dev_pack','dev_torch','dev_precision','dev_card','wall_s','dev_model_vs_forward142_L58_59','dev_pkg','review_six_pkg_if_only','review_extra_absent']]
for i,(head,timing) in enumerate(zip((head0,head1,head2),times)):
    seed=20261006+i
    lock,ck,conf=meta['LOCKS'][seed]
    m=head['model']
    want=dict(checkpoint_sha256=ck,config_sha256=conf,source_sha256=meta['SOURCE'],epoch=150,model='Wayformer',
        torch='2.11.0+cu128',device='cuda:0',deterministic=True,precision='float32/highest')
    hold=head['fixed_permutation_hold'] if i<2 else records['model_check.step.json']['fixed_permutation_hold']
    batch=head['batch_size'] if i<2 else obj(27)['scope_and_headers']['batch_size']['formal']
    runs.append([seed,['C24:1+C46','C25:2+C47','C26:10+C27'][i],hold,'HEADER' if i<2 else 'model_check.step',batch,m['torch'],m['precision'],
        timing.get('card',timing.get('cuda_visible')),timing['wall_seconds'],m==want,head['code_sha256'],h6,','.join(sorted(set(package)-set(six)))])
    assert head['code_sha256']==dev and batch==128
assert all(r[6]=='equal' for r in files[1:14])
assert data(16)==data(59)
history=[['ref','file','mtime_Taipei_not_creation_proof','sha256']]+[['C'+str(i),path(i).relative_to(T),ts(i),H(data(i))] for i in [59,65,16,14,66]]
full=sum(x['wall_seconds'] for x in times)
proxy=full*4817/2915/3600
hours=dt.timedelta
cases=[['06_start','06_end','07_end','08_end','build_ready','gpu_earliest','gpu_later','prejoin_early','prejoin_late','h_to_20_min','h_to_20_max','h_to_29_min','h_to_29_max']]
for initial in (dt.datetime(2026,12,15,21),dt.datetime(2026,12,16,2,51)):
    for shift in (0,12,24):
        t=initial+hours(hours=shift)
        times2=[t+hours(hours=h) for h in (0,8,16.5,25,39,41,44,43+proxy,48+proxy)]
        cases.append([x.strftime('%m-%d %H:%M:%S') for x in times2]+[round((dt.datetime(2026,12,k)-x).total_seconds()/3600,3) for k in (20,29) for x in times2[-1:-3:-1]])
print('same module',len(files)-5,'dev',dev,'if six',h6,'sum,proxy,hours,minutes/100',full,proxy,full*100/2915/60)
print(*[v[1:5]+v[9:11] for v in runs[1:]],sep='\n')
print(*cases,sep='\n')
table('SOURCES_CL1285.tsv',files)
write('CHANGES_CL1285.diff','\n'.join(patch))
write('DRIVER_CL1285.diff','\n'.join(difflib.unified_diff(data(23).decode().splitlines(),data(16).decode().splitlines(),
     'dev/run_stage_b_r6.py','review/forward142.py',lineterm='')))
table('BINDINGS_CL1285.tsv',runs)
table('HISTORY_CL1285.tsv',history)
table('SCHEDULE_CL1285.tsv',cases)
