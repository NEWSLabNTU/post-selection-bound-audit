# MTR nuPlan 留出集准备单：构建程序现成，做法可行；缺登记签字、点名授权和几处小改

Tier 1 - 错了会让排期或授权范围写错；留出的东西一样没碰，改这一页即可恢复 [N01]。
Action: none

写于 2026-12-25 11:23。执行会话：Claude Code（118 这条线）。依据：负责人 12-25 10:53 的原话 [C01] 和统筹今天的来件 [N02]。
这一页没有打开或列出任何留出文件，也没有登录 241；凡是 241 的余量都没查 [N03]。

## 四个问题的回答

1. **第 3 条的做法对 MTR 可行。** 留出构建程序 12-12 就写好了：只认 241，没有放行件就退出 [C02][C03]，六种坏登记都拒绝 [C04]。它在开发集上演练过，2,915 窗的输入与已交付的那份逐窗摘要相同 [C05][C06]。MTR 的开发集输入也是在 241 建的 [C07]，所以并列对象的次序口径一致 [N04]。
   **有一处比不全：** 与 AutoBot 留出缓存只能比前 14 个对象的次序和对象全集 [C08]，第 15 到 31 个的次序没有对照。我建议再和 Wayformer 已建好的留出缓存比一遍 [C09][N05]。
2. **118 的盘够，但一次只放得下一本账。** 一本留出账约 88.8 GB，本机空余 185 GB [C10]。Lab Drive 空余约 15.5 TB [C11]，六本共约 533 GB [C10]。
3. **06、07 可以先于 08 做留出前向。** 每颗一份作业、一本账，互不引用，也不读标签 [N06]。读真值仍要等三颗齐。卡上 08 的开发集账优先，留出排在它的空档 [N06]。08 的第 38 轮副本今天 09:29 落盘 [C12]，第 40 轮估计今天 15:00 前后 [N07]。
4. **卡时：** 三颗正式账 12.5 到 20.4 小时，三颗证书账另加 60.6 到 135.1 小时 [C13]。少的是独占一张卡，多的是与别人同卡，按开发集实测放大 [N08]。都在 118 GPU1 上一本接一本。

## 每一步

| 步 | 主机 | 盘和时间 | 现有 | 还缺 |
|---|---|---|---|---|
| 1 登记页（7b）和点名授权 | — | — | Wayformer 第 13 项可作样子 [C14] | 两样都没有 |
| 2 建输入 | 241，只用 CPU | 9.7 到 11.4 GB，12 到 14 分钟 [C15] | 构建程序第 2 版 [C16] | 241 的一个槽位；第 2 版在开发集上重演一次 |
| 3 核对输入 | 241 | 几分钟 [N08] | 独立检查程序，自检 9/9 [C17] | 与 Wayformer 留出缓存比对的程序 |
| 4 加密送 118 | 241 → Lab Drive → 118 | 与输入同大；时间没测 | Wayformer 的加密搬运程序；118 有加密库 [C18] | 改成 241 到 118 这一段 |
| 5 同卡复核 | 118 GPU1 | 几分钟 [N08] | 开发集 32 个固定窗，重算须与原账逐位相同 | 作业文件 |
| 6 正式账 | 118 GPU1 | 每颗 88.8 GB，4.2 到 6.8 小时 [C10][C19][C40] | 程序、权重、配置都现成，不改 | 每颗一份放行件；08 还缺检查点 |
| 7 证书账（做不做待定） | 118 GPU1 | 每颗 88.8 GB，20.2 到 45.0 小时 [C10][C20][C41] | 同上 | 同上 |
| 8 读回、封存、密文存回 | 118 → Lab Drive | 同账本大小 | 读回和比较程序 | 封存脚本 |
| 9 打分包，停在读标签前 | 241 | 很小 | 只有 06 的开发集版，单元测试 13/13 [C21] | 07、08 的，和留出版 |

窗数 4,817、动作数 4,975,485 取自 Wayformer 的留出派发 [C22]，MTR 建完后由回执核 [N04]。

## 查出一处接不上，已在 PC 上改好

构建程序写出的窗口清单没有 `all_equal` 这一项 [C23]，前向程序要读它 [C24]，照旧版直接接会报错退出。第 2 版只补这一项，成员核对通过才写真 [C16]。
用 06、07 的真实前向程序测了八例，全部符合预期，其中有一窗不符就拒绝的例子 [C25]。第 2 版还没有在真实窗口上跑过 [N03]。

