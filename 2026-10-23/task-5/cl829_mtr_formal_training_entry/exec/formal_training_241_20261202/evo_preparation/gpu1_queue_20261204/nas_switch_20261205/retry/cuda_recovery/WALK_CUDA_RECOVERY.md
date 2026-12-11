# CUDA infrastructure recovery — 2026-12-05 13:33

Tier 2 - An incorrect recovery could waste compute or replay credited epochs; recover using retained complete checkpoints and native lineage.
Action: launch T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\launch_cuda_resume.sh

The designated seed's a0006 child and serial driver exited after a CUDA launch timeout, at epoch 4 microbatch 7400/7602 and global step 7553. The attempt saved no checkpoint and emitted no NAS archive events. Its process is gone; complete epochs 1..3 remain the qualified recovery prefix [C01][C02]. The error was reported during a batch device transfer; the original CUDA operation responsible is unconfirmed [C01][N01].

GPU1 currently responds to driver queries, reports recovery action None, and has 32129 MiB free. System kernel-log access is restricted, so the absence of readable kernel entries does not establish absence of a driver fault [C02][N01]. No GPU reset, driver setting, diagnostic CUDA workload or other user's process is changed [C04][N01].

Use the existing registered infrastructure-recovery basis and owner instruction to continue the designated scientific identity through the existing recovery flow. Prepare a0007 from a0005's complete epoch-3 checkpoint, with cumulative attempt history retaining failed a0006. The incomplete fourth epoch must be repeated; completed epochs 1..3 are credited [C03][C05][N02].

The target producer copied the seventeen native entry modules byte-for-byte, retaining the NAS retry implementation and scientific recipe [C05]. The three target configurations passed resolution, flow, MTR option and application checks. The epoch-3 parent qualified, its canonical scientific binding matched, and the failed branch was retained without crediting any fourth-epoch checkpoint [C03][C05]. Existing scientific acceptance and S1 are credited; this recovery adds no scientific test or tolerances [N02].

Input: the qualified epoch-3 checkpoint on 241 and the unchanged frozen training inputs. Writes: new `/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery_20261205` package, `formal_training_nas_cuda_recovery_20261205` work root, `nas_cuda_recovery_20261205` control and fresh a0007 output. Source checkpoints, failed output, NAS destinations and PC payloads remain retained [C04][C05]. The finite driver uses the existing GPU1 admission and three-seed sequence; it contains no automatic training restart loop [C04][C06]. The spend is the original remaining scientific training plus the recorded lost incomplete epoch [C01][C03][N02].

Acceptance uses existing native qualification and actual launch/loaded-code/RNG/next-epoch readback. A fresh CUDA process is a recovery attempt, not proof that the root cause is fixed. No additional benchmarks or simulated faults are requested [C03][C04][N01][N02].

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5795_10.4.42.241\stdout.txt | 35b1809f2081dca009f35d4afdf092bef75e19dd72543fc67dd2c825e4327b1e
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5798_10.4.42.241\stdout.txt | 7d73a0ef9250c016f76a69cd974fcfdeabdc063ac655fa480b04f2eb1a1e639a
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5800_10.4.42.241\stdout.txt | 0fcdddbb1e2dc9c5fc6cc338aeba5e695efcfac8dc231cb46653f9b97de26876
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\launch_cuda_resume.sh | ec76bacf90aaa81988ae697c0a30f1b95f2d619cbffdbc5156657744a4e13f89
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\prepare_cuda_resume.py | 2df2275bafc8e6aff6bbecc7b514e14c285eff2f83f92f9f8949c28e36a9fc0f
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\cuda_recovery\run_three_seeds_nas.py | dfbd9459ced9a41b8ee3dd96746985dc112c8da5b7cd94d0a397a15a27246f50
N01 | nocode | Explicit diagnostic limits and the scope of this recovery; no asserted hardware diagnosis or proof of lasting recovery.
N02 | nocode | Existing owner-authorized training/recovery scope and credited scientific acceptance; this is an unchanged-recipe infrastructure continuation.
```
