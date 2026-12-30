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
 "5182": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "5490": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md",
  "73055eb2e89e29980ed50b2853373442908979d7e83ce556366b3d981629c8b1"
 ],
 "5491": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_ORIGIN_29L.txt",
  "e387d72372f1a942dc56aff6b453ef3683d61ceb821959f9b0d08d32372b68d7"
 ],
 "5500": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_DEPLOY_READ_29L.md",
  "9d75ff08c944fdbd67174c2c4fe147c0fe34ea68c272fe74674125a59d29b0da"
 ],
 "5501": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_DEPLOY_READ_29L.txt",
  "bdc61fe7d780c5c95eac0eb85e21508a174f5ed3a8fece8588b0e60ba56fd351"
 ],
 "5540": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/meta.json",
  "e9b7128485b5ae00e2272d2645d73f29c560222ae8fcfd01f83053c98ca7c17e"
 ],
 "5541": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/stdout.txt",
  "f10d291e60ce872bb518daba2f65eed192a65c0f62fc51a9896f870b53fd52bb"
 ],
 "5542": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5543": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/request.txt",
  "615cc2d1977a88ce90a76d96411551cd5152b55099f4931ce10fde80e35abe75"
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

for j in [5490,5500]:pair(j)
r=json.loads(v[5540])
check('meta',r,dict(n=12811,host='10.4.42.241',rc=0,request_sha256=pins['5460'][1],start="2026-12-29T12:27:41+08:00",end="2026-12-29T12:27:41+08:00",stdout_sha256=pins["5541"][1],stderr_sha256=pins["5542"][1]))
check('actual request',sha(v[5543].encode()),pins['5460'][1])
check('empty errors',v[5542],'')
a=json.loads(v[5541])
i=json.JSONDecoder().raw_decode(v[5460].split('INNER = ',1)[1])[0]
lock=json.JSONDecoder().raw_decode(v[5182].split('LOCK = ',1)[1])[0]
e=lock['external']
check('kind',a['kind'],'DEPLOYMENT_OBSERVATION_ONLY')
check('seed',a['seed'],20261006)
check('step',a['step'],'01_s06_f3')
check('host',a['host'],lock['host'])
check('sizes',[len(i),len(e),len(a['files'])],[15,4,19])
check('full list',sorted(a['files']), sorted([*i,*e]))
for k,t in {**i,**e}.items():
    f=a['files'][k]
    check(k+' path and digest',[f['path'],f['real'],f['sha256']],[t[0],t[0],t[-1]])
    if k in e:check(k+' size',f['size'],t[1])
    else:check(k+' nonempty',type(f['size']) is int and f['size']>0,True)
check('control',a['control'],'/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3')
print('control sample only',a['control_ids'])
print('NO_EXECUTION_OR_GRANT')

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
