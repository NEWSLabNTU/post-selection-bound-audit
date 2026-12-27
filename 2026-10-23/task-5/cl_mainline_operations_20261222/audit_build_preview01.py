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
ck('no prepare', (tab[43].parent/'issue_WF7B241_BUILD_A01').exists(),False)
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
print('Administrative preview only, no dispatch.')
