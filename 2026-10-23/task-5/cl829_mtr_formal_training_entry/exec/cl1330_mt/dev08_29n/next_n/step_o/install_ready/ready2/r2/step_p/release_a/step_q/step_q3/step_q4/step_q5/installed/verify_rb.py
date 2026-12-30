from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
import json
from types import ModuleType
from datetime import datetime, timezone, timedelta
P={
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "412": [
  "cl131_post_seed2_tools\\tools\\cl131\\ledger.py",
  "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
 ],
 "413": [
  "cl131_post_seed2_tools\\tools\\cl131\\semantics.py",
  "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
 ],
 "414": [
  "cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py",
  "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
 ],
 "730": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_8_INSTALL_29Q5_r3.md",
  "8dce800aa7736a1e5def2943051682ec0af73aa8317fe24c7777cb366bea4329"
 ],
 "731": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_8_INSTALL_29Q5_r3.txt",
  "c9cb2eb9f0fd4c1cb31f9ce9bfd757a1382b5f302b6db58c12528571abf51d2e"
 ],
 "780": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12867_10.4.42.241\\meta.json",
  "18e50704701107e284b48fac6ffc3f1a4242d76c4ec23c402d181acfb06cab0c"
 ],
 "782": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\installed\\records\\return.txt",
  "62f4cbc64de4298a2cf173ba792c8157da284717370e405d2f6c305ea49bae87"
 ],
 "5821": [
  "cl131_post_seed2_tools\\tools\\cl131\\__init__.py",
  "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
 ],
 "5822": [
  "cl131_post_seed2_tools\\tools\\cl131\\common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
 ],
 "5823": [
  "cl131_post_seed2_tools\\tools\\cl131\\scoring.py",
  "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "7189": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "7695": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\INSTALL_CL131_29Q4.sh",
  "e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1"
 ],
 "7696": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\RELEASE_4.json",
  "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
 ],
 "7697": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\THREE_4.txt",
  "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
 ],
 "7719": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CONTACT_4.json",
  "9b13e68288e729edefabbbacd76b2f367dc9c7f3677ee81c1fb1f545ed02af14"
 ],
 "7720": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CL131_A_8.zip",
  "84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7"
 ],
 "7721": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\readback_4.py",
  "330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b"
 ],
 "7722": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\EXPECTED_4.txt",
  "5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940"
 ]
}
self_pin()
P['plan']=[str((D/'PLAN_RB.md').relative_to(T)),sys.argv[2]]
P['proof']=[str((D/'CLAIMS_PLAN_RB.txt').relative_to(T)),sys.argv[3]]
plan=ticket('plan','proof')
ck('locked script',any(sys.argv[1] in x for x in plan),True)
order=ticket(730,731)
for k in (7695,7696,7720,7721,7722,7719,7189,7697):
    ck('dispatch binding '+str(k),[x for x in order if x.startswith('C'+str(k)+' | ')],
       ['C'+str(k)+' | '+('exec' if k in (7695,7721,7189) else 'sha')+' | T5\\'+P[str(k)][0]+' | '+P[str(k)][1]])
pin(7189)
source=pin(7721)
receiver=ModuleType('readback_4')
exec(compile(source,'readback_4.py','exec',dont_inherit=True),receiver.__dict__)
pins={k:P[str(i)][1] for k,i in [('request',7695),('release',7696),('archive',7720)]}
wire,release,bundle=pin(7695),pin(7696),pin(7720)
contract=json.loads(pin(7719))
ck('pins from order',pins,contract['pins'])
ck('other pins',(sha(pin(7697)),sha(source)),(contract['three_sha256'],contract['receiver']))
expected=pin(7722)
sources={Path(P[str(i)][0]).name:pin(i) for i in [5821,5822,5823,7165,411,412,413,414]}
returned=pin(782).decode('utf-8-sig')
ck('return by coordinator',all(x in returned for x in ('P06_8_INSTALL_29Q5_r3','原号 #12867','台北23:14:03–07','原岗交还双零退',P['780'][1])),True)
number=12867
outer=0 # attested in the separate coordinator return above
base=(T/P['780'][0]).parent
ck('only original folder',base.name,'12867_10.4.42.241')
print('LOCAL TIME',datetime.now().astimezone().isoformat())
raw=pin(780)
meta=json.loads(raw)
print('RETURNED META',meta)
ck('identity and returned rc per coordinator',(meta['n'],meta['host'],meta['rc'],outer),(number,'10.4.42.241',0,0))
for k,v in [('start','23:14:03'),('end','23:14:07')]:
    stamp=datetime.fromisoformat(meta[k])
    ck(k+' explicit timezone',stamp.tzinfo is not None,True)
    ck(k+' Taipei',stamp.astimezone(timezone(timedelta(hours=8))).isoformat(),'2026-12-29T'+v+'+08:00')
def raw_file(name):
    file=base/name
    ck('regular '+name,file.is_file() and not file.is_symlink(),True)
    b=file.read_bytes()
    print('SAVED',name,len(b),len(b.splitlines()),sha(b))
    return b
req=raw_file('request.txt')
ck('dispatch wire LF and first command',(b'\r' not in wire,wire.startswith(b'nvidia-smi')), (True,True))
ck('wrapper text log exact accepted Windows or literal LF',req in (wire,wire.replace(b'\n',b'\r\n')),True)
ck('request full SHA after wrapper line endings',sha(req.replace(b'\r\n',b'\n')),pins['request'])
ck('request wire digest',meta['request_sha256'],pins['request'])
out=raw_file('stdout.txt')
err=raw_file('stderr.txt')
ck('saved stdout SHA',sha(out),meta['stdout_sha256'])
ck('stdout frozen SHA',sha(out),P['7722'][1])
ck('actual and predicted frame bytes equal',out==expected,True)
ck('saved stderr SHA',sha(err),meta['stderr_sha256'])
ck('empty stderr',err,b'')
ck('static contract',(contract['authorization'],contract['expected_only']),(False,True))
print('READBACK_4 ON ORIGINAL LOG, EXTERNAL EXIT BY COORDINATOR')
answer=receiver.readback(pins,wire,release,bundle,sources,number,meta,outer,out,err)
ck('static release only',(answer['status'],answer['authorization'],answer['first_installation'],answer['release'],len(answer['files'])),
   ('STATIC8_ONLY',False,'UNVERIFIED',pins['release'],8))
for n,b in sources.items():
    k='cl131' if n=='__init__.py' else 'cl131.'+n[:-3]
    path=contract['import_root']+'/cl131/'+n
    ck(k,answer['files'][k],{'path':path,'real':path,'sha256':sha(b)})
ck('unchanged receiver',sha((T/P['7721'][0]).read_bytes()),P['7721'][1])
self_pin()
print('RESULT: PASS')
