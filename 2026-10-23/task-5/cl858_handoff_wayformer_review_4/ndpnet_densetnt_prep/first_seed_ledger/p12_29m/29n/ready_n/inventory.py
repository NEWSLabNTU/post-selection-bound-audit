from pathlib import Path
from hashlib import sha256
import json,re
D=Path(__file__).resolve().parent
T=D.parents[5]
O=T/'cl_mainline_coord_resume_20261226/takeover'
N=D.parents[1]/'29n2'
J=N.parent/'joint_n'
R=J/'teacher_r3'
W=D.parents[3]/'post_checkpoint_executor'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log/12825_10.4.42.241'
def sha(p):return sha256(p.read_bytes()).hexdigest()
def txt(p):return p.read_text(encoding='utf8-sig' if False else 'utf-8-sig')
def scan(tag,c):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object|ssh_log\.py)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',c)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b|\$pins\[\d+\]',c,re.I)
    print(tag,'matches',sorted(set(verbs)),'paths/tokens',sorted(set(files)))
rows=[]
for root,n in [(R,6),(D,2)]:
    pre=json.loads(txt(root/'records/prefix.json'))
    for i in range(n):
        for s in txt(root/f'records/c{i}.jsonl').splitlines():
            v=json.loads(s)
            line=pre.get(v['k'],'')+v['c']
            rows.append((v['i'],v['exit']))
            scan('cmd %s rc %s'%(v['i'],v['exit']),line)
print('observed',len(rows),'expected 96', 'errors',[i for i,e in rows if e],'expected 43 84')
assert rows==[(i,int(i in (43,84))) for i in range(1,104) if i not in range(74,81)]
print('Not expanded: polymorphic imports, dynamic paths, ledger indexing inside wrapper, packaging and gate tail. See register.')
def group(d,paths):
    return [d/x for x in paths.split()]
paths=group(O,'P12_NDP_ADMIN_ORDER_29N.md CLAIMS_P12_NDP_ADMIN_ORDER_29N.txt CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt PRIMARY_ORIGIN_AND_SETUP_29N.md CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt')+group(N,'zero.ps1 records/zero.txt pair_n2.py load_n2.py owner_n2.py PLAN2.md verify2.py run.ps1 records/run.txt records/first.txt')+group(J,'zero.ps1 records/zero.txt REQUEST_ADMIN.md single_n.py verify_joint.py PLAN_JOINT.md run.ps1 records/run.txt records/first.txt admin_zero.ps1 records/admin_zero.txt presend.ps1 records/pre.txt records/sent.txt post.ps1 records/post.txt')+group(L,'meta.json request.txt stdout.txt stderr.txt')+group(J/'records','helper_first.ps1 helper_first.txt diag.ps1 diag.txt helper_reason.diff helper_second.ps1 helper_second.txt')+group(R,'zero.ps1 records/zero.txt single_r3.py check_r3.py PLAN_R3.md run.ps1 records/run.txt records/first.txt records/binding.diff RUN_REQUEST.md')+group(D,'zero.ps1 records/zero.txt records/zero_error.txt diag.ps1 records/diag.txt records/zero_reason.diff zero2.ps1 records/zero2.txt PLAN.md origin_local.py run.ps1 records/run.txt records/first.txt inventory.py')+group(W,'REVIEW_WOMD_AB_R5.md DISPATCH_WOMD_NATIVE_INPUTS_AND_SHARED_ACTIONS_r2.md work/DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5.md work/DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_PARTIAL_r2.md work/build_stream.py work/registered_pool.py work/readback_118_r3.py')+group(O,'aux_np_28k/HANDOFF_NDP_28K.md p12_f029_29m/f029.py p12_f029_29m/r2/job29r2.py')+group(D.parents[2],'cl1169_export/DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md')
for base,n in ((R,6),(D,2)):
    paths.append(base/'records/prefix.json')
    paths.extend(base/f'records/c{i}.jsonl' for i in range(n))
for i,p in enumerate(paths,701):
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha(p)))
    if p.suffix in ('.py','.ps1','.sh') and (N in p.parents or J in p.parents or D in p.parents) or p==L/'request.txt':
        scan('src '+str(i),txt(p))
    if L in p.parents:print('log',p.name,'lines',len(txt(p).splitlines()),'bytes',p.stat().st_size)
def take(p,ids):
    for i in ids:
        found=[s for s in txt(p).splitlines() if s.startswith('C%d | sha | '%i)]
        if found:print(found[0])
        else:print('unlisted',i)
take(paths[0],[13,27,1800,3875,3895,4038,5800,5806,5843,5864,5878,5918,5919,5920,5921,5927,5928,5951,5953])
take(O/'P12_FIT_AND_DEV08_ISSUER_29N.md',[5922,5923,5924,5960,5961,5964,5965,5966])
take(paths[4],[5978,5996,6012,6013,6014,6017,6018])
take(D.parent/'HANDOFF_NDP_P12_29N.md',[105,116,117,118,119,122,209,212,215,223,224])
take(T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/PLAN_N.md',[4157])
print('RESULT: PASS')
