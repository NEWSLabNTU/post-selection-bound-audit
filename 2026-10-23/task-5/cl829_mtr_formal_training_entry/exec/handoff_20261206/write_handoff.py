"""Finalize a source-bound operational handoff after actual resumed updates."""
import hashlib,json
from pathlib import Path

H=Path(__file__).resolve().parent;R=H/'recovery10'
T5=next(p for p in H.parents if (p/'cl131_post_seed2_tools').is_dir())
E=T5/'cl829_mtr_formal_training_entry/exec'
N=E/'formal_training_241_20261202/evo_preparation/gpu1_queue_20261204/nas_switch_20261205'
R9=N/'retry/cuda_recovery/r8/recovery9_20261206'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p):return 'T5\\'+str(p.relative_to(T5)).replace('/','\\')
def save(p,x):p.write_bytes((json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode())

# This must exist only after verify_progress10 returned and was collected.
matches=sorted(R.glob('RECOVERY_READBACK_*.json'))
assert len(matches)==1,matches
rb=json.loads(matches[0].read_bytes());assert rb['last_step']['epoch']==22 and rb['last_step']['global_step']>39921
assert rb['serial_exit'] is None and rb['native_end'] is None
active=json.loads((H/'LATEST_RUNNING_STATUS.json').read_bytes())
record=json.loads(next((R/'observed').glob('*/run_record.json')).read_bytes())
returned=json.loads(next((R/'observed').glob('*/run_record.json')).with_name('RETURNED_FILES.json').read_bytes())
native_id=next(Path(x['path']).parent.name for x in returned['files'] if x['name']=='run_record.json')
jobs=json.loads((R/'observed/6117/TARGET_NAS_PARSE_RECEIPT.json').read_bytes())
authority={
 'source_chat':'01a22fc0-f82a-7f80-8ff3-76b8aef9dcb8',
 'source_type':'Direct owner messages retained in this chat, not a new reviewer ruling',
 'verbatim':[
  '你先让他继续跑起来再交接吧',
  '现在GPU1上面虽然有别人的进程，但是剩余显存够用，马上继续续跑',
  '如果GPU1上剩余显存不够那就GPU0，反正马上继续续跑',
  '另有计算进程不要紧，只要剩余显存够，就可以启动。正常报告同期 GPU、CPU 和 I/O 读数就行',
  '需要恢复计算时沿用原运行身份及既有恢复流程。',
  '第二份的副本通过NAS上传到Lab Drive就行，142上面的MTR训练也是这样的',
  '个人配额足够，请放心',
  '那就把 NAS 归档阶段的等待、重开和补传处理好，保留 241 上的检查点，不要因为 NAS 超时重跑已经完成的轮次。',
  'S1 补充与最终启动审查由审查（4）接续处理。',
  '请记得：任务完成后记得清理掉PC端的副本，以防挤占空间。',
  '悠着点，连续多次SSH等操作容易被台大计算机中心的防火墙识别导致SSH超时，操作的时候请注意点，而且需要减少没必要的自动审核。',
  '好的，迁移完成后直接接续推进就行，不用等我指示，如果你要审核，就发给[@Wayformer 装批修订审查（4）](thread://01a230ba-6922-7f03-8aef-c7b99bde15e4?hostId=local) 就行，然后审核结果让它审完后直接发你就行。'
 ],
 'executor_interpretation':[
  'Ordinary continuation of the same designated science is already authorized; do not ask again for routine path/time budget adapters.',
  'GPU1 preferred, GPU0 fallback explicitly allowed; do not terminate others or alter shared device settings.',
  'Preserve 241 originals and use NAS as second copy. PC is not needed by the new compute/archive path.',
  'Extra receipt wait does not change science/compute steps; retain timeouts and finish existing transfers rather than recomputing finished epochs.',
  'No new monitors, protection framework, unrelated tests or S1 reruns. Existing finite queue remains the only server-side serial launcher.',
  'Clean the listed PC checkpoint payloads after all three seeds finish and copies/receipts are confirmed, not during the current seed.',
  'Batch low-frequency SSH; use saved rasdial NEWSLAB442 connection if the actual VPN link drops, without exposing credentials or changing NEWSLAB215.',
  'Existing reviewer chat may receive actual needed review directly; read_thread first if relying on its current contents.'
 ]}
save(H/'SESSION_AUTHORITY.json',authority)

current=json.loads((E/'CURRENT_WOMD_241_NAS.json').read_bytes())
current.update(observed_utc=active['observed_utc'],status='running_after_third_cuda_recovery',
 server_work_root='/home/thsxw/mtr_formal_241/fr10',server_package_root='/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery10',
 server_serial_pid=rb['serial_launch']['pid'],active_attempt='cl829-mtr-womd-s20261006-a0010',active_training_pid=rb['launch']['pid'],
 verified_last_step=active['last_step'],status_script=str(R/'read_current.sh'),status_readback=str(H/'LATEST_RUNNING_STATUS.json'),cuda_recovery_readback=str(matches[0]),
 status_disposition=str(H/'HANDOFF_CL829_WOMD_241_20261206.md'),
 first_seed_eta_stale=True,eta_stale_reason='Previous ETA preceded the third CUDA timeout. Recompute from complete resumed production epochs; no new benchmark.',
 gpu_assignment_rule='GPU1 preferred; direct owner now also permits GPU0 fallback if GPU1 memory is insufficient. Existing free-memory threshold retained; competing jobs allowed.',
 nas_new_publisher_production_publications_observed=list(range(4,22)))
current['historical_attempts_preserved']=[f'a{i:04d}' for i in range(1,10)]
save(E/'CURRENT_WOMD_241_NAS.json',current)
save(H/'CURRENT_POINTER_AFTER_RESUME.json',current)

sources=[
 ('startup readback',matches[0]),('latest two-sample running readback',H/'LATEST_RUNNING_STATUS.json'),('current immutable pointer',H/'CURRENT_POINTER_AFTER_RESUME.json'),
 ('latest failed attempt',H/'LATEST_STATUS_SUMMARY.json'),('full failed samples',H/'LATEST_STATUS_SAMPLES.json'),
 ('direct owner authority',H/'SESSION_AUTHORITY.json'),('three parsed configurations',R/'observed/6117/TARGET_NAS_PARSE_RECEIPT.json'),
 ('current loaded native record',next((R/'observed').glob('*/run_record.json'))),
 ('current entry producer',R/'prepare_resume10.py'),('finite serial consumer',R/'run_three_seeds_nas.py'),
 ('used submission, do not rerun',R/'launch_resume10.sh'),('current safe status',R/'read_current.sh'),
 ('bounded startup verification, not routine status',R/'verify_progress10.sh'),('prelaunch walk',R/'WALK_RESUME10.md'),
 ('prelaunch pass receipt',R/'CLAIMS_WALK_RESUME10_2.txt'),('actual adapter diff',R/'PREPARE_DIFF.txt'),
 ('PC payload cleanup condition and exact names',N/'PC_PAYLOAD_CLEANUP_WHEN_COMPLETE.json'),
 ('NAS retry readback',N/'retry/RECOVERY_VERIFICATION.json'),
 ('NAS transport limits',N/'NAS_TIMEOUT_READBACK_20261205.json'),
 ('owner has no administrator access',R9/'OWNER_PERMISSION_REPLY.json'),
 ('previous prelaunch walk, context',R9/'WALK_RESUME9.md'),
 ('stale earlier ETA',R9/'FIRST_SEED_ETA.json'),
 ('current discipline pointer',T5/'cl635_skills_release_active/ENVIRONMENT.md'),
 ('current gate readme',T5/'cl958_reviewer_tools_v6/r3/README_v6.md'),
 ('current gate',T5/'cl958_reviewer_tools_v6/r3/gate_all.py'),
 ('earlier accepted formal release, context',T5/'cl858_handoff_wayformer_review_4/gate_cl829_formal_launch/RELEASE_CL829_WOMD_241_THREE_SEEDS.md')]
index=[{'role':role,'path':rel(p),'sha256':sha(p),'bytes':p.stat().st_size} for role,p in sources]
index.append({'role':'research-core skill read this turn','path':'C:\\Users\\12254\\.codex\\skills\\research-core\\SKILL.md','sha256':sha(Path('C:/Users/12254/.codex/skills/research-core/SKILL.md'))})
save(H/'SOURCE_INDEX.json',index)

text='''# CL829 MTR WOMD execution handoff — {{NOW}}

Tier 2 - A wrong continuation can waste registered training or break checkpoint identity; recover from the published lineage and exact loaded configuration.
Action: none

## Read this first: training has been restored

The owner explicitly required training to resume before this handoff [C05]. The current attempt is **cl829-mtr-womd-s20261006-a0010**, running on physical **GPU1** of **10.4.42.241**, user **thsxw** [C01][C02][C14]. It resumed the qualified epoch-21 checkpoint and has produced genuine epoch-22 optimizer updates [C01][C14]. This is an observed running state at **OBSERVED**, not a promise that no later failure can occur [C14].

- Serial driver PID: SERIAL_PID; native training PID: CHILD_PID. Match `/proc/PID/stat` start ticks and boot identity in the readback rather than trusting a reused PID [C01].
- Last verified update: epoch **22**, microbatch **BATCH/7602**, global step **GLOBAL_STEP** [C14]. Complete published checkpoint frontier remains **21/40** for the first seed [C01][C03].
- Completed epoch-21 checkpoint: `/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0009/checkpoints/epoch=021-b33deb0b3e9d64d1b.ckpt`, SHA-256 `a5a79bcc62e4735b35f7fb8764ef718468438f7784397286440e5d96c963492e`, global step **39921**. The native parent-chain qualification and RNG restoration at completed epoch 21 were read back [C01][C03][C07].
- Later designated seeds **20261007** and **20261008** have not started as of the snapshot. They remain serially queued in the finite driver; each seed is **40 epochs** [C01][C06][C08].

The new driver is detached on the server [C09]. Ending this chat, switching chats, turning off the PC or losing its VPN does not stop this server compute/archive path [C06][C07][C09]. No autonomous training restart loop has been added [C06]. A nonzero child exit preserves the failure and ends the finite queue; the successor must inspect and apply the existing recovery process [C06][C08][C09][N01].

## Immediate successor steps

1. Read this file, its adjacent latest PASS receipt, `SOURCE_INDEX.json`, `CURRENT_POINTER_AFTER_RESUME.json` and the bound current readback. The live pointer is `T5\\cl829_mtr_formal_training_entry\\exec\\CURRENT_WOMD_241_NAS.json`; it is mutable and can become newer than this immutable handoff [C01][C02][C04].
2. Perform one batched current-state read with the existing script; it takes two samples in one SSH session and reports GPU, CPU, I/O, actual process identity, progress and exits [C10]:

```powershell
python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl829_mtr_formal_training_entry/exec/handoff_20261206/recovery10/read_current.sh --timeout 100
```

3. If a0010 is still advancing, leave it running. Do not rerun `prepare_resume10.py`, `launch_resume10.sh`, old migration stage/stop/begin scripts or any prior startup command; those are already used, exclusive-create artifacts bound to an earlier state [C06][C08][C09][N01].
4. Update actual completed epochs and elapsed-time estimate using existing complete production timing and archive events. Separate batch/supply time from NAS publication waits and lost incomplete work. The old `FIRST_SEED_ETA.json` is stale after the third CUDA failure; neither a fast prefix nor the historic two-week budget proves end-to-end completion [C02][C04][N01].
5. When the first seed has a native finished terminal, qualified epochs 1 through 40, and readable NAS replicas/receipts, the existing finite driver qualifies the chain and proceeds to the next designated seed. Read its actual seed-complete and final serial-exit evidence; a wrapper exit alone does not establish training completion [C06][N01].

Use few SSH handshakes, not busy polling. The NTU firewall may throttle repeated connects. If a tool output truncates, parse the existing local raw `stdout.txt`; never repeat SSH merely to recover lost display output. The wrapper may return local zero while its recorded remote rc is nonzero: read `meta.json` and the `[ssh_log] ... rc=` result [C04][N01].

## Exact live paths and identity

All server paths below are on **241**, under the existing accepted task ownership. PC `T5` means `D:\\Codex\\2026-10-23\\task-5` [C02][C07].

| Item | Exact path or identifier |
|---|---|
| Task root | `/home/thsxw/mtr_formal_241` |
| Current package | `/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery10` |
| Finite driver / control | `/home/thsxw/mtr_formal_241/nas_cuda_recovery10` |
| Short private work root | `/home/thsxw/mtr_formal_241/fr10` |
| Current native output | `/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0010` |
| Launch / child exit | `fr10/s20261006/{launch.json,exit.json}` under task root |
| Serial identity / terminal | `fr10/{serial_launch.json,serial_exit.json}` under task root |
| Driver submission / streams | `nas_cuda_recovery10/{serial_submission.json,serial_stdout.txt,serial_stderr.txt}` |
| Native record / steps / events | Current output `runs/NATIVE_RUN_ID/{run_record.json,step_log_rank0.jsonl,run_events.jsonl,timing_rank0.jsonl,run_end_record.json}` |
| Native run ID | `NATIVE_RUN_ID` |
| Interpreter | `/home/thsxw/cl870_mtr_5090_short/venv/bin/python` |
| GPU1 | `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`, PCI `00000000:04:00.0` |
| GPU0 fallback | `GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f` |

The latest direct owner instruction permits GPU0 if GPU1 lacks free memory. The restored package uses GPU1 because it passed the inherited **22528 MiB free** rule; another compute process is explicitly allowed. Do not require an idle card or stop other users. A later necessary fallback is an authorized scheduling adapter: preserve frozen science and bind the actual selected device/configuration; do not hot-switch a live CUDA process [C05][C06][N01].

At the startup readback, MTR PID 1693936 used 20464 MiB on GPU1; another process PID 1694492 used 10422 MiB and the card had 1229 MiB free. GPU0 had 21662 MiB free. These are concurrent readings after startup, not a promise of future headroom. The last vmstat interval reported user/system/idle/I/O-wait 43/10/46/1 and block input/output 53560/104 KiB per second. Native progress and the complete raw resource readings are retained in the readback [C01].

The launch-bound three-config receipt is `recovery10/observed/6117/TARGET_NAS_PARSE_RECEIPT.json`, SHA-256 `7b673ea5b212ae65631d8c75f0d8f529435e2a234a003c6cac32baf79fd8d1a0`. The first seed config SHA-256 is `4b6ce37aaded1449e9021c867f1d333578436b9a0ae3c4f3a074b73e5f347e68`; the other seed digests and exact full JSON files are adjacent. Actual native loaded bytes, config digest, canonical binding and RNG restoration were compared in the startup readback [C01][C07].

## Scientific contract and completed work

This is formal **MTR WOMD training**, three designated seeds **20261006, 20261007, 20261008**, serial, **40 epochs per seed**. Preserve the sample cohort and order, model, anchors, input tensors, optimizer, scheduler, seed identity and training recipe. The current loaded recipe uses native CUDA attention v2, FP32 `32-true`, matmul precision `medium`, deterministic true, benchmark false, batch 64, accumulation 4, workers 8 and persistent workers false. The frozen workload is 486484 samples, 7602 microbatches and 1901 optimizer updates per complete epoch; the last microbatch has 20 samples [C07][C08].

The canonical scientific config fingerprint is `62db9531ad516569962af558c6aa42f1116d3b300ee781918c9e359822ffefcb`; the input manifest digest is `efbb23349cc9d1c944ad2e80113ac3a8ef9c6fed8ef1c4b7a62ce659ef2cc597`. a0010 copies all seventeen native entry modules unchanged from a0009; only continuation identity, parent metadata, private paths and application bindings were adapted. Original registration binds the designated science; the continuation registration appends the actual attempts [C01][C07][C08].

EVO migration and the scientific S1 acceptance are credited from the prior accepted line. Do not redo migration, S1, old throughput benchmarks or add unrelated tests. Formal inputs are already at `/mnt/evo/thsxw/mtr_formal_241_evo_20261202/products/<shard>/lzf/{0.h5,file_list.pkl}`; output checkpoints stay on the mechanical-disk task root. Historical migration comprised 100 shard roots / 200 files and 207710120718 bytes. HDD input originals were retained. The old dataset evacuation and old-path symlinks were completed; `cl417_exposure`, environment and the `womd_train/cache_v2` symlink relationship remain preserved. Old WOMD raw data may serve NDPNet/DenseTNT and is not disposable [C04][C07][N01].

The original formal governing release is indexed as context at `cl858_handoff_wayformer_review_4/gate_cl829_formal_launch/RELEASE_CL829_WOMD_241_THREE_SEEDS.md`, with its adjacent WALK and EVIDENCE. Source index binds the current adapter evidence and earlier records rather than claiming this handoff freshly re-audited the entire historical dispatch chain [C04][N01].

## Checkpoint / NAS contract: no PC dependency

241 saves and retains each complete source checkpoint first. NAS second copies are under `/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/<seed>`. Mount identity is `fuse.sshfs`, source `thsxw@140.112.28.100:/home`; the mounted task directory is the only archive write target. A replica is `<checkpoint-name>.replica`, with `.replica.tensor_digests.json`; the source sidecar is `<checkpoint>.tensor_digests.json` [C03][C07][C11].

The publisher is synchronous: fully save/rename/hash the 241 checkpoint, then transfer/reopen/resume `.replica.part`, verify a retained prefix before append, and verify full SHA and per-tensor readback before native publication. The native event sequence distinguishes archive attempts, wait and completion. No missing acknowledgment is success. Original 241 checkpoints remain even after a successful NAS copy [C07][C11][N01].

The accepted narrow timeout adapter uses a byte-derived attempt window `max(7200, ceil(2*source_bytes/(128*1024))+600)`; for the current 783998557-byte file this is 12563 seconds. This is a conservative wait budget, not measured throughput. Recognized transient failures reopen/retry with 60/120/240/300-second backoff; the total retry wait has no fixed training-failure deadline. Integrity/nontransient failures remain explicit failures. SIGALRM cannot guarantee escape from kernel uninterruptible I/O [C04][C07][C11][N01].

There is no known reusable noninteractive NAS credential on 241. Existing mount availability does not prove automatic recovery after a fully lost mount; authenticated restoration may still be necessary. The owner did not remember an available credential, and passwords/private keys must not be exposed or searched indiscriminately. Do not modify or unmount a shared mount. Preserve local checkpoints, finish existing copy/receipt work, and never recompute a fully saved epoch just because archive acknowledgment failed [C04][C05][C11][N01].

Continuation metadata must preserve inherited `replica_migration` mapping the earlier PC descriptor to the accepted NAS descriptor. `entry_checkpoint.binding_config_sha256` excludes mutable restart/mount status but uses this compatibility mapping for the legacy canonical binding. Extend actual cumulative attempt registration and all necessary bound parent lineages / verification roots. File presence alone is insufficient: resolve and qualify the checkpoint using native publication and post-complete budget records. Use `prepare_resume10.py` only as the read template for a later distinct attempt; it is already executed and must not be rerun [C07][C08][N01].

## Failure history, uncertainty and authorized recovery

| Attempt | Disposition |
|---|---|
| a0001 | Original HDD run too slow; no completed checkpoint used for recovery. |
| a0002 | EVO worker SIGKILL after 5739 microbatches; cause unconfirmed, no complete checkpoint. Bounded HDF5 handle repair was accepted. |
| a0003 | Completed epoch 1; PC receipt wait expired, then existing file copy/publication was completed without replaying epoch 1. |
| a0004 | Resumed epoch 1, completed epoch 2, controlled native stop for NAS transition. |
| a0005 | Completed epoch 3, controlled native stop for the narrow NAS retry adapter. |
| a0006 | First CUDA timeout, Dec 5 13:24:41 Taipei, incomplete epoch 4, last complete epoch 3. |
| a0007 | Executor private AF_UNIX socket path exceeded its limit; zero updates. Its own process tree was removed after identity checks; all records retained. |
| a0008 | Short `fr8` fixed that startup path defect; complete epochs 4–16. Second CUDA timeout Dec 6 05:02:53, incomplete epoch 17. |
| a0009 | Complete epochs 17–21, with NAS publication. Third CUDA timeout Dec 6 16:21:56, epoch 22 microbatch 4575/7602, global step 41064. |
| a0010 | Current restored attempt, fresh short `fr10`, resume checkpoint 21, genuine epoch-22 updates verified. |

The first rows summarize retained history indexed in the current source/parent chain. The latest fatal events and present restoration have direct bound readbacks; no attribution to a specific input, NAS, OOM or another user's job is established [C01][C03][C04][C07][N01].

The kernel execution timeout attribute was previously read as enabled. That is a fact about the device, not proof of the originating fault. Kernel NVRM/Xid logs are inaccessible to this account; the owner answered “没有，没有权限” about administrator access. Do not ask the same question again. No watchdog disabling, Xorg/driver modification, GPU reset, power change, profiling run, blocking CUDA mode or extension rebuild is authorized by this recovery. The repeated timeout cause remains unresolved [C04][C12][N01].

If another genuine CUDA timeout occurs, a new process is required; preserve failed streams, exit, native events, latest published checkpoint and partial-epoch position. Resume the same designated scientific identity using a new cumulative attempt and short private work root, native optimizer/scheduler/RNG restoration and existing qualification flow. Do not count lost partial work as a finished epoch; do not repeat completed epochs. Ordinary in-scope recovery is already authorized, and scientific deviations or shared-system changes require the relevant authority [C05][C08][N01].

## PC cleanup, reporting and coordination

Cleanup is still pending. After **all three** seeds finish and the retained 241 originals plus NAS copies/readbacks are confirmed, clean only the PC checkpoint payload names in `PC_PAYLOAD_CLEANUP_WHEN_COMPLETE.json`, then record actual removal. There are two early checkpoint payloads, each with archive and transfer hard-link names; deleting only one name does not release its bytes. The transfer `stdout.txt` entries in that manifest are binary payloads, not ordinary text logs. Preserve metadata, acknowledgments, server originals and NAS replicas. Do not perform cleanup now [C05][C13][N01].

The existing review chat is **Wayformer 装批修订审查（4）**, local thread ID `01a230ba-6922-7f03-8aef-c7b99bde15e4`. The owner permits direct coordination when review is actually needed and direct return of its result. Use `read_thread` before relying on current referenced-chat contents; no message was sent by this handoff. Do not reopen settled GPU, NAS or routine recovery decisions simply to add another review round [C05][N01].

Current research-core and `cl635_skills_release_active/ENVIRONMENT.md` point to **reviewer tools v6**, daily entry `python -B cl958_reviewer_tools_v6/r3/gate_all.py DRAFT --t5 ROOT --expect-sha PRIOR_RETURNED_SHA`. This handoff uses v6. Older v5 PASS receipts are historical evidence within their original scope, not v6 acceptance. Copy SHA values only from already returned tool output, use the filled file digest and adjacent PASS receipt, and do not reopen unchanged science [C04][N01].

On this PC, Python is 3.9: use LF bytes / encoding-safe writes; `Path.write_text(newline=...)` is unavailable. Avoid CRLF in remote heredoc scripts. The source/receipt collector decodes base64 from the saved raw SSH log and checks sizes/digests locally; it is a transport materializer, not a scientific test. Long remote temporary roots previously broke AF_UNIX sockets, hence the short `fr10` work root [C04][C08][N01].

## Existing read-only status access

```access
READ | pc | T5\\cl829_mtr_formal_training_entry
READ | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log.py
WRITE | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log
RUN | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
READ | 241 | /home/thsxw/mtr_formal_241
```

These entries describe the immediate status read only; repair and training writes retain their separately bound existing authority. The two historical Linux strings under PC are the wrapper's old allowlist literals; its actual new logs go to the PC SSH-log directory [C05][N01].

## Reading closure and remaining open work

Read as current premises: research-core, ENVIRONMENT, v6 README and gate entry, failed a0009 saved readback, actual recovery producer/consumer and adapter diff, three-config parse receipt, direct owner continuation authority, actual launch/native readback, PC cleanup manifest and permission reply. Unchanged native code is credited at exact loaded digest; the full current native record and source index provide paths for any necessary consumer inspection. One context closure is the prior ETA; one incidental closure is the prior prelaunch walk, both indexed and kept historical [C01][C04][C07][C08][N01].

Still open: recurrent CUDA root cause, future full-run survival, actual remaining end-to-end duration, completion/receipts for all designated seeds, and final PC payload cleanup. This handoff does not grant truth/evaluation access, authorize new seeds or change frozen science. It does not declare the entire research task complete [C01][C05][N01].

```claims
CLAIMS
N01 | nocode | Existing owner-authorized scope, historical context, successor operating instructions and explicitly unresolved limits; no new scientific ruling or guarantee of continuous execution.
```
'''
replacements={'OBSERVED':active['observed_utc']+' (client timezone Asia/Taipei = UTC+08)',
 'SERIAL_PID':str(rb['serial_launch']['pid']),'CHILD_PID':str(rb['launch']['pid']),
 'BATCH':str(active['last_step']['batch_idx']+1),'GLOBAL_STEP':str(active['last_step']['global_step']),
 'NATIVE_RUN_ID':native_id}
for a,b in replacements.items():text=text.replace(a,b)
binds=[('C01',matches[0]),('C02',H/'CURRENT_POINTER_AFTER_RESUME.json'),('C03',H/'LATEST_STATUS_SUMMARY.json'),
 ('C04',H/'SOURCE_INDEX.json'),('C05',H/'SESSION_AUTHORITY.json'),('C06',R/'run_three_seeds_nas.py'),
 ('C07',next((R/'observed').glob('*/run_record.json'))),('C08',R/'prepare_resume10.py'),('C09',R/'launch_resume10.sh'),
 ('C10',R/'read_current.sh'),('C11',N/'retry/RECOVERY_VERIFICATION.json'),('C12',R9/'OWNER_PERMISSION_REPLY.json'),('C13',N/'PC_PAYLOAD_CLEANUP_WHEN_COMPLETE.json'),('C14',H/'LATEST_RUNNING_STATUS.json')]
text=text.replace('CLAIMS','\n'.join(f'{i} | sha | {rel(p)} | {sha(p)}' for i,p in binds))
p=H/'HANDOFF_CL829_WOMD_241_20261206.md';p.write_bytes(text.encode())
print('HANDOFF',p,sha(p))
print('CURRENT_NATIVE',native_id,'PID',rb['launch']['pid'],'STEP',rb['last_step'])
