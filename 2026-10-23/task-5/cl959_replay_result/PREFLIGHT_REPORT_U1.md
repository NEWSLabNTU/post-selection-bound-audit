Step-0 check of RULING_CL878_WOMD_ENDPOINT_OUTPUTS_r2.md. I read only files under /home/claude/rp/wce75d4d4. My first `find` listing was denied by the permission classifier. After that I opened only named paths. All claim SHAs and claim lines match: C01, C02 (also matches dev34.tar.sha256), C03 = ego_scorer.py:120, C04 = seed_main.py:327, C05/C06 = spec:393/394. The spec SHA matches CL876's C04.

**BLOCKING**

1. **"实现第 3 节第 2 条要改动任一条臂现有的选轨迹或打分逻辑 … 停下来问" (§6) will fire during normal, correct work.** This is types 5, 1 and 2.
   - All arm gains come from the frozen core `cl298_core.score_ext`. The adapter promises an "Unchanged core" (womdr/arms.py:1-3).
   - The core returns only ADE gains plus s_choice and donor_choice (cl298_core.py:442). C-eval's table offsets `Etil` are deleted inside the core (cl298_core.py:174-177). The N6 corrected trajectories and S's realised swaps never leave the core, except through `_debug`, which is "synthetic tests only" (cl298_core.py:148, 436-437).
   - So an FDE for N6, C-eval or S(F0) needs either a change to the core's scoring or a re-implementation of the arms in the adapter.
   - The bound source CL876:37 even says "修改留在 RAM 的臂评分". The executor has to stop before writing any code.

2. **"除新增的一列与两个聚合字段外，与 dev34 相同" (§3.3) cannot hold together with "沿用…过闸种子…聚合单位与本项相同" (§3.2).** This is type 1.
   - The registered W4 and W2 average each scene over the passing seeds (spec:393-394).
   - That pooling runs in the joint step, which reads the per-scene gains back from each seed's ARM_GAINS.csv (readings.py:170-183, joint_main.py:28).
   - A pooled FDE mean therefore needs new per-scene, per-seed FDE columns on disk: at least N6, C-eval and S(F0), or two difference columns. That is more than one store column plus two aggregate fields.

3. **"随后直接交 241 的 A 放行材料，按 CL877 第 2 节第 3 条一次交齐" (§4.3) cannot be done under "FORBID | 241 | *" (access block, line 59).** This is type 3.
   - CL877 §2.3 requires a read-only check of 241's current memory and disk headroom, plus what CL417's second pair and MTR WOMD are using (CL877 NOTE:29).

4. **"本件两项并进存在检查与 D 的那一轮读取前修订，一次写齐" (§4.1) refers to a draft the executor cannot read.** This is type 3.
   - The existence-check / D revision draft is neither bound nor listed under READ, and it is not in the materials.
   - The amendment must also edit the frozen addendum 04 (A:429-430, per CL876:37). The original at cl428_womd_addendum04_freeze is not authorised. Only the candidate's copy can be read (dev34/governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md:429-430, which matches).

**MINOR**

5. **"W1 至 W3、…概率加权与 FDE 版本不加" (§2, line 20) contradicts §1.2,** which adds a W2 FDE. This looks like the W2 omission that r2 was meant to fix, left behind in §2. §1, the owner's own words, takes precedence, but the line should be corrected.

6. **"新增列会使存储落进不允许写盘的类别" (§6) also fires under the current spec.**
   - Class J is "per-window/per-action ADE scalars and per-window gains" (spec:437).
   - The forbidden list includes "per-frame errors" and "any other unlisted payload" (spec:439).
   - The store row lists only top1_ade, pw_ade, min_ade and top1_mode (spec:450).
   - Units are defined as "A gain is an ADE reduction in mm" (spec:67).
   - A per-action last-frame error is outside the allowed classes until the amendment is signed. The dispatch should say that the amendment resolves this stop condition, and that the candidate is rebuilt only after signature.

7. **"两臂所选轨迹末帧欧氏误差" (§3.2) does not say which trajectory to score.** C-eval and N6 output a corrected S0 Top-1 trajectory. S(F0) outputs a realised swap when it acts and the C-eval-corrected baseline otherwise (cl298_core.py:296-297). The dispatch should state that FDE is taken on the arm's realised (corrected) trajectory, not the raw Top-1.

8. **"任一现有 Top-1 ADE 输出在同一合成输入下与 dev34 不同" (§3.3) together with "合成输入上的核对放进 241 的演练 A" (§3) means A must also run dev34 on 241.** The A materials as described do not budget that second run.

9. **The missing-data rule for the new FDE rows is not stated** (fewer than 2 passers, `pool_ok` false, non-finite values). The ADE rule (spec:393) attaches to "state", which the FDE rows explicitly do not get.

10. **The write path does not match the addressee.** The dispatch is addressed to the review session, which "转给执行方" (line 7). WRITE allows only `s12\records`, and the review session's own folder (cl871_handoff…) is READ-only.

**Consistent (checked, no issue):**
- The per-action path calls `multimodal_metrics` with a 30-frame all-valid mask (scoring.py:21-25, 50; seed_main.py:249-250). So `fde_top1_last_valid` is frame 30 (the 3 s point), and it lines up per action with `top1_ade`.
- The writers enforce data classes by filename only, not by field (writers.py:31-32, 117-119). So adding a column needs no writer change.

**Could not check:**
- research-core §3 (the acceptance-plan format) and CL877's other bound deliveries (cl875_a_prep_r2/r3): not in the materials.
- The original addendum at cl428_…: not present. I checked the candidate copy only.
- What "翻模态分解" in §5 means. So I could not test the claim that the uncorrected version can be rebuilt from the four existing columns. The store holds no per-mode ADEs (seed_main.py:322-327).
- Anything on 241: real inputs, memory, disk.
