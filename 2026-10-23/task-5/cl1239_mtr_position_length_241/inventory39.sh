set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
echo OPEN39
/usr/bin/python3 -IB - <<'PY'
from pathlib import Path as P
import json,hashlib,sys,os
M=P('/home/thsxw/mtr_formal_241/cl1138_gpu1')
REL='shared/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
PIN={"zero_n2_s08.py":"ea92c9486c0ae8ea4c74069764cb067f815d61559d9ad825c05bfd721220fcc2","zero_n2_s06.py":"a98fcf5d3d3d5d35d4869dfb53c3284b8574bc458c13fbe15006ad1ecedcea43","trial_eval.py":"db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298","common.py":"26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa","__init__.py":"989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126","host_check.py":"e27598899d7e9e31d42b7c690485fed6c9087336f12ea15bd321e5823c2b691e","verify_zero_seg.py":"b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12","entry_determinism.py":"54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f","womd_throughput_gpu0.py":"f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2","mtr_adapter.py":"34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5","editor.py":"048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259","entry.py":"3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe","noise_curve.py":"589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18","noise_reg.py":"4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89","formal_LEDGER_s08.jsonl":"0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55","formal_LEDGER_s06.jsonl":"808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87"}
SEG={"08_4500":"f03ce24f550e395818f1f9453b4b8680a7b7ef15d0727fa7d31d86062f5dbe1e","08_5250":"9b30dd5de7e735f2bb8d2b468e2483f4f57d790a125ccf80f6b0b80e925e17f3","06_750":"d232e34d914d93068fd79c4b057701bb4164e946c183244863ddbea3e4adb1ad"}
PICKS={"08":[5660,5304],"06":[1162]}
GPU='GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
def paths(s):
 x=M/'s08' if s=='08' else M
 return x,x/('rt'+s),x/'pkg',x/'out'/('s08_check' if s=='08' else 's06_order')/'HOST_CHECK_formal_241.json'
def segof(s,k):
 return paths(s)[0]/'out'/('s'+s+'_zero')/'zero'/('seg_%04d_%04d'%(k//750*750,min(5858,k//750*750+750)))
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for data in iter(lambda:f.read(4*1024*1024),b''):h.update(data)
 return h.hexdigest()
def load(p):return json.loads(p.read_bytes())
def check(p,h):
 obs=sha(p)
 print(str(p),h,obs,('OK' if obs==h else 'DIFF'),flush=True)
 assert obs==h,str(p)
def inventory(s):
 x,r,p,hc=paths(s)
 cfg,ck,cs,ks,ts,hs=(
 ('config_s08_a0004.json','epoch=040-bc75ecbce4eb34e50.ckpt.replica','b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b','372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6','96dccc6b15c56b5b2808817e44e2b6bd71ca0cff3e1715be5e54d5b413e4dba7','411a8314a86d49d3d638150c626bdb1d2bb1c6b0d6813d9ea287ea1c3d4442a5') if s=='08' else
 ('config_s06_a0016.json','epoch=040-bc48603ed12b14ec1.ckpt.replica','efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548','37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9','d2d5b27073f642352212eb7eb29d3c6c333d5b4f5b1efc27cf10fc7843515b26','b39cc3cd62c2758f0a97fe0a611659838e1decf5bf1d9dbc4d729b0eacb66293'))
 check(r/cfg,cs)
 check(r/ck,ks)
 check(r/(ck+'.tensor_digests.json'),ts)
 check(r/'runtime/bin/python','181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
 check(hc,hs)
 h=load(hc)
 assert h['pass'] and h['gpu_uuid']==GPU and h['checkpoint_sha256']==ks
 check(P(h['receipt']),h['receipt_sha256'])
 v=load(r/cfg)
 check(r/'shared/intention_A.pkl',v['mtr']['anchors']['sha256'])
 lib=r/'shared/base_site_packages'
 for key,root in [('entry_code_sha256',r/'shared/entry_evo'),('bound_source_sha256',r/'shared/src'),('bound_import_sha256',lib)]:
  for n,d in sorted(v['fields'][key]['value'].items()):
   dest=root/n
   if key=='bound_import_sha256':
    opts=[q/n for q in sorted((r/'runtime/lib').glob('python*/site-packages'))]+[dest]
    dest=next((q for q in opts if q.is_file() and sha(q)==d),dest)
   check(dest,d)
 for root,names in [(r/'tools',['noise_reg.py','noise_curve.py','zero_n2_s'+s+'.py']),(r/'shared/code/derived',['womd_throughput_gpu0.py']),(r/REL,['editor.py','entry.py','mtr_adapter.py']),(r/'shared/code/cl131_post_seed2_tools/tools/cl131',['__init__.py','common.py']),(r/'shared/code/cl722_mtr_trial_dispatch',['trial_eval.py']),(p,['host_check.py','verify_zero_seg.py','formal_LEDGER_s'+s+'.jsonl'])]:
  for n in names:check(root/n,PIN[n])
 b=r/'full_inputs'
 check(b/'INPUT.json','a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390')
 items=load(b/'INPUT.json')['windows']
 for a in sorted({k//750*750 for k in PICKS[s]}):
  t=segof(s,a)
  check(t/'SEG_VERIFIED.json',SEG[s+'_'+str(a)])
  rec=load(t/'SEG_VERIFIED.json')
  assert rec['checkpoint_sha256']==ks
  check(t/'SHA256SUMS.txt',rec['sha256sums_sha256'])
  sums={n:h for h,n in (l.split('  ',1) for l in (t/'SHA256SUMS.txt').read_text().splitlines())}
  check(t/'R_WINDOWS.jsonl',sums['R_WINDOWS.jsonl'])
  check(t/'n2/LEDGER.jsonl',rec['n2_ledger_sha256'])
  ix={row['ordinal']:row for row in map(json.loads,(t/'n2/LEDGER.jsonl').read_bytes().splitlines())}
  for k in PICKS[s]:
   if k//750*750==a:
    item=items[k]; row=ix[k]
    assert row['window_id']==item['meta']['window_id']
    check(b/item['file'],item['sha256'])
    check(t/'n2'/row['file'],row['sha256'])
 print('INVENTORY_OK',s,flush=True)
if __name__=='__main__':
 for s in ['08','06']:inventory(s)

PY
echo CLOSE39
date -Is
