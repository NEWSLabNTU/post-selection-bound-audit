# Only local administrative originals. Derive the exact three pins independently of the launcher.
import json,hashlib,datetime as dt
from pathlib import Path
P=Path(__file__).resolve().parent
T=P.parent
def digest(x):return hashlib.sha256(x).hexdigest()
def value(x):return digest(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii'))
def ck(k,v,w):
 print(k,'observed',v,'expected',w)
 if v!=w:raise ValueError(k)
G='4cd02008691ef2d46a1876ef294adbe225c770734daad3a790a0df12ef6ae642'
doc=(P/'WF7B241_BUILD_A01.md').read_bytes()
ck('grant',digest(doc),G)
s=(P/'CLAIMS_WF7B241_BUILD_A01.txt').read_text('utf8').splitlines()
ck('claims',s[-1],'RESULT: PASS')
ck('filled','draft sha256 after fill: '+G in s,True)
tab={}
for l in doc.decode().splitlines():
 c=l.split(' | ')
 if len(c)==4 and c[0].startswith('C') and c[0][1:].isdigit():
  i=int(c[0][1:]);assert i not in tab
  pp=T/c[2][3:]
  ck(str(i),digest(pp.read_bytes()),c[3])
  tab[i]=pp
ck('number',len(tab),66)
H=lambda n:digest(tab[n].read_bytes())
item=H(1)
J=lambda n:json.loads(tab[n].read_bytes())
cfg=J(40)['241']
D=tab[43].parent/'issue_WF7B241_BUILD_A01'
at='2026-12-22T12:41:02+08:00'
def ns(d):
 v=dt.datetime.fromisoformat(d)
 return int(v.timestamp())*1000000000+v.microsecond*1000
b=ns(at)
ss=J(6)
ck('sealed',ns(ss['analysis_sealed_at'])<b,True)
ck('preserved',ss['item13'],item)
budget=dict(stage='build',interval_ms=10000,dev=2065,limit_bytes=137438953472,added_bytes=118111600640,added_inodes=4096,unreflected_bytes=0,unreflected_inodes=0)
common=dict(owner='Mainline-01a278fd-delegated-WF7B241',signed_at=at,item13_sha256=item,phase='build',attempt=1,truth_join=False,required_free_bytes=118111600640,required_inodes=4096)
permit=dict(common,scope='Wayformer-nuPlan-7b',prior={},inventory_sha256=H(40))
order=dict(common,issue='WF7B241_BUILD_A01',root='/home/thsxw/wf_nuplan_7b_241_a01',not_before_ns=b,expires_ns=b+7200000000000,grant_sha256=G,
 review_sha256=H(48),log_sha256=H(47),accepted=H(8),installation=H(47),parent_sha256=H(19),entry_sha256=H(18),
 analysis=ss['analysis'],analysis_seal_sha256=H(6),analysis_sealed_ns=ns(ss['analysis_sealed_at']),custody_chain_sha256=H(8),
 inventory=H(40),permit=value(permit),exclusive_continuity=True,precheck_before_authorization=True,models=cfg['models'],selected_csv=cfg['selected_csv'],input_roots=cfg['input_roots'],
 s05_limit_bytes=137438953472,s05_sha256=value(budget),meter_sha256=H(45),launcher=H(44),finish=H(46),screen_bytes=155692564480,screen_inodes=108214)
ck('budget',value(budget),'ca7b4a324d2ea87686411210076a35bad1a4744cf39f261b811403985fc8093b')
print('order',value(order),'permit',value(permit),'budget',value(budget))


import base64,shlex,ast
for q,z in [('order',order),('budget',budget),('permit',permit)]:
 ck(q,digest((D/(q+'.json')).read_bytes()),value(z))
code=(D/'start.sh').read_bytes()
ck('start',digest(code),'8086a89552b27407d380b09d5cb88cf9d9a58bb56dfd52005e3ba8494a4df1ae')
stat=(D/'status.sh').read_bytes()
ck('status',digest(stat),'3ad6a7ab4475450b1cc433379916f5df2f9b722e6ff5a64af2b0beca9f8d7e2a')
for name,script in [('start',code),('status',stat)]:
 lines=script.decode('ascii').split('\n',4)
 ck('environment',lines[:4],['set -euo pipefail','umask 077','ulimit -c 0','export CUDA_VISIBLE_DEVICES=""'])
 args=shlex.split(lines[-1])
 if name=='start':
  ck('wrapper',args[:3]+args[4:5],['builtin','printf','%s','|'])
  pkg=json.loads(base64.b64decode(args[3],validate=True))
  want={'launch241.py':H(44),'finish_first.py':H(46),'meter241.py':H(45),'authority/item13.md':H(1),'authority/build01.own':H(8),'authority/build01.install':H(47),'inventory.json':H(40),'authority/build01.order':value(order),'authority/build01.s05':value(budget),'authority/build.json':value(permit)}
  ck('placement count',len(pkg),len(want))
  for key,dig in want.items():ck(key,digest(base64.b64decode(pkg[key],validate=True)),dig)
  args=args[5:]
 ck(name+' cmd',args[:-1],['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','-IB','-c'])
 raw=args[-1]
 tree=ast.parse(raw)
 ck(name+' launcher',digest(ast.literal_eval(tree.body[1].body[0].value)),H(44))
 ck(name+' op',('m["place"]' if name=='start' else 'm["state"]') in raw and value(order) in raw,True)
print('PC-only. No invocation of either script.')

# Joint custody seal was written before this SSH submission. This is a check of start only.
z=P/'WF7B_JOINT_SEAL_20261222.json'
ck('side seal',digest(z.read_bytes()),'c151a9971f0df85354d3e3b423f88a2dd6c817303eec895d00173b24ef2787c5')
j=json.loads(z.read_bytes())
for f,r in {**j['authority_and_audit'],**j['failed_history_only']}.items():ck(f,digest((T/f).read_bytes()),r)
ck('initial',j['prior_unchanged'],H(6))
ck('no join',(j['truth_join'],j['launch']),(False,False))
ck('side',j['version'],'598be300f1aff40f0e2bf39b0751cc331160c5996860f346cd9c9dd67b119624')
d=T/'cl131_post_seed2_tools/phase_b/ssh_log/10448_10.4.42.241'
m=json.loads((d/'meta.json').read_bytes())
ck('meta',(m['n'],m['host'],m['rc']),(10448,'10.4.42.241',0))
ck('original request',digest((d/'request.txt').read_text('utf-8').encode()),digest(code))
ck('request logged',m['request_sha256'],digest(code))
ck('err',digest((d/'stderr.txt').read_bytes()),digest(b''))
ck('err logged',m['stderr_sha256'],digest(b''))
b=(d/'stdout.txt').read_bytes()
ck('stdout',digest(b),'55abf5c9cb1c2813cd92fb9b71f13c6ec9b9461de310d4bbe0907f88347d2ad0')
ck('stdout logged',m['stdout_sha256'],digest(b))
r=json.loads(b)
ck('state',r['status'],'STARTED')
ck('order',r['order'],value(order))
ck('session',(r['issue'],r['began']['session']),('WF7B241_BUILD_A01',)*2)
ck('placement',r['placement'],r['began']['placement'])
ck('watch order',r['began']['order'],r['order'])
ck('access',r['access'],digest((json.dumps(dict(inventory=H(40),phase='build',permit=value(permit)),separators=(',',':'),sort_keys=True)+'\n').encode()))
ck('spent',len(bytes.fromhex(r['spent'])),32)
s0=ns(ss['analysis_sealed_at']);s1=ns(j['sealed_at']);s2=ns(m['start']);s3=r['began']['began_ns']
ck('PC prior seal < supplemental seal < site request',s0<s1<s2,True)
ck('site start in permit window',order['not_before_ns']<=s3<order['expires_ns'],True)
ck('screen',r['space']['sufficient'] and r['space']['bytes']>=order['screen_bytes'] and r['space']['inodes']>=order['screen_inodes'],True)
print('start evidence',ss['analysis_sealed_at'],j['sealed_at'],m['start'],m['end'],s3,'watch',r['began']['pid'])
print('PASS administrative start and ordering. No estimate of the exact first row, no completed build or comparison inferred.')