## 要先报你们的一处：06 的前向程序

06、07 的正式账和证书账都是在 118 GPU1 上算的 [C26][C27][C28][C29]，留出也用这张卡。
06 的程序要求整张卡空着才开 [C30]，今天这张卡上有别人约 5 GB 的作业 [C31]。07 的程序允许同卡，但写死了只认 07 [C32]。两份程序只差查卡那一段，算法一字不差 [N09]。

## 要你们定的五件

1. **登记页。** MTR 的 7b 登记页由谁写、何时签。页里要写明：构建时整个场景文件会先读进内存，里面含未来帧，随后立刻清零，只写出历史部分 [C33]。
2. **点名授权。** 请负责人点名这四处，都在 241：场景清单 `/home/thsxw/cl999_heldout_build/inputs/plan/manifest.json` [C34]；场景 `/home/thsxw/cl999_heldout_build/scenes` [C35]；AutoBot 留出缓存 `/home/thsxw/cl999_ho7b_decision/cache` [C36]；Wayformer 留出缓存 `/home/thsxw/wf_nuplan_7b_241_a01` [C09]。最后一处只为补第 1 问的缺口。
3. **证书账。** 设计页把它留到 7b 定 [C37]，Wayformer 的留出只做正式账 [C38]。我建议先做三本正式账；证书账等开发集两本账打完分再定，赶在读留出真值之前。
4. **06 的程序。** 我建议批准 06 用只改查卡那一段的版本，否则只能等整张卡空出来。
5. **本机明文账。** Lab Drive 上照先例只放密文 [C39]。一本账加密存回并核过以后，要删掉 118 本机那份，才放得下下一本。删除请负责人点头，到时我逐个报路径。

另外，来件说到“手上的打分”：我这里没有打分派发，也没有在跑的打分 [N06]。

