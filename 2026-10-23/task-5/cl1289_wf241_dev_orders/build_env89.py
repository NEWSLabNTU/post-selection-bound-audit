"""Offline. Only previously released configuration, argument and source files."""
from pathlib import Path
import re, json, hashlib, csv
here=Path(__file__).resolve().parent
pins={
 "17": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1258_place\\sign.json",
  "e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c"
 ],
 "18": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1258_place\\20261006.json",
  "a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f"
 ],
 "19": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1258_place\\20261007.json",
  "6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b"
 ],
 "20": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1258_place\\20261008.json",
  "4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21"
 ],
 "22": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1229b_offline\\production.manifest.sha256",
  "1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8"
 ],
 "23": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\launch241.py",
  "4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7"
 ],
 "24": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\launch\\blindfit_launch.sh",
  "6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35"
 ],
 "39": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1271a_readonly\\ARGUMENTS.tsv",
  "0f2bf09c0237a38063bdfd876de3eca5361f6aed285b222a176b0af7a7aa25a2"
 ],
 "46": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1229b_offline\\supervisor.py",
  "9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8"
 ],
 "worker": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\worker.py",
  "15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"
 ],
 "core": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\frozen\\cl162v12\\cl162\\core.py",
  "9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a"
 ],
 "pdiff": [
  "wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\pdiff.py",
  "c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957"
 ]
}
data={}
for i,(p,h) in pins.items():
    b=(here.parent/p).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    data[i]=b.decode('utf-8-sig')
sign=json.loads(data['17'])
host=re.search("gethostname\\(\\)=='([^']+)'",data['23'])[1]
v={a[0]:a[1] for a in sign['packages']}
assert len(sign['packages'])==166
args=list(csv.DictReader(data['39'].splitlines(),delimiter='\t'))
assert len(args)==3 and 'nice -n 19 ionice -c2 -n7' in data['24']
assert "torch.set_float32_matmul_precision('highest')" in data['core']
assert 'torch.use_deterministic_algorithms(True)' in data['core']
rows=[]
for j,a in enumerate(args):
    seed=a['seed']
    s=sign['systems'][seed]
    x=str(18+j)
    b=json.loads(data[x])
    rt=b['runtime']
    assert seed==str(b['system']) and s['binding']==pins[x][1] and s['manifest']==pins['22'][1]
    assert v['torch']==rt['torch'] and rt['device']=='cpu' and rt['cuda_visible_devices']==''
    assert len(b['code'])==43
    for k,path in [('worker','cl449/worker.py'),('core','frozen/cl162v12/cl162/core.py'),('pdiff','cl449/pdiff.py'),('46','cl449/supervisor.py')]:
        assert b['code'][path]==pins[k][1]
    run=b['run_root']
    name='wf'+seed+'_a01'
    rows.append(dict(status='UNSIGNED intended configuration',attempt=name,**a,host=host,device=rt['device'],GPU='none',python=sign['python'][0],build=sign['python'][1],exe_sha256=sign['python'][2],torch=rt['torch'],cuda_build_only=rt['cuda'],numpy=v['numpy'],scipy=v['scipy'],sklearn=v['scikit-learn'],p_diff='float32 network / highest / deterministic',accumulation='float64 standardization and ADE inputs',threads_torch_omp_mkl_openblas=rt['threads'],nice=19,ionice='2/7',cap_s=b['max_runtime_s'],period_s=b['publish_period_s'],manifest_sha256=s['manifest'],binding_sha256=s['binding'],plan_sha256=s['plan'],reservation=run+'/RESERVATION.json',public=run+'/public/'+name+'/RECEIPT.json',handoff=run+'/sealed/s'+seed+'/HANDOFF.bin',seal=run+'/sealed/s'+seed+'/SEAL.json',proposed_external_only='/home/thsxw/cl788/wf1206_exit_cl1273/'+name+'.json',sources=f'sign.json:1; {seed}.json:1; ARGUMENTS.tsv:{j+2}; launch241.py:21,45-63; blindfit_launch.sh:6; supervisor.py:160-170,329-347; worker.py:161-165,238-247; core.py:354-359,416-421; pdiff.py:42-65'))
with (here/'ENV_CL1289_B.tsv').open('x',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,rows[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
for r in rows:print(r['attempt'],r['threads_torch_omp_mkl_openblas'],r['cap_s'],r['public'])
