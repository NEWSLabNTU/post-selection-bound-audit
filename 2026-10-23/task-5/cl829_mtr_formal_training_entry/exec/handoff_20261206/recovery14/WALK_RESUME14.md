# CL829 seventh CUDA recovery — 2026-12-07 12:54

Tier 2 - An incorrect resume could replay credited epochs or waste registered compute; recover from qualified epoch 35 while preserving all failure evidence.
Action: launch T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery14\launch_verify14.sh

The designated seed 20261006 stopped at the seventh CUDA launch timeout in attempt a0013 at 09:21:16 +08 on 12-07, in epoch 36; completed publication runs through epoch 35 at global step 66535 with its NAS archive done in one attempt, no epoch-36 checkpoint exists, and the failed native process and its finite driver are gone [C01]. 241 was unreachable by SSH from 04:26 until about 12:49; the host did not restart during that time (up since 2026-09-17) and a0013 kept training until the timeout [C01]. The user saw the stop on the lab panel and, once SSH worked again, asked to continue [C17][C18]. The user asked before sleeping to resume seed 06 promptly whenever it stops, and earlier not to rerun it [C11][C12].

The a0013 producer has been adapted for the new attempt, parent and checkpoint bindings, with no other line changed [C03][C09]. The new attempt is a0014, package evo_nas_cuda_recovery14, control nas_cuda_recovery14 and short work root fr14; the driver differs from the a0013 copy in the package and work-root lines alone [C04][C10]. On 241 the preparation copied native modules byte for byte, resolved all three configurations, kept the scientific binding equal to the trained parent and qualified the epoch-35 parent under the existing lineage and publication rules [C06][C08].

The returned seed-06 configuration extends the parent roots and verification roots of a0013 by one a0013 entry each, keeps replica_migration and the restart basis unchanged, and the seed-07 and seed-08 configurations differ from a0013 in the application binding alone [C13][C14].

At 12:52 GPU1 had 26739 MiB free with another user's process 3853517 using 5382 MiB, above the inherited 22528 MiB admission rule; GPU0 had 20798 MiB free with processes 3652370 and 3696497 [C08]. The owner allowed starting beside other compute processes when free memory suffices, and GPU0 if GPU1 lacks memory [C07][C15]. This package keeps GPU1 because its admission passed; the driver rechecks identity and free memory immediately before the child starts and waits if the rule fails [C04].

Execution uses the finite driver, which leaves a training failure for explicit recovery instead of restarting it [C04]. The same connection then reads startup back for at most 700 seconds: fresh updates in epoch 36 starting at global step 66535, RNG restored at completed epoch 35, loaded configuration and entry code equal to the bound ones, and process I/O, GPU and CPU readings [C05]. Already credited epochs 1 to 35 are not recomputed [C03][C05].

The recurring CUDA timeout cause remains unconfirmed; this recovery does not claim to repair it [C01][N01].

## Scope and walk

Producer inputs are the failed a0013 package, exit and events, the qualified epoch-35 lineage and its archive receipt [C03]. Consumers are the parsed three-seed receipt, the finite serial driver, the existing native launcher and the bounded startup readback [C04][C05]. The new native output root is distinct; source roots and historical receipts stay unchanged [C03]. A wrong source configuration, invalid checkpoint or existing output fails preparation; a wrong receipt or script binding or a live prior task process fails submission [C03][C05]. No new test suite is introduced [N01].

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
READ | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /mnt/evo/thsxw/mtr_formal_241_evo_20261202
READ | 241 | /usr/local/cuda-12.8
READ | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
```

The native system and runtime read scope inherit the accepted formal release; this table records existing task scope, not a grant over other users or shared driver settings [N01].

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6233_10.4.42.241\stdout.txt | bfc0a615f499c9993a1324ef02ef6b9bd37d4562608948aaf9ce51f3f715072e
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery14\prepare_resume14.py | 6f0346ead0f8fd11bd2e8c3cad94579e17f9577f757413d8af973beb17b3f46b
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery14\run_three_seeds_nas.py | f8afb6f504b405888d96dca2adebd068efd1dd39756b37275f24834abe0b7fac
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery14\launch_verify14.sh | 3057b3a7f153993d5e96f153cc1f6c02b75e560424c8ce6e4f91e6015b1e046b
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery14\observed\6235\TARGET_NAS_PARSE_RECEIPT.json | f377e0ee434a07087459316607bd6396cc3dd3fdeed14e4e9c7552a5c7f9b32c
C07 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 18 | contains "另有计算进程不要紧，只要剩余显存够，就可以启动"
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6235_10.4.42.241\stdout.txt | 97305cc2e31f27a90424b1372c2cabbf97009189a9b74c59893161cf611cd949
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery14\PREPARE_DIFF.txt | c73a8be6f3bbdbe2617e1699a691beb2265726c639001dfc0f6702dc2b8c8804
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery14\DRIVER_DIFF.txt | 3ae26d229d71cf741450c489a73c1acbea8c108bc8728ab27568003d181ada0c
C11 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\night_watch_20261207\USER_INSTRUCTION_20261207_NIGHT_POLL.md | 6 | contains "如果06停下来了你就赶快让它续泡"
C12 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery11\USER_INSTRUCTION_20261206_RESUME06.md | 9 | contains "不要重跑，切记千万不要重跑，是续跑"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery14\CHECK_PREPARED14_ROOTS_1.txt | 042d2c70f15267763414718f9e38b9f9cbaab8007d549f9b54dec59703183621
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery14\CHECK_PREPARED14_1.txt | 5bb5b75858787a338d89d2f871aaabdffb5954159620c4a5b5e5372e00b64898
C15 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\SESSION_AUTHORITY.json | 17 | contains "如果GPU1上剩余显存不够那就GPU0"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\night_watch_20261207\EVENT_20261207_1009_USER_SEES_STOPPED.md | 3 | contains "我在实验室面板看到已经停了"
C18 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\night_watch_20261207\USER_INSTRUCTION_20261207_1249_CONTINUE.md | 5 | contains "ssh通了，请继续"
N01 | nocode | Owner-authorized ordinary recovery within retained scientific and storage limits; no new scientific acceptance or claim of fault resolution.
```
