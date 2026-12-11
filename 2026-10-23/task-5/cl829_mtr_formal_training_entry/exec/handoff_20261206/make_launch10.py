import difflib,hashlib,json,re
from pathlib import Path
HERE=Path(__file__).resolve().parent;R=HERE/'recovery10'
T5=next(p for p in HERE.parents if (p/'cl131_post_seed2_tools').is_dir())
R9=T5/'cl829_mtr_formal_training_entry/exec/formal_training_241_20261202/evo_preparation/gpu1_queue_20261204/nas_switch_20261205/retry/cuda_recovery/r8/recovery9_20261206'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def adapt(text,mapping):
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping,key=len,reverse=True)),lambda m:mapping[m.group()],text)
def put(name,text):(R/name).write_bytes(text.replace('\r\n','\n').encode())
receipt=R/'observed/6117/TARGET_NAS_PARSE_RECEIPT.json'
assert sha(receipt)=='7b673ea5b212ae65631d8c75f0d8f529435e2a234a003c6cac32baf79fd8d1a0'
mapping={'evo_nas_cuda_recovery8':'evo_nas_cuda_recovery9','evo_nas_cuda_recovery9':'evo_nas_cuda_recovery10','nas_cuda_recovery8':'nas_cuda_recovery9','nas_cuda_recovery9':'nas_cuda_recovery10','fr8':'fr9','fr9':'fr10','c02db756809ad3c4a2c345907c38a22bfd34af9af3bd6be950d3c8c12c1fbc42':sha(receipt),'ad09ec7d4f7c930df8ad9d8c5d697b08beeb782b37cb561dc76caeb637696ae9':sha(R/'run_three_seeds_nas.py'),'Second CUDA-timeout':'Third CUDA-timeout','epoch16':'epoch21'}
put('launch_resume10.sh',adapt((R9/'launch_resume9.sh').read_text(encoding='utf-8'),mapping))
config=json.loads(receipt.read_bytes())[0]['config']['sha256']
put('verify_progress10.sh',adapt((R9/'verify_progress9.sh').read_text(encoding='utf-8'),{'fr9':'fr10','a0009':'a0010','evo_nas_cuda_recovery8':'evo_nas_cuda_recovery9',"step['epoch']==17":"step['epoch']==22",'30418':'39923','30416':'39921',"first['epoch']==17":"first['epoch']==22",'at_completed_epoch\']==16':"at_completed_epoch']==21",'ad45d9bf5172907f2ca52bf9e644b36cc785c5af59e49ce6c4e96f5b129b3554':config}))
authority={'source':'Owner direct messages in current chat 01a22fc0-f82a-7f80-8ff3-76b8aef9dcb8','latest_verbatim':['你先让他继续跑起来再交接吧','现在GPU1上面虽然有别人的进程，但是剩余显存够用，马上继续续跑','如果GPU1上剩余显存不够那就GPU0，反正马上继续续跑'],'interpretation':'Resume the designated current scientific seed from its latest qualified checkpoint. Prefer GPU1 with existing free-memory admission; GPU0 is explicitly permitted as fallback. Do not terminate competing processes. Current package retains GPU1 because latest free memory passes admission.'}
put('CURRENT_OWNER_AUTHORITY.json',json.dumps(authority,indent=2,ensure_ascii=False)+'\n')
def rel(p):return 'T5\\'+str(p.relative_to(T5)).replace('/','\\')
binds=[('C01','sha',HERE/'LATEST_STATUS_SUMMARY.json'),('C02','sha',T5/'cl131_post_seed2_tools/phase_b/ssh_log/6117_10.4.42.241/stdout.txt'),('C03','exec',R/'prepare_resume10.py'),('C04','exec',R/'run_three_seeds_nas.py'),('C05','exec',R/'launch_resume10.sh'),('C06','sha',receipt),('C07','sha',R/'CURRENT_OWNER_AUTHORITY.json'),('C08','exec',R/'verify_progress10.sh'),('C09','sha',R/'PREPARE_DIFF.txt')]
walk='''# CL829 third CUDA recovery — {{NOW}}

Tier 2 - An incorrect resume could replay credited epochs or waste registered compute; recover from qualified epoch 21 while preserving all failure evidence.
Action: launch LAUNCH_PATH

The designated seed 20261006 stopped at the third CUDA launch timeout in a0009, with completed publication through epoch 21 and global step 39921. The incomplete epoch 22 has no complete checkpoint. Both failed training and its finite driver are gone [C01][C02].

The existing producer has been adapted only for the new attempt, parent and checkpoint bindings. The new attempt is a0010, package evo_nas_cuda_recovery10, control nas_cuda_recovery10 and short work root fr10. Native modules are copied byte for byte; the canonical scientific binding equals the accepted trained parent. All three configurations resolve and the epoch-21 parent qualifies under the existing lineage and publication rules [C02][C03][C06][C09].

The source checkpoint and NAS receipt are retained. GPU1 has 23337 MiB free in the preparation snapshot, above the inherited 22528 MiB admission rule; another process on that card is allowed. The driver rechecks identity and free memory immediately before launch. Host memory, output disk and NAS mount identity were read together [C02][C04].

Direct owner instructions require immediate continuation before handoff and allow GPU0 if GPU1 lacks memory. This package retains GPU1 because its latest admission passed; fallback remains an authorized scheduling option, not an additional scientific run [C07][N01]. Frozen sample order, inputs, FP32 recipe, optimizer, scheduler, native archive retry and designated three-seed serial order are retained. No S1, benchmark, diagnostic kernel workload or shared-system modification is included [C03][C04][C09][N01].

Execution uses the finite driver, which leaves training failures for explicit recovery rather than automatically restarting. Fresh native updates in epoch 22, restored RNG at completed epoch 21, loaded config/code equality and resource readback establish actual continuation. Already credited epochs 1 through 21 are not recomputed [C04][C05][C08].

The recurring CUDA timeout cause remains unconfirmed. This recovery does not claim to repair it; kernel logs are inaccessible and the owner has confirmed no administrator access. Existing checkpoint originals, NAS replicas and historical PC payloads remain retained [C01][C03][N01].

## Scope and walk

Producer inputs are the failed a0009 package, exit/events, qualified epoch-21 lineage and archive receipt. Consumers are the parsed three-seed receipt, finite serial driver, existing native launcher and the bounded startup readback. The new native output root is distinct; source roots and historical receipts stay unchanged. Wrong source config, invalid checkpoint or existing output fails preparation; wrong receipt/script binding or a live prior task fails submission. No new test suite is introduced [C03][C04][C05][C08].

Current research-core and ENVIRONMENT v6 apply to this document; prior scientific acceptance and historical v5 receipts retain their original scope. Missing evidence is the CUDA root cause and the eventual end-to-end completion, neither established by a launch [N01].

```access
READ | pc | T5\\cl829_mtr_formal_training_entry
READ | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log.py
WRITE | pc | T5\\cl829_mtr_formal_training_entry\\exec
WRITE | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log
RUN | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log.py
RUN | pc | RUNTIME_LOCAL
READ | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /mnt/evo/thsxw/mtr_formal_241_evo_20261202
READ | 241 | /usr/local/cuda-12.8
READ | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
```

The native system/runtime read scope and task IPC inherit the accepted formal release. This access table records existing task scope, not a grant over other users or shared driver settings [N01].

```claims
CLAIM_LINES
N01 | nocode | Owner-authorized ordinary recovery and retained scientific/storage limits; no new scientific acceptance or claim of fault resolution.
```
'''.replace('LAUNCH_PATH',rel(R/'launch_resume10.sh')).replace('RUNTIME_LOCAL',rel(R)).replace('CLAIM_LINES','\n'.join(f'{cid} | {kind} | {rel(p)} | {sha(p)}' for cid,kind,p in binds))
put('WALK_RESUME10.md',walk)
for n in ('launch_resume10.sh','verify_progress10.sh','WALK_RESUME10.md'):
    print(n,sha(R/n))
