from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5180": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
  "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
 ],
 "5181": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_29K.txt",
  "6c04330c17abdaee76163fff447708c8bf21e1b917027b4d78fdc9af492a5df4"
 ],
 "5182": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "5190": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_BASE_ONLY_29L.md",
  "2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b"
 ],
 "5191": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_BASE_ONLY_29L.txt",
  "96cc36ed70d265c0f0ccbad58cfcafd45fb4be3f0bf58e345e22a544223396b5"
 ],
 "5210": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/meta.json",
  "f45b55e65d32594e44f7287496abf4f28766d11cd21f0666c0e7ee6c7421c9c3"
 ],
 "5211": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stdout.txt",
  "2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374"
 ],
 "5212": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5213": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/request.txt",
  "89f15aca57804139a6f114eee91e7082db0f41f934c5db5268680bf5a7622d3c"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [5180,5190]:pair(j)
m=json.loads(v[5210])
check('meta',(m['n'],m['host'],m['rc']),(12803,'10.4.42.241',0))
check('window','2026-12-29T11:58:00+08:00'<=m['start']<=m['end']<'2026-12-29T12:12:00+08:00',True)
print('taipei',m['start'],m['end'])
for k,i in [('request',5182),('stdout',5211),('stderr',5212)]:check(k,m[k+'_sha256'],pins[str(i)][1])
check('request with normalized line endings',v[5213]==v[5182],True)
check('empty err',v[5212],'')
s=json.loads(v[5211])
check('root',sorted(s),sorted('host installation kind modules python scope versions'.split()))
check('candidate',s['kind'],'INSTALL_CANDIDATE_ONLY')
lock=json.JSONDecoder().raw_decode(v[5182].split('LOCK = ',1)[1])[0]
check('hostname',s['host'],lock['host'])
check('scope',s['scope'],dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate'))
check('python',s['python'],dict(path=lock['python'],real=lock['python'],sha256=lock['exe']))
check('modules',sorted(s['modules']),sorted(['numpy','h5py']+list(lock['external'])))
check('install',sorted(s['installation']),sorted(['native','header']+[k+'.'+n for k in ('numpy','h5py') for n in ('RECORD','METADATA')]))
check('software candidates only',bool(re.fullmatch(r'3\.10\.\d+',s['versions']['python'])) and s['versions']==dict(numpy='2.2.6',h5py='3.16.0',python=s['versions']['python']),True)
print('installation reports',s['versions'])
prefix=lock['python'].rsplit('/bin/',1)[0]
lib=prefix+'/lib/python3.10/site-packages/'
paths={k:x[0] for k,x in lock['external'].items()}
paths.update(native=lib+'numpy/_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so',header=prefix+'/include/python3.10/patchlevel.h')
for k in ('numpy','h5py'):
    paths[k]=lib+k+'/__init__.py'
    for n in ('METADATA','RECORD'):paths[k+'.'+n]=lib+k+'-'+s['versions'][k]+'.dist-info/'+n
for k,y in {**s['modules'],**s['installation']}.items():
    check(k+' shape',sorted(y),['path','real','sha256'])
    check(k+' path',y['real']==y['path']==paths[k],True)
    check(k+' syntax',bool(re.fullmatch('[0-9a-f]{64}',y['sha256'])),True)
    if k in lock['external']:check(k+' continuity',y['sha256'],lock['external'][k][-1])
    if k in ('numpy','native'):check(k+' history',y['sha256'],lock[k])
print('Narrow install only, no approval of source / deployment / run / gate')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