```claims
C01 | sha | T5\cl_mainline_owner_20261225\OWNER_CONSULT_AND_MTR_NUPLAN_HELDOUT_20261225.txt | 7f21f1bcb5ad62a6395ac5b772288de0236de14e72e6d0de097df90a0419a0db
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\tools\build_inputs_split.py | 232 | contains "(EVENT[split], split, 241, 'none')"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\tools\build_inputs_split.py | 238 | contains "REFUSED: no held-out release"
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\test_refusals_01.txt | regex ^REFUSALS PASS 6/6$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\check_split_241_out.txt | regex ^PASS H1 every history\.npz has the delivered digest$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\check_split_241_out.txt | regex ^.*"seconds": 428\.3, "windows": 2915, .*$ | exactly 1
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\DELIVERY_CL1017_20_DEV_INPUT_20261212.md | 38 | contains "241 上用 6 个进程"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\tools\build_inputs_split.py | 188 | contains "ours[:14] == theirs[:14] and sorted(ours) == sorted(theirs)"
C09 | line | T5\cl1331_wf_nuplan_142\DISPATCH_WF_NUPLAN_142_20261222.md | 18 | contains "/home/thsxw/wf_nuplan_7b_241_a01"
C10 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt | regex ^one ledger 88\.8 GB, three 266 GB, six 533 GB; .*118 local free 185 GB; left with one ledger 96 GB, with two 7 GB$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\heldout_disk_01.txt | regex ^/home/thsxw/labdrive_home +\d+ +\d+ +15458942406656$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\heldout_s08_02.txt | regex ^2026-12-25 09:29:40 783998365 epoch=038-\w+\.ckpt\.replica$ | exactly 1
C13 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt | regex ^three formal 12\.5 to 20\.4 h; three certificate 60\.6 to 135\.1 h; all six 73\.2 to 155\.5 h$ | exactly 1
C14 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C15 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt | regex ^inputs dev 5\.9 GB -> held-out 9\.7 to 11\.4 GB; build dev 428 s -> 12 to 14 min$ | exactly 1
C16 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\builder_r2\build_inputs_split_r2.py | 219 | contains "members_equal_reference=same, all_equal=same,"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\records\check_split_241_out.txt | regex ^SELFTEST 9/9$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\heldout_tools_01.txt | regex ^/usr/bin/python3 nacl 1\.5\.0$ | exactly 1
C19 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt | regex ^formal_s06 dev 2\.2 h -> held-out 4\.2 h, dev 45\.7 GB -> held-out 88\.8 GB$ | exactly 1
C20 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt | regex ^certificate_s06 dev 10\.4 h -> held-out 20\.2 h, dev 45\.8 GB -> held-out 88\.8 GB$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\records\test_units_s06_r2.txt | regex ^UNITS PASS 13/13$ | exactly 1
C22 | line | T5\cl1331_wf_nuplan_142\DISPATCH_WF_NUPLAN_142_20261222.md | 18 | contains "4,817 窗、4,975,485 个动作"
C23 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\builder_r2\TEST_CONTRACT_02.txt | regex ^PASS s0[67] old split builder fails: KEYERROR 'all_equal'$ | exactly 2
C24 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\ledger_4090_r2.py | 82 | contains "not all(r['all_equal'] for r in rows)"
C25 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\builder_r2\TEST_CONTRACT_02.txt | regex ^CONTRACT PASS 8/8$ | exactly 1
C26 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\prod_s06_gpu1\prod_formal_s06.json | 10 | contains "GPU-911e7491-9515-5b40-860a-2a3e24c60be8"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\jobs\prod_s06_gpu1\prod_certificate_s06.json | 10 | contains "GPU-911e7491-9515-5b40-860a-2a3e24c60be8"
C28 | line | T5\cl1332_mtr_nuplan_118\jobs_w2\prod_formal_s07.json | 10 | contains "GPU-911e7491-9515-5b40-860a-2a3e24c60be8"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\unreleased\prod_s07_gpu1\prod_certificate_s07.json | 10 | contains "GPU-911e7491-9515-5b40-860a-2a3e24c60be8"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\ledger_4090_r2.py | 302 | contains "not apps.stdout.strip() and int(mem.stdout) <= 64"
C31 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\heldout_disk_01.txt | regex ^GPU-911e7491-9515-5b40-860a-2a3e24c60be8, \d+, 5094 MiB$ | exactly 1
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 301 | contains "job['seed'] != 20261007"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\tools\build_inputs_split.py | 99 | contains "hist = N.history_only(full, PAST)"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\pkg\FACTS_heldout.json | 94 | contains "/home/thsxw/cl999_heldout_build/inputs/plan/manifest.json"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\pkg\FACTS_heldout.json | 96 | contains "/home/thsxw/cl999_heldout_build/scenes"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_heldout_prep_20261212\pkg\FACTS_heldout.json | 92 | contains "/home/thsxw/cl999_ho7b_decision/cache"
C37 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 302 | contains "Any MTR held-out certificate ledger is decided at MTR's 7b step"
C38 | line | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | 19 | contains "仅建三颗正式账，不建单行证书账"
C39 | line | T5\cl1331_wf_nuplan_142\DISPATCH_WF_NUPLAN_142_20261222.md | 69 | contains "除了密文，什么都不要落上去"
C40 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt | regex ^formal_s07 dev 3\.5 h -> held-out 6\.8 h, dev 45\.7 GB -> held-out 88\.8 GB$ | exactly 1
C41 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt | regex ^certificate_s07 dev 23\.2 h -> held-out 45\.0 h, dev 45\.8 GB -> held-out 88\.8 GB$ | exactly 1
N01 | nocode | 分级说明；本页只用已有记录和 118 的四次只读读数
N02 | nocode | 来件是今天经负责人转来的统筹短信，没有单独的文件
N03 | nocode | 执行说明：没有登录 241，没有碰留出路径；路径名取自 12-12 的事实文件和 Wayformer 的派发；第 2 版只做了接口测试
N04 | nocode | 推断：开发集 2,915 窗的成员与 Wayformer 窗口缓存逐窗相同，动作数由成员算出，留出应当同样；并列次序的口径见 12-19 的裁定件
N05 | nocode | 我的建议；那份缓存的格式我没有看过，比对程序还没写
N06 | nocode | 由作业文件和本会话收到的派发得出；优先次序取自统筹 12-24 的批复
N07 | nocode | 估计：最近两轮间隔都约 2 小时 45 分，从 09:29 往后推两轮
N08 | nocode | 06 的两本开发集账是独占一张卡跑的，07 的两本是同卡跑的；几分钟是按窗数的粗估
N09 | nocode | 两份程序逐行比过，差四处：用法说明一行、查卡函数、它的调用、一个新参数
```
