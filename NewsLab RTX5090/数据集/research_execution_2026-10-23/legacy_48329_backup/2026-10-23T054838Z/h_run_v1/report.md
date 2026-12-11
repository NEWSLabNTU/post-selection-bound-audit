# H：小扰动输入敏感性对照与删除对照（SF/WF）执行报告

SF/WF 的正式运行、注册分析与收尾最终完成。正式运行阶段于 UTC 2026-10-14T04:37:08Z 结束，正式前向没有异常；曾因名次描述表缺相对值而按提示词停止并报告。其后获准在副本中修复，全部人工测试与新旧输出严格比对通过。完整结果仅列于第 12 节。
报告生成时间：UTC 2026-10-14T06:00:59Z。所有实验起止时间以下均用 UTC。

本轮只执行 SF/WF，没有执行 AutoBot；未重做核验或正式运行，前向代码与抽样表不变。旧冻结代码和旧分析输出原样保留，修复仅在 analysis_code_r2/，SF/WF 各用新冻结代码重跑分析一次。

**需要人工知悉或处理的事项**（承接交接记录；完成实验不消除这些披露）：



1. C7 的结束后 GPU 记录：用的是你指定的本机文件 `outputs/autobot_train_v1/completed_BC/evidence/logs/gpu_after_C4_noagent_lr3e-4_40300.json`（SHA256 b05d4db9…d94b；1 MiB，无进程）。文件名写的是 C4_noagent_lr3e-4_40300，我没有读 autobot_train_v1 的其他文件去核对它与 C7 的对应关系。
2. 前四项旧记录的完整输出：已在服务器上核实四个目录都在，本轮用到的文件都列入了 `inputs_manifest.json`。本机那 11 份报告与脚本的 SHA256 与服务器原件逐一相同。
3. 标签生成的运行记录没有写环境路径。路径 `/root/autodl-tmp/envs/confirmation`（指向 `envs/skillformer`）取自 h_precount_v1 报告；torch 版本、GPU 名与 cpython-39 字节码标签三项与运行记录一致。
4. A 部分的 top-m 动作清单没有现成文件。我按 `swap_gap_diagnostic_v1/run.py` 第 47–48 行的规则，从存盘的重建分数（30 个文件）导出，m 与 Top-1 逐个窗口–seed 与 `window_seed_rows.csv` 相同。该输入只存行号、没有身份记录，交叉核对记为不适用。
5. 注册没有写死、已随分析代码冻结的实现口径：
   - 名次描述表在格内把全部事件等权合并。
   - 相对值按“同一组窗口上该量之和 ÷ J_1(S0) 之和”计算，自助样本里分子分母一起重算。
   - 核验 d 项的逐模态轨迹差记了两种对齐方式。
   - WF 的“模态概率”取 decoder 的 16 个模态分数（logit），核验时用只读 hook 读取，正式运行不挂。
6. `adapters.py` 只存了一份逐字节相同的副本，运行时导入的是原文件（它依赖包内相对导入），并断言两者 SHA256 相同。`h_forward.py` 沿用 `swap_repro.py` 的运行框架，不是在其副本上逐行改出来的。

本次仅复核指定的 C7 GPU 证据文件，其完整 SHA256 为 `b05d4db9feb29f26fb4a92c6b6a281fc059f7020827a572b39593e9e9b34d94b`，返回码 0、1 MiB、无计算进程；副本见 [source/C7_GPU_AS_RECEIVED.json](source/C7_GPU_AS_RECEIVED.json)。未读取该实验其他文件以认证文件名与 C7 的对应关系。

本机完整副本位于 `C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/h_run_v1/`；服务器目录为 `/root/autodl-tmp/h_run_v1/`。旧本机交接目录保留。

## 1. 前置检查

前置检查沿用已完成的第 0 步。交接记录记载最初检查 UTC 02:50:39Z、GPU 1 MiB、无计算进程，数据盘可用 4.5 GB（高于 2 GB 门槛）；本目录保存的第二次 GPU 捕获为 UTC 02:52:35Z。C7 指定证据与本次记录一并归档引用，见上面的人工知悉事项。
运行后的 GPU 记录见 [logs/nvidia_smi_after.txt](logs/nvidia_smi_after.txt)（UTC 04:46:45Z 前后采集），1 MiB、无计算进程；阶段驱动在每个模型退出后也即时保存了各自的 GPU 记录。总收尾捕获晚于正式阶段结束，实际时点以该日志为准。

环境检查通过：Python 3.9.25 (main, Nov  3 2025, 22:33:05) ；环境入口 `/root/autodl-tmp/envs/confirmation/bin/python`，实际入口 `/root/autodl-tmp/envs/skillformer/bin/python3.9`；torch 2.7.1+cu118、CUDA runtime 11.8、NVIDIA GeForce RTX 4090。与标签生成记录中的 torch、GPU、TF32 与 CUDA 可用性逐项一致。
确定性设置：`torch.use_deterministic_algorithms(True)`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、matmul/cudnn TF32=False、cudnn.benchmark=False；源码出处 `data.py:3,37`。FP32、eval、批大小 1，线程数 2；SF/WF 分进程串行运行。`sys.dont_write_bytecode=True`，检查命令输出 True。
环境路径的证据范围及先前一次 `python -B` 的偏离见人工知悉事项和第 10 节。没有安装、升级或卸载包，没有改变驱动或 CUDA。

|存档|SHA256|
|---|---|
|[env/env_check.json](env/env_check.json)|`4b72e0bf3ff0a048872dbea4fc0222f60ec7ac5d1d0414f1edf4e02363663413`|
|[env/pip_freeze.txt](env/pip_freeze.txt)|`6c58fb7c95b1a319f0239532094048e466445a73ab94a4c1e5a146fda5d87b2d`|
|[env/conda_list.txt](env/conda_list.txt)|`1df10ddccdef62a907b862a3db5cab43d1e082bfc10bf6b9fa2a7f68a422a888`|
|[logs/step0_dont_write_bytecode.txt](logs/step0_dont_write_bytecode.txt)|`a9ac0c3ac83c40e1b4c3416066d63d324ee9f8c144641dfeed72d140b6557245`|
|[logs/nvidia_smi_before.txt](logs/nvidia_smi_before.txt)|`5ffb799d4f67ddbb1caa8d79d6171d19a4d267703bcefe69feee9e4b11ae305d`|
|[logs/nvidia_smi_after.txt](logs/nvidia_smi_after.txt)|`0e8af1e8fc6438de6336f8af2de1a57b21c5e9b862fab973161c65194abc6195`|

## 2. 输入清单、存盘基线与 A 部分输入

冻结注册原件 SHA256：`4e38ef3d05ae20ca880a94d25d4fb5145938b3966dc6ec0cbb20334a786d115b`；执行提示词原件 SHA256：`7af745aa9da297236172fe70bfc4f17b97b2a61770e2a4b6220bb9f301a784e0`。适用冻结注册第十二、十三节补充；核验次数使用第十三节更正后的值。
完整输入清单 [inputs_manifest.json](inputs_manifest.json)（6781 个文件，SHA256 `83d375fc61bd384ca2f6376f74b9d9fcd30878cbfd83bcb6b72f3aa1088a1089`）逐项给出绝对路径、文件大小、SHA256 与用途。[step1_summary.json](step1_summary.json) 为定位和核对汇总；逐个 gain 矩阵的哈希见清单，不用聚合哈希代替逐文件证据。
开发组 80 个；封存组 ID 20 个只用于排除。前向与分析 Reader 同时采用 allow-list、deny-list 并断言；没有访问封存组窗口、质量集或原始 DB。

|输入用途|文件数|
|---|---:|
|model SF source|15|
|model SF vae_weights|1|
|model SF z_stats|1|
|sealed-group ID list (used only to exclude)|1|
|label-generation code repairs|1|
|label-generation registration|1|
|label-generation code/record|7|
|reused script (original)|3|
|window complete.json (tokens, J0, baseline_metrics)|933|
|window features (columns 0,1 only)|933|
|window gain matrix|933|
|window native input arrays|933|
|SF pool metadata (agent_tokens)|474|
|SF pool arrays (dist2)|474|
|feature_index (N, K, actions)|1988|
|plan|1|
|h_inventory_v1 record|3|
|h_precount_v1 record|5|
|h_precount_v2 record|8|
|Part A: lc_supplement_v1 output|8|
|model SF checkpoint|1|
|adapter package source|16|
|model WF source|6|
|model WF checkpoint|1|
|Part A: replay gate (score file hashes)|1|
|Part A: top-m rule (components)|1|
|Part A: reconstructed scores (64 groups)|30|
|registration / prompt as received|2|

|模型|checkpoint 路径|SHA256|gain 矩阵聚合 SHA256|
|---|---|---|---|
|SF|`/root/autodl-tmp/new_log_seed_workspace_v1/received/checkpoints/skillformer_seed_20261003.ckpt`|`a5948d2b1c11780526e58a3696975779016c2ca33b4ed93bedf50b71f14ff4c9`|`bffcb07d40e27f057602108a163e36a9b94699bace09cbe15ee1dc6e70e78f67`|
|WF|`/root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/output/wayformer.1/version_0/checkpoints/last.ckpt`|`8b3cabd563d821c6b4b32e20c3c74b6c3415e4ec2ac71e1cd02ffeb0b02a01b0`|`4ff572216d27a03abd94fcd360d3744e8ac9ec6b879fb9c2da1d6b43a11a4085`|

SF 使用 skillformer_seed_20261003 的第 70 轮，WF 使用标签生成时的 last.ckpt。两个 checkpoint 的哈希均与 teacher_manifest 和既有计数记录相符。聚合定义：窗口标识升序的 `scene_id:sha256(gains.npz)` 以换行连接后做 SHA256。
存盘 S0 基线：`data/{SF,WF}/{scene_id}/complete.json:J0` 为 Top-1 ADE；WF minADE@6 为同文件 `baseline_metrics.minADE`。基线由单元素批前向产生。swap 后值为 `gains.npz:J1`（WF 另为 `minADE`），连续动作下标每 8 个一批、末批可短，二者字段不混用。
来源：SF `data_size_learning_curve_v1/source_history/data.py:94,96,100–104,114,133`，WF 当前 `data.py:94,96,100–104,117,137`。基线取自 `gains_J`，WF minADE 来自同一次前向的 `metrics(y0[0],labels)`；复用函数在两个源码版本一致。

A 部分主要单元为 64 组、p=5%。top-m 规则沿用 `swap_gap_diagnostic_v1/run.py:47–48`，从已存的重建分数导出，没有身份记录；相关交叉核对记为不适用并说明。

|模型|单元总窗口–seed 行|有 swap 窗口–seed|有 swap 窗口|m=1 窗口|m≥2 窗口|分数文件|
|---|---:|---:|---:|---:|---:|---:|
|SF|2982|1422|474|15|459|15|
|WF|2982|1377|459|20|439|15|

每个模型 3 个 seed；m 与 Top-1 逐个窗口–seed 同 `lc_supplement_v1/window_seed_rows.csv` 相同，计数与补充报告一致。导出的 top-m 文件与哈希如下：

|文件|SHA256|
|---|---|
|[a_part/topm_64_p5_SF.npz](a_part/topm_64_p5_SF.npz)|`34b3aed011c3382b373aa8e12594d370dda9b7dfba7f8bbaadc65d4521c30c36`|
|[a_part/topm_64_p5_WF.npz](a_part/topm_64_p5_WF.npz)|`da84a2974983ae993de12bc8b4dee90764567bf929cbcceb7392ddf21cd3b46b`|

A 部分原始输入的路径与 SHA256（其余全部输入见完整输入清单）：

|用途|绝对路径|SHA256|
|---|---|---|
|Part A: lc_supplement_v1 output|`/root/autodl-tmp/lc_supplement_v1/STATUS.json`|`a6441fa968ab6e9573676e67492ca500414bd1d0672260576242bea720a31e28`|
|Part A: lc_supplement_v1 output|`/root/autodl-tmp/lc_supplement_v1/input_files_sha256.csv`|`c5c91281c98b79de1737e2bb8668e61dda5a319964df29d41d86361a0778df79`|
|Part A: lc_supplement_v1 output|`/root/autodl-tmp/lc_supplement_v1/m1_fraction.csv`|`a19b3da7af581d8a8a5491e58bd6c682361a270c5799d72bf71eca254d8bafdf`|
|Part A: lc_supplement_v1 output|`/root/autodl-tmp/lc_supplement_v1/precheck.md`|`60998b9244b5e8f7529ac7333a9542ad8efb35987baa5b61729ebe076a300440`|
|Part A: lc_supplement_v1 output|`/root/autodl-tmp/lc_supplement_v1/report.md`|`f79afd53556d7f71b0b301ce2eed8a1b038ce9de18798a0b406daa8ed57fc086`|
|Part A: lc_supplement_v1 output|`/root/autodl-tmp/lc_supplement_v1/summary.csv`|`020a1c95828ac8acf0729c72989d4ff2319d0a2996f09fe140dd14ee7faf3958`|
|Part A: lc_supplement_v1 output|`/root/autodl-tmp/lc_supplement_v1/supplement.py`|`8c90deb4ae01085703590749dc58c01d91d867dd8071fc6907051c82cd6fc95f`|
|Part A: lc_supplement_v1 output|`/root/autodl-tmp/lc_supplement_v1/window_seed_rows.csv`|`c3518c18fa446c0d71f260e3aa8828befbe09756f256b5902a161186ad42cfc0`|
|Part A: replay gate (score file hashes)|`/root/autodl-tmp/swap_gap_diagnostic_v1/REPLAY_GATE.json`|`861ac3348708b8b34b600df1308a939cf5be625e709d69f10beeecde4ab956f6`|
|Part A: top-m rule (components)|`/root/autodl-tmp/swap_gap_diagnostic_v1/run.py`|`e42201c94cf6500d546689efbfcc36b735cb14d00d2cceb0122a605298dcff18`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/0/64/20261006.npz`|`76717abc6adb1e195cc439ff94266ade00e9f23817d92854c72eed60433e95f3`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/0/64/20261007.npz`|`334782287a0afb8e4f6bd01d3efa914ce72533404290c5075a46a93b88f05f22`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/0/64/20261008.npz`|`1ba6841e2d8ff49a4b485f5f6a7da52a8e651dc9bda85dacc88522de4a1498c5`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/1/64/20261006.npz`|`7d3f9b51df28f464702973a0ca7a975a37adca18db43c5e47dd38d71c6c957ec`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/1/64/20261007.npz`|`eeb9cecb55de1d613fc18f76b279d00de4b4d7bb3d4e142efc349ffcd0281373`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/1/64/20261008.npz`|`7e78cf449e90173318d4366a9ccf7d4e7171c942b33dd4a7429817153325ef51`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/2/64/20261006.npz`|`81b7b419604310eba6612b1135348124d9df446875d8af58610bb3a5d92682dc`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/2/64/20261007.npz`|`b5c71ff5822b44eaf33ab38729d9ddecbdc7152f3dad9b1a2abae4d1326405b9`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/2/64/20261008.npz`|`476abb6bb3c4d93b4dd49d3b887dc868893486199d777d78220cd3ce94821e20`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/3/64/20261006.npz`|`e899a7de4bddb50dbcdfe6eb589d499874db62737b99918df16f5864917a5800`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/3/64/20261007.npz`|`c39ef8e31672c814cdb030a69b207c63bb1fd67f567e82a080510fa9f896eae3`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/3/64/20261008.npz`|`924afb0f5de23ea4428958af19584a62a6f76770d033a608d34bc00ac144b27c`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/4/64/20261006.npz`|`8c98210edc442730f03d6cc0c31b1f620a3b50205f83850850af839baef340f5`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/4/64/20261007.npz`|`fe68d6d83d96c5f35c6877f177a2491d34294bcbb80a913e7d0c2046283a510e`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/SF/4/64/20261008.npz`|`61609fae18b37ec8ba6c95b7013fde20dd2d7a3bb061e733196d52b2c62d29fc`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/0/64/20261006.npz`|`39b1e035f43d25bf36d7cca8723ea89bd71bd8bff71e0bd11528d99111f3c647`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/0/64/20261007.npz`|`e7472e553782258fc4dc96ccedfff1292cccfe43bef574d22c3e1668fc8bb6e7`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/0/64/20261008.npz`|`702f98be04f063a23df17510742f0d48996b0f85087fc647f6c486fc0b8ed4fe`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/1/64/20261006.npz`|`8f41d5ef834b9964b576fd51723b10d5200cf199f982cb8f3a005e19ac4463b9`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/1/64/20261007.npz`|`21e42b449a397e2de62f699dbd086b71526dbc785a4e9b9c1b2e48b3ba6f9d57`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/1/64/20261008.npz`|`990fb1d2b913d33696cffb57ea794d184707251f1fe33c88f621198e34bfa56c`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/2/64/20261006.npz`|`ca76e3f95311f7847ab7ff16d87ad13883d3084eb5bc7cf4021dcaf4f779658b`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/2/64/20261007.npz`|`a66c01b04b424dcc10b5e5337f1c6320c9f91befe252150e0f1db5ac906d9f3a`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/2/64/20261008.npz`|`f5f8981860f879f847fa513ef663e490121f2d44a9e2c03d3da7efdd87c4da75`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/3/64/20261006.npz`|`b37c64774afaf9b0ef8debff7ae898eb7cd256c44f5ebfac906c97883b63d549`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/3/64/20261007.npz`|`02dfe9fef973de3e02b1cae40e6b642532a065b35bf450fae2fa857bc29b83ed`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/3/64/20261008.npz`|`dc44ee8511d88ded506ff9b5562c93acdb87b089a33921c58fef3a0f38f3ee25`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/4/64/20261006.npz`|`0f7a993d60057b8ea9538aca3ba02f90148ad63cc7a63da06ad789f37bb69d23`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/4/64/20261007.npz`|`885d3ced4de921771bff4a635584ec51261eae7d7adc886d35ed22b54e3d43d5`|
|Part A: reconstructed scores (64 groups)|`/root/autodl-tmp/swap_gap_diagnostic_v1/scores/WF/4/64/20261008.npz`|`8e6b0b19730e60a2763c2aef282292d52a51030f2936f1b3922368be0193699a`|

## 3. 结构与 20 帧有效性

|模型|窗口|recordings|K=k_w|合法 swap 总数|ΣM_w|n_w 最小/最大|完整配对|无效 S0 窗口/agent|
|---|---:|---:|---:|---:|---:|---|---|---|
|SF|474|59|18|171288|28916|18 / 1404|全部|0 / 0|
|WF|459|58|19|171475|27936|19 / 1463|全部|0 / 0|

全部窗口满足 n_w≥k_w、k_w=K、n_w=K·c_w，重复动作 0；与第二次计数一致。M_w=min(64,n_w)。逐窗口证据见 [structure/structure_SF.json](structure/structure_SF.json)、[structure/structure_WF.json](structure/structure_WF.json)。S0 全部非 ego agent 的 20 帧有效，平移仍按有效帧规则执行。
缺失帧用全 1 的 9 列行初始化；有效性判定依据 `cross_backbone/legacy_core.py:68–70`：第 5:8 列为合法 one-hot 且和为 1，全 1 行的和为 3，判为无效。另核对第 8 列时间戳在 20 帧中严格递增。

**SF 缺失表示出处**：
- `confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:261 output_agents = torch.ones((num_agents, T, 9))`
- `confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:272-279 same first/last timestamp filter`

**WF 缺失表示出处**：
- `selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:247 output_agents = torch.ones((num_agents,T,9)) (a frame without the track stays an all-ones row)`
- `selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:259-265 keep tracks with last timestamp >= 1.8 and first timestamp < 0.5`
- `selector_selection_conditioned_v1/dev_vendor/cross_backbone/extract_wayformer.py:29,38 (token-aware mirror, asserted equal)`

## 4. 动作映射与交叉核对

从写出 gains.npz 的枚举循环恢复：动作行 r → `(o,i)=divmod(r,N−K)`；换出者为原生名次 o，换入者为原生名次 K+i（均从 0 起）。按名次排序的组装公式仅构造输入，不充当映射来源。gains.npz 不存 agent ID；feature_index 只有 N、K、动作计数，未把它当作随标签动作身份索引。

### SF

来源行号：```json
{
  "data_size_learning_curve_v1/source_history/data.py": {
    "swap_batches": 100,
    "swap_index_loop": 102,
    "swap_divmod": 103,
    "swap_store_J1": 104,
    "gains_saved": 114,
    "tokens_stored": 133
  }
}
```

身份字段：`complete.json: tokens (length N, native rank order; row j of native.npz pool); SF also pools/<scene>.json: agent_tokens (equal in all windows)`。
原生名次来源：
- `confirmation_assets_v1/projects/skillformer/diagnostics/extract.py:47-54 (min over the 20 history frames of x^2+y^2, torch argsort; pool, dist2 and pool_tokens share one order)`
- `confirmation_assets_v1/projects/skillformer/Wayformer/wf_dataset.py:217-227 (native sort, same key)`
- `data_size_learning_curve_v1/source_history/data.py:86-88 pools/<scene>.npz + meta[agent_tokens]`

逐窗口检查全部通过：动作数等于 gain 行数、(o,i) 唯一、换出在 Top-K、换入在截断外、token 唯一且次序一致、原生 Top-K 等于 pool 前缀、候选序号遵循名次顺序。
交叉核对：features0 第 0、1 列最大绝对差分别为 2.6490953208835322e-08、2.948861377305434e-08（判据 1e-6）；覆盖 474 个窗口。`vendor_copies/swap_repro.py:37` 的 divmod 映射相同；原批重放 25 行逐位相同只是旁证。A 输入无身份记录，身份交叉核对不适用。
映射文件 [structure/action_map_SF.npz](structure/action_map_SF.npz)，SHA256 `f5ead9381d481c5f46ecaacf5fd0b35304bff4bb31daaf82f09ccbae72fdbf0a`。之后各步使用该份映射。

### WF

来源行号：```json
{
  "data_size_learning_curve_v1/data.py": {
    "swap_batches": 100,
    "swap_index_loop": 102,
    "swap_divmod": 103,
    "swap_store_J1": 104,
    "gains_saved": 117,
    "tokens_stored": 137
  }
}
```

身份字段：`complete.json: tokens (length N, native rank order; row j of native.npz pool)`。
原生名次来源：
- `selector_selection_conditioned_v1/direct_wayformer/Wayformer/wf_dataset.py:81-91 sort_agents_hist_by_distance (min over the 20 history frames of x^2+y^2, argsort ascending)`
- `selector_selection_conditioned_v1/dev_vendor/cross_backbone/extract_wayformer.py:44-51 collect_with_tokens (same key; sorted_pool/sorted_tokens share one order; asserted equal to the native sort)`
- `data_size_learning_curve_v1/data.py:90 pool,tokens=collect_with_tokens(...); assert concat(baseline[0], pool[:k]) == baseline`

逐窗口检查全部通过：动作数等于 gain 行数、(o,i) 唯一、换出在 Top-K、换入在截断外、token 唯一且次序一致、原生 Top-K 等于 pool 前缀、候选序号遵循名次顺序。
交叉核对：features0 第 0、1 列最大绝对差分别为 2.8233779092445843e-08、2.948861377305434e-08（判据 1e-6）；覆盖 459 个窗口。`vendor_copies/swap_repro.py:37` 的 divmod 映射相同；原批重放 25 行逐位相同只是旁证。A 输入无身份记录，身份交叉核对不适用。
映射文件 [structure/action_map_WF.npz](structure/action_map_WF.npz)，SHA256 `970a83daecd5ed2464cd2219cc1993781b94e6e66cbc888c7e113339983566c5`。之后各步使用该份映射。

## 5. 抽样表

生成时间 UTC 2026-10-14T03:11:44Z。每个模型各自从 `numpy.random.SeedSequence(20261013).spawn(3)` 开始，Generator(PCG64)；窗口标识为 `data/{SF,WF}/` 下目录名（scene_id），按字符串升序。第 1 个流逐窗口先 integers(0,k_w,size=M_w)，再 uniform(0,2π,size=M_w)；5 个 δ 共用对象和角度。第 2 个流逐窗口 permutation(K)。两张表在核验前冻结，核验和正式运行只读，没有重新生成。

|文件|SHA256|
|---|---|
|[tables/shift_table_SF.npz](tables/shift_table_SF.npz)|`1a69a225525161f892a780ad8f1ba53c7d93020da6d259153c8d8e727d9610e4`|
|[tables/shuffle_table_SF.npz](tables/shuffle_table_SF.npz)|`ceb25cd0927767547a0c79ccc225ee7d5d960d358da00fde8d53e302f17419d2`|
|[tables/shift_table_WF.npz](tables/shift_table_WF.npz)|`4e1171507c51ed8cc32de11cd6330115c9dcc90476420b35242f2f6d6c34c5b7`|
|[tables/shuffle_table_WF.npz](tables/shuffle_table_WF.npz)|`70c9c845f9b0547642b3a1d8603ee2d7930c711769dcd0a93334849563297d81`|

第 3 个流在分析开始时生成 B=10,000 的 recording 自助抽样表，每次有放回抽样；同一个模型的全部格子及 WF 两个指标共用同一表。重复 recording 保留重复次数。

|模型|B × recordings|SHA256|
|---|---|---|
|SF|10000 × 59|`5bc68052d8eb5cb1a0f28a83c744f86e7f2f9655d22776e15a4e57a723e31475`|
|WF|10000 × 58|`0d4549ee68345ff52d9c0cb5f59942c7d21153ebce40cae31848eee806fbdc5d`|

## 6. 分析代码冻结、人工数据测试与区间

原冻结时间 UTC 2026-10-14T03:24:49Z；之前 H 前向数 0。原版本 SF/WF 各分析一次，分析前五项哈希全部通过。原文件和旧输出保留不动。修复副本于 UTC 2026-10-14T05:52:18Z 重新冻结，六项文件哈希在重跑前全部通过；新版本两模型各分析一次，没有模型前向。
百分位取法：`numpy.quantile(replicates,[0.025,0.975],method="linear")`；B=10,000、recording 整群配对自助法，点估计按窗口等权；出现空自助格或零分母就记次数，该格不给区间，不删除任何样本。

|冻结文件|SHA256|
|---|---|
|[analysis_code/hstats.py](analysis_code/hstats.py)|`19a4bf11b6cdb6505fdb8be836680b75d8bbed878009a21edf26f315f433d0a9`|
|[analysis_code/hrecords.py](analysis_code/hrecords.py)|`ad9fc91f4dc74d15d5aeb15f5bcd803fd01e63e504acad387f20036dff830614`|
|[analysis_code/analyze.py](analysis_code/analyze.py)|`5867c67ed2eb7b7d3f8ae4a861bf8e34ff720de232bef62a66587a40ad51d632`|
|[analysis_code/test_hstats.py](analysis_code/test_hstats.py)|`ede6ac8e94c4dfe9adfe26f905918e77989ef7996a805ae12a861609bfb5f67f`|
|[analysis_code/test_output.txt](analysis_code/test_output.txt)|`2e9647bc9ca1498961d609bcf45105382652b06fe39cda66afa0d144b7e6295b`|

获准修复版冻结文件：

|冻结文件|SHA256|
|---|---|
|[analysis_code_r2/hstats.py](analysis_code_r2/hstats.py)|`19a4bf11b6cdb6505fdb8be836680b75d8bbed878009a21edf26f315f433d0a9`|
|[analysis_code_r2/hrecords.py](analysis_code_r2/hrecords.py)|`ad9fc91f4dc74d15d5aeb15f5bcd803fd01e63e504acad387f20036dff830614`|
|[analysis_code_r2/analyze.py](analysis_code_r2/analyze.py)|`95b27a486618d04199c4e3cfc8877ccfd852e02da7cc047f5ae11b18e14bd724`|
|[analysis_code_r2/test_hstats.py](analysis_code_r2/test_hstats.py)|`ede6ac8e94c4dfe9adfe26f905918e77989ef7996a805ae12a861609bfb5f67f`|
|[analysis_code_r2/test_rank_units.py](analysis_code_r2/test_rank_units.py)|`a69edd3385ec3d7feb66e2c3e0ac8f484a7179883370089f2edce3c44285298f`|
|[analysis_code_r2/test_output.txt](analysis_code_r2/test_output.txt)|`ab11fd532e32c5862cf513b71db5fab9cb47eee1867efd3cb2f5ccda2030fbec`|

原人工测试 10 项与新增 4 项全部通过。新增测试覆盖格内事件权重不变而分母窗口等权、WF 两指标使用独立基线、同一名次各 δ 配对、mm/相对值/分母/窗口数字段和渲染，以及空格、零分母、零分子规则。原人工测试结果见 [analysis_code/test_output.txt](analysis_code/test_output.txt)；修复版合并输出如下：

```text
PASS (a) E_M equals the exhaustive M-subset average (N=1, M=1, M=N, ties, all negative, zeros)  | 74 cases, max abs diff 2.22e-16
PASS (b) E_M at the largest n_w with M = 64 equals exact integer/fraction arithmetic (relative diff <= 1e-12)  | N in [1404, 1463], max relative diff 2.16e-16
PASS (c) top-m diversity expectation equals the exhaustive m-subset average (out and in sides)  | max abs diff 4.44e-16
PASS (d) ratio of sums (not mean of ratios); empty cell -> counts only; zero denominator -> undefined; flagged replicates counted, no interval, none dropped
PASS (e) bootstrap keeps multiplicity: a recording drawn twice counts all its windows twice in numerator and denominator; third stream reproducible
PASS (f) percentile rule: numpy.quantile(reps, [0.025, 0.975], method='linear'), B = 10000
PASS end-to-end SF: synthetic files in the real formats; 88 cells recomputed independently (exact E_M, explicit replication); rank tables; diversity; rendering rules  | max abs diff of points 5.55e-17; undefined cells 5, cells without interval 97, cells total 217
PASS end-to-end SF: a record that disagrees with the frozen table, or a missing record, stops the analysis
PASS end-to-end WF: synthetic files in the real formats; 176 cells recomputed independently (exact E_M, explicit replication); rank tables; diversity; rendering rules  | max abs diff of points 2.22e-16; undefined cells 10, cells without interval 160, cells total 428
PASS end-to-end WF: a record that disagrees with the frozen table, or a missing record, stops the analysis
TESTS 10  PASSED 10  FAILED 0
PASS rank units top1: exact equal-window denominators, mm/relative, empty/zero cells, preserved old fields, delta pairing, headers/rendering
PASS rank units minADE6: exact equal-window denominators, mm/relative, empty/zero cells, preserved old fields, delta pairing, headers/rendering
PASS WF metric-specific denominators: distinct Top-1 and minADE@6 baselines
PASS zero numerator with positive baseline remains a defined zero
NEW TESTS 4  PASSED 4  FAILED 0
ALL TESTS 14  PASSED 14  FAILED 0
```

## 7. 核验阶段（a–h）

本节在正式运行开始之前写成（UTC 2026-10-14T03:2x），数值取自 `verify/verify_{SF,WF}.json`。核验只做逐项比较，没有计算或查看任何 D 或汇总量。两个模型都是第一次尝试即全部通过，核验阶段没有做任何工程修复，代码版本只有一个：`c2a0b7b72e6429b029a1175c1142e093693bb47af5f028929373d68d441cdffb`（`code/h_forward.py`、`code/h_data.py`、`code/hcommon.py`、`analysis_code/hrecords.py` 四个文件 SHA256 的合并哈希，各文件哈希见 `VERIFY_SUMMARY.json`）。

|项|判据|SF|WF|结果|
|---|---|---|---|---|
|a 基线复现（全部窗口，批大小 1）|J_1(S0) 与存盘基线之差 ≤ 2e-5 m|474 个窗口；Top-1 ADE 最大差 0（474 个窗口逐位相等）|459 个窗口；Top-1 ADE 最大差 0，minADE@6 最大差 0|通过|
|b 重复前向（前 10 个窗口 × 前 5 组，δ = 20 cm，各两次）|J 之差 ≤ 1e-5 m|50 组、100 次前向；J 最大差 0；轨迹最大差 0|50 组、100 次前向；Top-1 ADE 与 minADE@6 最大差均为 0；轨迹最大差 0|通过|
|c 空扰动（同样 50 组，δ = 0）|输出与基线逐位相同|50 / 50 逐位相同|50 / 50 逐位相同（decoder 的全部模态输出与模态分数也逐位相同）|通过|
|d 槽位打乱（每窗口 1 次，冻结的打乱表）|SF：J 之差 ≤ 2e-5 m；WF：minADE@6 之差 ≤ 2e-5 m|474 个窗口；J 最大差 5.126e-6 m；超出判据 0 个|459 个窗口；minADE@6 最大差 1.288e-6 m；超出判据 0 个|通过|
|e 输入完整性（CPU，不前向）|见下|平移张量 144,580 个、删除张量 8,532 个、重建 S_{o→i} 5,058 个，全部成立|平移张量 139,680 个、删除张量 8,721 个、重建 S_{o→i} 5,092 个，全部成立|通过|
|f 结构核对|第 2 步结果（含动作映射）|474 个窗口、59 个 recordings，全部完整配对|459 个窗口、58 个 recordings，全部完整配对|通过|
|g 计数|核验 1,108 / 1,078 次；正式 153,586 / 148,860 次|核验 1,108（474 + 474 + 100 + 50 + 10）；正式按窗口 1 + 5·M_w + k_w 合计 153,586|核验 1,078（459 + 459 + 100 + 50 + 10）；正式合计 148,860|通过|
|h 删除输入的前向（前 10 个窗口，各删第 1 组的对象）|输出形状与基线相同、全为有限值；不计算 J|10 / 10：轨迹形状 (1, 1, 30, 2)，有限|10 / 10：轨迹形状 (1, 6, 30, 2)，模态分数形状 (1, 16)，均有限|通过|

说明：

1. a 项是注册第十二节第 2 条要求“据实补记”的材料：全部窗口的基线在批大小 1 下与存盘值逐位一致（存盘基线本身就是批大小 1 的单独前向，见第 2 节）。逐窗口差在 `verify/a_baseline_{SF,WF}_*.csv`。
2. d 项只记录、不作判据的量：
   - 逐模态轨迹最大差：SF 1.049e-5 m；WF 按返回的 6 个模态逐个比较为 7.629e-6 m，按 decoder 的 16 个模态 query 编号逐个比较也是 7.629e-6 m。
   - WF 中 Top-1 模态改变的窗口数：0（前 6 个模态的集合改变的窗口数也是 0）；Top-1 ADE 之差最大 1.164e-6 m。
   - 打乱表中没有恒等排列（两个模型都是 0 个）。逐窗口记录在 `verify/d_shuffle_{SF,WF}_*.csv`。
3. e 项的内容：对正式运行将要用到的每一个平移张量与删除张量都先在 CPU 上构造并检查了一遍。平移张量只改被选 agent 有效帧的第 0、1 列，位移长度与 δ 之差最大 3.80e-6 m（SF 3.802e-6，WF 3.801e-6；判据 2e-5 m），其余元素逐位不变；删除张量的 K−1 行与 S0 张量对应行逐位相同、次序不变；在 b 项的 10 个窗口中按 `data.py` 第 103 行的规则重建了全部 S_{o→i}，换入者都在末行，其余 K−1 行与 S0∖o 逐位相同。δ = 0 的 50 个张量与 S0 张量逐位相同。
4. h 项中 WF 的“模态概率”是 decoder 分类头对 16 个模态 query 的输出（logit）；`predict()` 只用它做 top-k 排序，不归一化、也不返回。核验时用只读的 forward hook 读取，不改变前向计算（a、c 两项与存盘值、与基线逐位一致可以佐证）。正式运行不挂 hook。
5. 核验用到的确定性设置：`torch.use_deterministic_algorithms(True)`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、TF32 关闭、cudnn.benchmark 关闭；torch 2.7.1+cu118、RTX 4090；FP32、eval、批大小 1；适配器随机种子 20261006（与标签生成相同）。
6. 核验前后的 GPU：两个进程启动前都是 1 MiB、无计算进程；结束后已释放（`logs/nvidia_smi_{before,after}_verify_*.txt`）。

第 7 节原稿在正式运行前生成，原文保留；其 `03:2x` 是原稿占位时点。核验汇总最终写入 UTC 2026-10-14T03:27:37Z，实际起止见 VERIFY_SUMMARY.json、ledger.json 和 pids.tsv。

## 8. 正式运行

原驱动使用 nohup，未用 setsid；父进程为 1、无控制终端、stdin=/dev/null、忽略 SIGHUP。SF 与 WF 串行运行，只正式运行一次，沿用全部通过核验的代码版本 `c2a0b7b72e6429b029a1175c1142e093693bb47af5f028929373d68d441cdffb`。每个窗口 1 次基线 + 5·M_w 次平移 + k_w 次删除；每个平移与删除张量都做注册断言。没有异常、中断、重做或重启。

|模型|启动登记 UTC|首段运行 UTC|结束 UTC|PID|基线|平移|删除|合计|有限值|
|---|---|---|---|---:|---:|---:|---:|---:|---|
|SF|2026-10-14T03:27:48Z|2026-10-14T03:27:54Z|2026-10-14T04:02:30Z|53110|474|144580|8532|153586|全部|
|WF|2026-10-14T04:02:32Z|2026-10-14T04:02:38Z|2026-10-14T04:37:07Z|54202|459|139680|8721|148860|全部|

启动登记时间包含进程初始化；COMPLETE 中 started_utc 是进入运行主体的时点。驱动分别于 UTC 04:02:31Z、04:37:08Z 记录 rc=0，阶段最终为 `STAGE formal DONE`。
两份完成标记 complete=true、all_finite=true；records 行数与注册逐项一致，正式记录 SHA256 已独立核对。

|正式记录|SHA256|
|---|---|
|[formal/records_SF.csv](formal/records_SF.csv)|`9d59ff74e3bd5e7625c2678798abe9c7ddec104a180b3dce62b6ef18658a5a7e`|
|[formal/records_WF.csv](formal/records_WF.csv)|`0f1bcc2dfe9befa332ff1e1c5bc3d096aebec9fae59f80821389d5308b83ca54`|

收尾检查见 [logs/registered_pids_after.txt](logs/registered_pids_after.txt)：已登记进程在该时点全部退出；报告生成等后续 CPU 辅助进程仍逐次由 reg.sh 登记并等待其退出。正式记录、完成标记、阶段日志和逐次尝试记录完整保留。

## 9. 前向计数两本账

|模型/阶段|注册|最终账|累计账|
|---|---:|---:|---:|
|SF_verify|1108|1108|1108|
|SF_formal|153586|153586|153586|
|WF_verify|1078|1078|1078|
|WF_formal|148860|148860|148860|
|总计|304632|304632|304632|

最终账 equals_registered=true；累计账共 4 次前向尝试，全部通过；累计−最终=0，explained_total=0，fully_explained=true。失败 0、中断 0、重做 0；分析、报告与清单检查均不执行模型前向，不增加这两本前向账。逐次尝试的版本、原因、起止 UTC、分类计数和 PID 见 [ledger.json](ledger.json) 及 `ledger_attempts/*.json`。

## 10. 偏离、披露与工程失败记录

1. 上面第 3 节那一次 `python -B` 调用。
2. 查看 `lc_supplement_v1/window_seed_rows.csv` 表头时用 `head` 打出了前两行，里面有一个窗口（SF，20 组，p = 1%）两个 seed 的 A 部分旧数值。它们是此前已分析过的结果，不是 H 的前向输出；发生在分析代码冻结之前。之后只读该文件的 model、size、p、seed、scene_id、fold、n、m、a1 九列。
3. 分析代码冻结前跑过一次测试（10 / 10 通过）和一次合成数据渲染预览，之后把记录格式拆到 `hrecords.py`、给“未定义”格的文字加了单位，再全部测试通过后才冻结。冻结后没有改动。
4. `conda list` 在 `/root/miniconda3` 下运行（带 `PYTHONDONTWRITEBYTECODE=1`），该目录没有做快照。
5. 本机：应用把一个后台等待任务的输出写在了它自己的临时目录，不在 `outputs/h_run_v1/` 下；该任务已停止。

本次接续新增记录：按交接继续，没有重做第 0–6 步、核验或正式前向；两份正式输出完成后才运行分析。最初一次受网络权限限制的只读 SSH 未连接成功，获得网络执行权限后继续；未使用密码或读取凭据。已登记的前向尝试没有工程失败。
**获准量纲修复（注册第十三节第 3 条偏离）**：旧名次表仅缺相对值、分母及删除表显式窗口数；旧 mm 数值没有变化。字段与表头审计一次列全 9 张表，见 [repair/UNIT_AUDIT.md](repair/UNIT_AUDIT.md)。停止报告 [STOP_REPORT.md](STOP_REPORT.md) 原样保留。用户授权后仅在副本新增输出，代码差异见 [repair/analyze_r2.diff](repair/analyze_r2.diff)（SHA256 `c5ede8474516a60af52c533acadb3f02100c19540741f1fac791aa6448945f0c`）。旧 analyze.py 哈希 `5867c67ed2eb7b7d3f8ae4a861bf8e34ff720de232bef62a66587a40ad51d632`，新哈希 `95b27a486618d04199c4e3cfc8877ccfd852e02da7cc047f5ae11b18e14bd724`；冻结时间和全部文件哈希见第 6 节。
新增相对值 = 原格内事件等权均值 ÷ 该格覆盖的不同窗口的 J_1(S0) 均值（窗口等权）；WF Top-1 ADE 和 minADE@6 表分别使用各自基线。概率与计数不换算。平移按名次 × δ 分格，同一名次各 δ 的窗口集合和分母逐格检查一致。
修复前已读取结果的范围：停止前只查看 SF 三张名次 CSV 的表头和前两行；另查看正式完成标记、计数、两本账和分析进程的格数量。审计只看字段与表头，未用真实数值选择修复方式。完整新旧分析文件其后只用于获准严格比对；报告采用修复后的完整结果。详见 [repair/DEVIATION.json](repair/DEVIATION.json)。
严格比对覆盖 19 份分析输出，全部通过，见 [repair/PARITY.json](repair/PARITY.json)（SHA256 `41657cdcbf6a5cac2612eeabf8c766740208346fc563c0b45c35c89dd1a6cc96`）：自助表、cells CSV、输入清单逐字节相同；旧名次 CSV 各行投影到旧列后逐字节相同；JSON 去掉新增名次字段及 meta.started_utc、meta.finished_utc 后原字段序列化字节相同；Markdown 去掉标识的新增量纲块后逐字节相同。没有排除其他字段，没有未授权差异；原 mm 列和原 mm 渲染均不变。
初次回拷没有保存本机系统 PID，只保留工具会话编号 90833，是进程登记偏离；其 161 个原输出已逐项 SHA256 相符，不影响数据。后续所有复制的本机系统 PID、起止与退出码记录在 [transfer/local_pids.tsv](transfer/local_pids.tsv)；未按进程模式终止任务。
报告装配脚本只读取已有证据、检查一致性并拼接报告，不计算新的统计量，不修改冻结代码。原分析输出与核验稿保留。
H 提出时已看过 A 部分诊断，分母一侧不是盲的；δ 是数据参照的压力尺度，未量化 nuPlan 标注误差。平移会改变相对位置与交互；名义次数匹配不保证两侧有效搜索次数相同。删除在截断生效窗口中产生 K−1 行、没有原生补位；新前向与 swap 存盘值的批组成不同，既有基线复现和 25 个 swap 的实测范围不覆盖其余全部 swap。WF 历史 checkpoint 与缓存对应关系未认证；结论只描述固定 checkpoint 条件下的开发集窗口。完整版本披露与局限见 [source/REGISTER_AS_RECEIVED.md](source/REGISTER_AS_RECEIVED.md) 第十一至十三节。

## 11. 快照、文件清单与回拷

原脚本 `code/snapshot_after.sh` 完成既有目录前后快照比对，TOTAL_DIFFERING_LINES=0；19 份比较均无文件新增或改动，既有 __pycache__/.pyc 条目数逐项一致。脚本只比较路径、类型、大小和 mtime 元数据，不读取封存窗口内容。`conda list` 所在 /root/miniconda3 未纳入快照，已披露。

```text
# before/after snapshot comparison, UTC 2026-10-14T04:46:46Z
# columns: name, entries before, entries after, differing lines (diff), __pycache__/.pyc entries before, after
confirmation_assets_v1__nuplan-devkit.tsv	2410	2410	0	197	197
confirmation_assets_v1__projects__skillformer.tsv	65	65	0	16	16
confirmation_experiment_v1.depth1.tsv	10	10	0	0	0
confirmation_experiment_v1__pkg.depth1.tsv	20	20	0	5	5
data_expansion_audit_v1.stat.tsv	2	2	0	0	0
data_size_learning_curve_v1.tsv	37992	37992	0	6	6
envs.tsv	53003	53003	0	14581	14581
h_inventory_v1.tsv	6	6	0	0	0
h_precount_v1.tsv	13	13	0	0	0
h_precount_v2.tsv	15	15	0	0	0
lc_supplement_v1.tsv	18	18	0	0	0
new_log_seed_workspace_v1__received__checkpoints.tsv	4	4	0	0	0
registration_guard_files.stat.tsv	4	4	0	0	0
selector_listwise_v1.depth1.tsv	45	45	0	6	6
selector_risk_veto_v1__vendor.depth1.tsv	4	4	0	0	0
selector_selection_conditioned_v1.depth1.tsv	63	63	0	6	6
selector_selection_conditioned_v1__dev_vendor.tsv	31	31	0	13	13
selector_selection_conditioned_v1__direct_wayformer.tsv	34	34	0	10	10
swap_gap_diagnostic_v1.tsv	169	169	0	0	0
TOTAL_DIFFERING_LINES	0
```

第 7 步原分析和获准重跑分析均由 code/reg.sh 登记并成功退出。修复版 SF/WF 输入绝对路径、大小与 SHA256 分别列在 [analysis_r2/inputs_sha256_SF.json](analysis_r2/inputs_sha256_SF.json)、[analysis_r2/inputs_sha256_WF.json](analysis_r2/inputs_sha256_WF.json)，与旧版输入清单逐字节相同；自助表哈希见第 5 节。
初次整体回拷的 161 个文件逐项 SHA256 相符，见 [transfer/initial_copy_verification.json](transfer/initial_copy_verification.json)。修复版及全部现有实验输出先完成回拷和逐项 SHA256 核验，见 [transfer/pre_report_copy_verification.json](transfer/pre_report_copy_verification.json)，再装配最终报告。报告与装配脚本随后增量回拷；完整清单见 [SHA256SUMS_ALL.txt](SHA256SUMS_ALL.txt)，最终核验见 [transfer/final_copy_verification.json](transfer/final_copy_verification.json)。清单不列自身；为避免循环自哈希，最后生成的本机核验记录另列其所用清单的哈希和检查范围。
输出包含：结构与动作映射；核验 JSON 与逐窗口核验表；冻结平移/打乱表及自助表；冻结分析代码、人工测试与输出；逐次前向记录、完成标记与 ledger；原始分析 JSON、所有格子的 CSV、名次 CSV、完整结果章节；输入清单、环境与 GPU 证据、PID、阶段日志和前后快照。

## 12. 分析结果

以下直接拼接修复后冻结代码生成的 `analysis_r2/section12_SF.md` 与 `analysis_r2/section12_WF.md`，完整保留主口径、固定 M、分层、M=1、删除、换入增量、多样性及名次表，并纳入获准新增的名次相对值、分母与窗口数。主统计量及原 mm 数值保持原值。比值只报告点估计、描述性区间及相对 1 的位置，有符号均值相对 0 描述；不解释为来源占比、headroom 被解释比例或可学习性结论。
统计输出完整性：SF 217 个统计格、WF 428 个统计格；指标分别为 SF Top-1 ADE、WF Top-1 ADE 与 minADE@6。输入检查、统计单位与各格的空样本/零分母次数见原 JSON 和 CSV；区间只作描述。

|模型|分析开始 UTC|分析结束 UTC|统计格|分析输入清单 SHA256|
|---|---|---|---:|---|
|SF|2026-10-14T05:52:18Z|2026-10-14T05:52:25Z|217|`f15be0d166f297874de7b872bcd04e3d90a4fb3da06a6a4a955c59f0b3a70b27`|
|WF|2026-10-14T05:53:13Z|2026-10-14T05:53:26Z|428|`01404524dfcbda2d0932c97da488fd5b59e5039fc23a57919dafcf44e5efb120`|

### SF

窗口 474 个，recordings 59 个；自助法 B = 10000，百分位区间取 numpy.quantile(…, [0.025, 0.975], method='linear')。
收益类量一律为“之前的 J 减之后的 J”（正值表示 J 下降）。方括号为 95% 区间；比值后注明区间相对 1 的位置，有符号均值后注明区间相对 0 的位置。mm 列为窗口等权均值，相对值列为同一组窗口上该量之和除以 J_1(S0) 之和。

#### SF · Top-1 ADE

基线 J_1(S0) 的窗口均值：540.797 [482.946, 603.369] mm。

**(a) 主口径 ρ(δ)**

|δ|分子 Σ E_{M_w}(D_pert) 的窗口均值 (mm)|分子相对值 (%)|ρ(δ)|
|---|---|---|---|
|2.4 cm|1.684 [0.916, 3.168]|0.311 [0.167, 0.575]|0.0180 [0.0102, 0.0298]，整体低于 1|
|5 cm|3.584 [1.890, 6.914]|0.663 [0.345, 1.253]|0.0384 [0.0211, 0.0650]，整体低于 1|
|10 cm|7.176 [3.777, 13.948]|1.327 [0.689, 2.528]|0.0768 [0.0423, 0.1310]，整体低于 1|
|11.5 cm|8.155 [4.346, 15.723]|1.508 [0.793, 2.852]|0.0873 [0.0488, 0.1478]，整体低于 1|
|20 cm|12.923 [7.487, 23.506]|2.390 [1.368, 4.255]|0.1383 [0.0844, 0.2208]，整体低于 1|

分母 S_w = E_{M_w}(D_w) 的窗口均值：93.456 [78.422, 112.614] mm（相对值 17.281 [14.704, 20.414] %）。G1_w 的窗口均值：104.191 [87.829, 124.104] mm（相对值 19.266 [16.407, 22.569] %）。Σ S_w / Σ G1_w = 0.8970 [0.8778, 0.9184]，整体低于 1。

**(b) 固定 M（只用 n_w ≥ M 的窗口）**

|M|窗口数|δ|分子 (mm)|分子相对值 (%)|分母 (mm)|分母相对值 (%)|比值|
|---|---:|---|---|---|---|---|---|
|8|474|2.4 cm|0.478 [0.307, 0.809]|0.088 [0.056, 0.147]|52.257 [44.913, 61.146]|9.663 [8.399, 11.096]|0.0091 [0.0060, 0.0140]，整体低于 1|
|8|474|5 cm|1.009 [0.633, 1.751]|0.187 [0.115, 0.318]|52.257 [44.913, 61.146]|9.663 [8.399, 11.096]|0.0193 [0.0124, 0.0303]，整体低于 1|
|8|474|10 cm|2.027 [1.264, 3.534]|0.375 [0.231, 0.643]|52.257 [44.913, 61.146]|9.663 [8.399, 11.096]|0.0388 [0.0249, 0.0612]，整体低于 1|
|8|474|11.5 cm|2.316 [1.456, 4.002]|0.428 [0.266, 0.728]|52.257 [44.913, 61.146]|9.663 [8.399, 11.096]|0.0443 [0.0287, 0.0694]，整体低于 1|
|8|474|20 cm|3.817 [2.556, 6.192]|0.706 [0.469, 1.127]|52.257 [44.913, 61.146]|9.663 [8.399, 11.096]|0.0730 [0.0505, 0.1068]，整体低于 1|
|16|474|2.4 cm|0.815 [0.482, 1.471]|0.151 [0.087, 0.267]|69.289 [58.538, 83.065]|12.812 [11.002, 15.039]|0.0118 [0.0073, 0.0187]，整体低于 1|
|16|474|5 cm|1.728 [0.995, 3.199]|0.320 [0.181, 0.581]|69.289 [58.538, 83.065]|12.812 [11.002, 15.039]|0.0249 [0.0150, 0.0406]，整体低于 1|
|16|474|10 cm|3.474 [1.988, 6.477]|0.642 [0.363, 1.175]|69.289 [58.538, 83.065]|12.812 [11.002, 15.039]|0.0501 [0.0301, 0.0818]，整体低于 1|
|16|474|11.5 cm|3.960 [2.288, 7.311]|0.732 [0.418, 1.327]|69.289 [58.538, 83.065]|12.812 [11.002, 15.039]|0.0571 [0.0347, 0.0926]，整体低于 1|
|16|474|20 cm|6.431 [4.013, 11.125]|1.189 [0.733, 2.021]|69.289 [58.538, 83.065]|12.812 [11.002, 15.039]|0.0928 [0.0610, 0.1407]，整体低于 1|
|32|459|2.4 cm|1.362 [0.699, 2.726]|0.252 [0.127, 0.493]|84.348 [70.545, 103.215]|15.629 [13.231, 18.698]|0.0162 [0.0087, 0.0277]，整体低于 1|
|32|459|5 cm|2.908 [1.442, 5.973]|0.539 [0.263, 1.077]|84.348 [70.545, 103.215]|15.629 [13.231, 18.698]|0.0345 [0.0180, 0.0605]，整体低于 1|
|32|459|10 cm|5.848 [2.883, 12.073]|1.084 [0.528, 2.181]|84.348 [70.545, 103.215]|15.629 [13.231, 18.698]|0.0693 [0.0362, 0.1224]，整体低于 1|
|32|459|11.5 cm|6.644 [3.317, 13.590]|1.231 [0.609, 2.459]|84.348 [70.545, 103.215]|15.629 [13.231, 18.698]|0.0788 [0.0416, 0.1379]，整体低于 1|
|32|459|20 cm|10.522 [5.771, 20.215]|1.950 [1.056, 3.666]|84.348 [70.545, 103.215]|15.629 [13.231, 18.698]|0.1247 [0.0728, 0.2050]，整体低于 1|
|64|422|2.4 cm|1.139 [0.895, 1.440]|0.223 [0.167, 0.294]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.0130 [0.0097, 0.0172]，整体低于 1|
|64|422|5 cm|2.340 [1.849, 2.953]|0.458 [0.346, 0.601]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.0266 [0.0202, 0.0351]，整体低于 1|
|64|422|10 cm|4.623 [3.701, 5.731]|0.905 [0.693, 1.169]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.0526 [0.0404, 0.0683]，整体低于 1|
|64|422|11.5 cm|5.302 [4.268, 6.542]|1.038 [0.798, 1.334]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.0603 [0.0467, 0.0780]，整体低于 1|
|64|422|20 cm|9.012 [7.402, 10.882]|1.765 [1.385, 2.232]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.1025 [0.0810, 0.1296]，整体低于 1|

**(c) 主口径按 M_w 分层**

|M_w 层|窗口数|recording 数|δ|分子 (mm)|分子相对值 (%)|分母 (mm)|分母相对值 (%)|ρ(δ)|
|---|---:|---:|---|---|---|---|---|---|
|1-15|0|0|2.4 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|5 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|10 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|11.5 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|20 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|16-31|15|14|2.4 cm|0.663 [0.297, 1.069]|0.115 [0.047, 0.202]|78.518 [32.680, 136.481]|13.663 [5.824, 23.034]|0.0084 [0.0053, 0.0151]，整体低于 1|
|16-31|15|14|5 cm|1.394 [0.617, 2.251]|0.242 [0.099, 0.426]|78.518 [32.680, 136.481]|13.663 [5.824, 23.034]|0.0177 [0.0111, 0.0318]，整体低于 1|
|16-31|15|14|10 cm|2.840 [1.260, 4.552]|0.494 [0.202, 0.869]|78.518 [32.680, 136.481]|13.663 [5.824, 23.034]|0.0362 [0.0224, 0.0665]，整体低于 1|
|16-31|15|14|11.5 cm|3.309 [1.451, 5.332]|0.576 [0.233, 1.015]|78.518 [32.680, 136.481]|13.663 [5.824, 23.034]|0.0421 [0.0258, 0.0772]，整体低于 1|
|16-31|15|14|20 cm|6.118 [2.533, 10.084]|1.065 [0.411, 1.886]|78.518 [32.680, 136.481]|13.663 [5.824, 23.034]|0.0779 [0.0461, 0.1393]，整体低于 1|
|32-47|20|16|2.4 cm|14.791 [0.238, 43.597]|1.458 [0.026, 3.532]|238.878 [47.669, 565.169]|23.541 [5.511, 45.549]|0.0619 [0.0038, 0.0787]，整体低于 1|
|32-47|20|16|5 cm|33.307 [0.493, 98.266]|3.282 [0.055, 7.960]|238.878 [47.669, 565.169]|23.541 [5.511, 45.549]|0.1394 [0.0079, 0.1773]，整体低于 1|
|32-47|20|16|10 cm|67.993 [0.987, 200.611]|6.701 [0.110, 16.248]|238.878 [47.669, 565.169]|23.541 [5.511, 45.549]|0.2846 [0.0160, 0.3620]，整体低于 1|
|32-47|20|16|11.5 cm|76.158 [1.141, 224.591]|7.505 [0.127, 18.190]|238.878 [47.669, 565.169]|23.541 [5.511, 45.549]|0.3188 [0.0184, 0.4052]，整体低于 1|
|32-47|20|16|20 cm|106.792 [2.015, 313.597]|10.524 [0.226, 25.389]|238.878 [47.669, 565.169]|23.541 [5.511, 45.549]|0.4471 [0.0328, 0.5652]，整体低于 1|
|48-63|17|13|2.4 cm|0.694 [0.400, 1.005]|0.099 [0.048, 0.176]|73.152 [30.960, 124.198]|10.439 [4.453, 19.633]|0.0095 [0.0056, 0.0216]，整体低于 1|
|48-63|17|13|5 cm|1.435 [0.823, 2.083]|0.205 [0.100, 0.364]|73.152 [30.960, 124.198]|10.439 [4.453, 19.633]|0.0196 [0.0116, 0.0447]，整体低于 1|
|48-63|17|13|10 cm|2.820 [1.591, 4.117]|0.402 [0.195, 0.720]|73.152 [30.960, 124.198]|10.439 [4.453, 19.633]|0.0386 [0.0223, 0.0885]，整体低于 1|
|48-63|17|13|11.5 cm|3.231 [1.813, 4.722]|0.461 [0.224, 0.825]|73.152 [30.960, 124.198]|10.439 [4.453, 19.633]|0.0442 [0.0254, 0.1016]，整体低于 1|
|48-63|17|13|20 cm|5.552 [3.062, 8.164]|0.792 [0.379, 1.420]|73.152 [30.960, 124.198]|10.439 [4.453, 19.633]|0.0759 [0.0423, 0.1756]，整体低于 1|
|64|422|55|2.4 cm|1.139 [0.895, 1.440]|0.223 [0.167, 0.294]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.0130 [0.0097, 0.0172]，整体低于 1|
|64|422|55|5 cm|2.340 [1.849, 2.953]|0.458 [0.346, 0.601]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.0266 [0.0202, 0.0351]，整体低于 1|
|64|422|55|10 cm|4.623 [3.701, 5.731]|0.905 [0.693, 1.169]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.0526 [0.0404, 0.0683]，整体低于 1|
|64|422|55|11.5 cm|5.302 [4.268, 6.542]|1.038 [0.798, 1.334]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.0603 [0.0467, 0.0780]，整体低于 1|
|64|422|55|20 cm|9.012 [7.402, 10.882]|1.765 [1.385, 2.232]|87.913 [76.935, 100.219]|17.215 [14.899, 19.723]|0.1025 [0.0810, 0.1296]，整体低于 1|

**(d) 删除对照 ρ_rem（m_w = min(k_w, n_w) = k_w）**

分子 Σ E_{m_w}(D_rem) 的窗口均值：65.344 [51.148, 84.893] mm（相对值 12.083 [9.636, 15.341] %）；分母 Σ E_{m_w}(D_w) 的窗口均值：72.180 [60.813, 86.965] mm（相对值 13.347 [11.429, 15.716] %）；ρ_rem = 0.9053 [0.7885, 1.0207]，包含 1。

**(e) M = 1 口径（先在窗口内平均，再按窗口等权平均；只作与文献可比的参照）**

|对象|有符号均值 (mm)|有符号均值相对值 (%)|Abs(Δ) (mm)|%Abs(Δ) (%)|
|---|---|---|---|---|
|平移 δ = 2.4 cm|-0.014 [-0.039, 0.001]，包含 0|-0.003 [-0.007, 0.000]，包含 0|0.170 [0.114, 0.276]|0.031 [0.021, 0.050]|
|平移 δ = 5 cm|-0.021 [-0.051, 0.003]，包含 0|-0.004 [-0.009, 0.001]，包含 0|0.348 [0.237, 0.558]|0.064 [0.043, 0.102]|
|平移 δ = 10 cm|-0.008 [-0.062, 0.047]，包含 0|-0.001 [-0.012, 0.008]，包含 0|0.665 [0.475, 1.017]|0.123 [0.086, 0.185]|
|平移 δ = 11.5 cm|0.001 [-0.067, 0.077]，包含 0|0.000 [-0.013, 0.014]，包含 0|0.751 [0.547, 1.128]|0.139 [0.099, 0.206]|
|平移 δ = 20 cm|0.082 [-0.073, 0.314]，包含 0|0.015 [-0.014, 0.056]，包含 0|1.182 [0.942, 1.584]|0.219 [0.170, 0.290]|
|删除 D_rem|-0.994 [-2.505, 0.654]，包含 0|-0.184 [-0.478, 0.119]，包含 0|18.667 [17.005, 20.695]|3.452 [3.153, 3.775]|
|swap D（机会参照）|-4.340 [-8.595, -0.211]，整体低于 0|-0.803 [-1.666, -0.037]，整体低于 0|32.261 [28.338, 36.402]|5.965 [5.052, 7.015]|
|换入增量 I(o,i)|-3.346 [-7.505, 0.757]，包含 0|-0.619 [-1.449, 0.134]，包含 0|26.762 [23.154, 30.580]|4.949 [4.088, 5.947]|

**(j) 按原生名次的描述表（只列点估计与计数；格内全部事件等权合并，不做检验）**

swap 的平均 D（mm）：行 = 换出名次，列 = 换入候选相对位置十分位（第 1 档离 ego 最近）。

|换出名次|第1档|第2档|第3档|第4档|第5档|第6档|第7档|第8档|第9档|第10档|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|-2.162|-3.611|-2.265|-7.600|-3.476|-4.512|-14.485|-10.524|-8.231|-7.113|-6.300|
|2|-3.523|-2.452|-2.557|-4.787|-3.557|-8.310|-12.516|-11.355|-8.842|-6.967|-6.459|
|3|-3.057|-1.094|-0.217|-3.662|-1.025|-5.547|-10.390|-8.032|-5.253|-6.707|-4.460|
|4|-5.435|-3.700|-3.902|-6.089|-4.810|-8.603|-13.474|-11.335|-8.899|-8.214|-7.425|
|5|-5.318|-3.719|-2.978|-7.053|-3.758|-8.927|-15.089|-11.740|-9.183|-8.856|-7.635|
|6|-5.307|-4.186|-3.991|-6.607|-4.461|-8.466|-13.791|-11.506|-8.880|-8.366|-7.529|
|7|-3.656|-2.087|-1.230|-4.104|-1.833|-6.548|-11.270|-9.481|-7.398|-5.861|-5.345|
|8|-6.713|-6.407|-5.843|-9.063|-6.823|-10.983|-16.624|-13.208|-11.408|-12.637|-9.881|
|9|-4.634|-2.864|-2.706|-6.031|-3.205|-7.261|-12.313|-11.366|-8.052|-6.724|-6.508|
|10|-4.084|-2.500|-2.586|-4.956|-2.957|-7.683|-12.235|-10.089|-7.732|-7.111|-6.174|
|11|-1.179|-0.388|0.423|-2.700|-0.324|-5.485|-9.504|-8.289|-5.426|-4.832|-3.737|
|12|-2.074|-0.671|-0.026|-3.552|-0.471|-5.522|-10.881|-8.966|-5.991|-4.487|-4.259|
|13|0.448|1.570|2.844|-1.117|3.034|-2.395|-8.361|-4.885|-2.317|-0.630|-1.209|
|14|-3.872|-2.673|-1.584|-5.242|-2.557|-7.379|-12.785|-10.645|-8.193|-6.771|-6.153|
|15|-2.870|-1.549|-1.196|-3.996|-2.104|-6.286|-11.151|-9.838|-6.987|-6.589|-5.215|
|16|-3.472|-1.654|-0.409|-5.018|-1.911|-6.029|-11.017|-9.142|-6.324|-6.381|-5.108|
|17|-3.119|-1.665|-2.085|-4.131|-2.234|-7.115|-11.862|-9.048|-6.850|-6.020|-5.400|
|18|-2.143|-0.335|-0.214|-3.755|0.097|-5.335|-10.359|-8.325|-5.253|-5.394|-4.080|
|合计|-3.454|-2.221|-1.696|-4.970|-2.354|-6.799|-12.117|-9.876|-7.290|-6.648|-5.715|

swap 的 P(D > 0)：

|换出名次|第1档|第2档|第3档|第4档|第5档|第6档|第7档|第8档|第9档|第10档|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|45.6%|47.8%|49.5%|47.4%|50.1%|46.3%|46.0%|44.5%|47.2%|45.3%|47.0%|
|2|48.6%|49.0%|47.5%|48.5%|48.1%|45.4%|45.9%|46.8%|47.5%|45.7%|47.4%|
|3|50.4%|50.5%|51.1%|49.8%|53.7%|49.4%|50.8%|52.6%|49.8%|50.5%|50.8%|
|4|49.5%|46.2%|47.5%|48.9%|50.7%|46.8%|45.7%|45.6%|47.1%|49.4%|47.7%|
|5|48.8%|47.3%|49.7%|46.9%|51.5%|45.6%|46.5%|46.5%|44.9%|46.4%|47.4%|
|6|46.1%|47.4%|48.4%|47.2%|50.1%|45.3%|45.7%|45.1%|47.0%|46.5%|46.8%|
|7|48.5%|49.2%|49.4%|47.0%|52.4%|49.9%|48.0%|46.1%|47.1%|48.4%|48.6%|
|8|48.8%|49.7%|49.2%|49.0%|51.3%|45.8%|46.9%|45.4%|47.5%|46.4%|48.0%|
|9|49.6%|49.7%|50.9%|49.6%|53.8%|49.1%|48.9%|48.2%|48.8%|47.1%|49.6%|
|10|48.8%|50.1%|51.0%|50.5%|52.6%|47.7%|47.0%|48.4%|49.6%|48.8%|49.4%|
|11|50.8%|50.2%|53.2%|50.3%|54.7%|50.1%|48.5%|47.9%|49.5%|46.7%|50.3%|
|12|51.7%|52.5%|51.6%|50.6%|52.9%|50.2%|47.5%|46.9%|50.2%|47.1%|50.2%|
|13|48.9%|50.9%|52.1%|50.3%|51.4%|48.9%|47.2%|49.7%|47.0%|48.3%|49.4%|
|14|47.8%|48.3%|49.0%|46.8%|47.9%|46.7%|44.7%|45.2%|46.3%|46.1%|46.9%|
|15|48.0%|48.1%|49.8%|47.3%|49.1%|45.4%|46.3%|45.1%|45.8%|45.3%|47.1%|
|16|51.3%|48.5%|51.2%|48.3%|53.0%|49.3%|48.3%|47.1%|47.3%|47.5%|49.2%|
|17|47.9%|47.2%|47.8%|47.9%|48.9%|46.0%|45.2%|44.5%|46.7%|45.9%|46.8%|
|18|47.9%|47.1%|49.9%|45.9%|49.8%|46.4%|45.9%|45.2%|46.3%|45.4%|47.0%|
|合计|48.8%|48.9%|49.9%|48.5%|51.2%|47.5%|47.0%|46.7%|47.5%|47.0%|48.3%|

swap 的计数（swap 数 / 窗口数）：

|换出名次|第1档|第2档|第3档|第4档|第5档|第6档|第7档|第8档|第9档|第10档|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|2|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|3|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|4|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|5|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|6|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|7|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|8|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|9|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|10|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|11|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|12|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|13|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|14|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|15|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|16|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|17|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|18|1170 / 474|930 / 393|972 / 401|932 / 384|872 / 366|1032 / 427|971 / 399|933 / 386|969 / 408|735 / 307|9516 / 474|
|合计|21060 / 474|16740 / 393|17496 / 401|16776 / 384|15696 / 366|18576 / 427|17478 / 399|16794 / 386|17442 / 408|13230 / 307|171288 / 474|

删除：按被删 agent 的名次。

|名次|删除次数（= 窗口数）|平均 D_rem (mm)|P(D_rem > 0)|
|---:|---:|---:|---:|
|1|474|4.954|46.0%|
|2|474|0.739|46.4%|
|3|474|-3.514|44.5%|
|4|474|-2.798|47.5%|
|5|474|-3.629|47.5%|
|6|474|-3.654|46.2%|
|7|474|-1.596|48.5%|
|8|474|-1.867|47.9%|
|9|474|-3.156|44.9%|
|10|474|-2.610|45.1%|
|11|474|0.625|48.9%|
|12|474|-1.133|45.4%|
|13|474|0.534|46.8%|
|14|474|-1.327|45.4%|
|15|474|-0.363|48.1%|
|16|474|-1.407|47.0%|
|17|474|2.299|45.1%|
|18|474|0.003|46.2%|

平移的 Abs(Δ)（mm）：按被平移 agent 的名次与 δ；括号内为抽样次数 / 窗口数。

|名次|δ = 2.4 cm|δ = 5 cm|δ = 10 cm|δ = 11.5 cm|δ = 20 cm|
|---:|---:|---:|---:|---:|---:|
|1|1.049（1618 / 454）|2.132（1618 / 454）|3.928（1618 / 454）|4.366（1618 / 454）|6.162（1618 / 454）|
|2|0.250（1557 / 449）|0.521（1557 / 449）|1.049（1557 / 449）|1.208（1557 / 449）|2.111（1557 / 449）|
|3|0.183（1605 / 459）|0.379（1605 / 459）|0.747（1605 / 459）|0.854（1605 / 459）|1.450（1605 / 459）|
|4|0.127（1618 / 456）|0.265（1618 / 456）|0.528（1618 / 456）|0.606（1618 / 456）|1.049（1618 / 456）|
|5|0.172（1559 / 450）|0.361（1559 / 450）|0.737（1559 / 450）|0.851（1559 / 450）|1.498（1559 / 450）|
|6|0.093（1651 / 455）|0.192（1651 / 455）|0.379（1651 / 455）|0.435（1651 / 455）|0.757（1651 / 455）|
|7|0.107（1573 / 446）|0.225（1573 / 446）|0.459（1573 / 446）|0.531（1573 / 446）|0.969（1573 / 446）|
|8|0.101（1589 / 454）|0.208（1589 / 454）|0.412（1589 / 454）|0.473（1589 / 454）|0.816（1589 / 454）|
|9|0.082（1671 / 457）|0.170（1671 / 457）|0.339（1671 / 457）|0.389（1671 / 457）|0.660（1671 / 457）|
|10|0.068（1654 / 454）|0.141（1654 / 454）|0.284（1654 / 454）|0.328（1654 / 454）|0.579（1654 / 454）|
|11|0.070（1639 / 458）|0.146（1639 / 458）|0.288（1639 / 458）|0.330（1639 / 458）|0.559（1639 / 458）|
|12|0.070（1532 / 451）|0.145（1532 / 451）|0.294（1532 / 451）|0.340（1532 / 451）|0.595（1532 / 451）|
|13|0.059（1636 / 460）|0.124（1636 / 460）|0.248（1636 / 460）|0.285（1636 / 460）|0.498（1636 / 460）|
|14|0.064（1627 / 461）|0.133（1627 / 461）|0.264（1627 / 461）|0.302（1627 / 461）|0.520（1627 / 461）|
|15|0.049（1623 / 451）|0.102（1623 / 451）|0.201（1623 / 451）|0.231（1623 / 451）|0.404（1623 / 451）|
|16|0.062（1583 / 455）|0.128（1583 / 455）|0.253（1583 / 455）|0.291（1583 / 455）|0.495（1583 / 455）|
|17|0.065（1589 / 457）|0.137（1589 / 457）|0.277（1589 / 457）|0.320（1589 / 457）|0.564（1589 / 457）|
|18|0.058（1592 / 450）|0.121（1592 / 450）|0.239（1592 / 450）|0.273（1592 / 450）|0.466（1592 / 450）|

<!-- R2 rank-relative begin:top1 -->

**补充：名次描述表的相对值（获准量纲修复）**

每格原均值保留格内事件等权口径；相对值 = 该均值 ÷ 该格覆盖的不同窗口的 J_1(S0) 均值（窗口等权）。分母与窗口数逐格列出；WF 各指标使用自己的基线。P(D > 0) 与计数不换算。以下只列点估计与计数。

swap：

|换出名次|换入候选十分位|窗口数|分母基线均值 (mm)|平均 D (mm)|相对值 (%)|
|---|---|---:|---:|---:|---:|
|1|1|474|540.797|-2.162|-0.400|
|1|2|393|512.534|-3.611|-0.704|
|1|3|401|499.722|-2.265|-0.453|
|1|4|384|514.644|-7.600|-1.477|
|1|5|366|491.135|-3.476|-0.708|
|1|6|427|535.869|-4.512|-0.842|
|1|7|399|512.813|-14.485|-2.825|
|1|8|386|501.035|-10.524|-2.100|
|1|9|408|510.821|-8.231|-1.611|
|1|10|307|481.040|-7.113|-1.479|
|1|all|474|540.797|-6.300|-1.165|
|2|1|474|540.797|-3.523|-0.651|
|2|2|393|512.534|-2.452|-0.478|
|2|3|401|499.722|-2.557|-0.512|
|2|4|384|514.644|-4.787|-0.930|
|2|5|366|491.135|-3.557|-0.724|
|2|6|427|535.869|-8.310|-1.551|
|2|7|399|512.813|-12.516|-2.441|
|2|8|386|501.035|-11.355|-2.266|
|2|9|408|510.821|-8.842|-1.731|
|2|10|307|481.040|-6.967|-1.448|
|2|all|474|540.797|-6.459|-1.194|
|3|1|474|540.797|-3.057|-0.565|
|3|2|393|512.534|-1.094|-0.213|
|3|3|401|499.722|-0.217|-0.044|
|3|4|384|514.644|-3.662|-0.712|
|3|5|366|491.135|-1.025|-0.209|
|3|6|427|535.869|-5.547|-1.035|
|3|7|399|512.813|-10.390|-2.026|
|3|8|386|501.035|-8.032|-1.603|
|3|9|408|510.821|-5.253|-1.028|
|3|10|307|481.040|-6.707|-1.394|
|3|all|474|540.797|-4.460|-0.825|
|4|1|474|540.797|-5.435|-1.005|
|4|2|393|512.534|-3.700|-0.722|
|4|3|401|499.722|-3.902|-0.781|
|4|4|384|514.644|-6.089|-1.183|
|4|5|366|491.135|-4.810|-0.979|
|4|6|427|535.869|-8.603|-1.605|
|4|7|399|512.813|-13.474|-2.627|
|4|8|386|501.035|-11.335|-2.262|
|4|9|408|510.821|-8.899|-1.742|
|4|10|307|481.040|-8.214|-1.708|
|4|all|474|540.797|-7.425|-1.373|
|5|1|474|540.797|-5.318|-0.983|
|5|2|393|512.534|-3.719|-0.726|
|5|3|401|499.722|-2.978|-0.596|
|5|4|384|514.644|-7.053|-1.370|
|5|5|366|491.135|-3.758|-0.765|
|5|6|427|535.869|-8.927|-1.666|
|5|7|399|512.813|-15.089|-2.942|
|5|8|386|501.035|-11.740|-2.343|
|5|9|408|510.821|-9.183|-1.798|
|5|10|307|481.040|-8.856|-1.841|
|5|all|474|540.797|-7.635|-1.412|
|6|1|474|540.797|-5.307|-0.981|
|6|2|393|512.534|-4.186|-0.817|
|6|3|401|499.722|-3.991|-0.799|
|6|4|384|514.644|-6.607|-1.284|
|6|5|366|491.135|-4.461|-0.908|
|6|6|427|535.869|-8.466|-1.580|
|6|7|399|512.813|-13.791|-2.689|
|6|8|386|501.035|-11.506|-2.296|
|6|9|408|510.821|-8.880|-1.738|
|6|10|307|481.040|-8.366|-1.739|
|6|all|474|540.797|-7.529|-1.392|
|7|1|474|540.797|-3.656|-0.676|
|7|2|393|512.534|-2.087|-0.407|
|7|3|401|499.722|-1.230|-0.246|
|7|4|384|514.644|-4.104|-0.797|
|7|5|366|491.135|-1.833|-0.373|
|7|6|427|535.869|-6.548|-1.222|
|7|7|399|512.813|-11.270|-2.198|
|7|8|386|501.035|-9.481|-1.892|
|7|9|408|510.821|-7.398|-1.448|
|7|10|307|481.040|-5.861|-1.218|
|7|all|474|540.797|-5.345|-0.988|
|8|1|474|540.797|-6.713|-1.241|
|8|2|393|512.534|-6.407|-1.250|
|8|3|401|499.722|-5.843|-1.169|
|8|4|384|514.644|-9.063|-1.761|
|8|5|366|491.135|-6.823|-1.389|
|8|6|427|535.869|-10.983|-2.050|
|8|7|399|512.813|-16.624|-3.242|
|8|8|386|501.035|-13.208|-2.636|
|8|9|408|510.821|-11.408|-2.233|
|8|10|307|481.040|-12.637|-2.627|
|8|all|474|540.797|-9.881|-1.827|
|9|1|474|540.797|-4.634|-0.857|
|9|2|393|512.534|-2.864|-0.559|
|9|3|401|499.722|-2.706|-0.542|
|9|4|384|514.644|-6.031|-1.172|
|9|5|366|491.135|-3.205|-0.653|
|9|6|427|535.869|-7.261|-1.355|
|9|7|399|512.813|-12.313|-2.401|
|9|8|386|501.035|-11.366|-2.269|
|9|9|408|510.821|-8.052|-1.576|
|9|10|307|481.040|-6.724|-1.398|
|9|all|474|540.797|-6.508|-1.203|
|10|1|474|540.797|-4.084|-0.755|
|10|2|393|512.534|-2.500|-0.488|
|10|3|401|499.722|-2.586|-0.517|
|10|4|384|514.644|-4.956|-0.963|
|10|5|366|491.135|-2.957|-0.602|
|10|6|427|535.869|-7.683|-1.434|
|10|7|399|512.813|-12.235|-2.386|
|10|8|386|501.035|-10.089|-2.014|
|10|9|408|510.821|-7.732|-1.514|
|10|10|307|481.040|-7.111|-1.478|
|10|all|474|540.797|-6.174|-1.142|
|11|1|474|540.797|-1.179|-0.218|
|11|2|393|512.534|-0.388|-0.076|
|11|3|401|499.722|0.423|0.085|
|11|4|384|514.644|-2.700|-0.525|
|11|5|366|491.135|-0.324|-0.066|
|11|6|427|535.869|-5.485|-1.024|
|11|7|399|512.813|-9.504|-1.853|
|11|8|386|501.035|-8.289|-1.654|
|11|9|408|510.821|-5.426|-1.062|
|11|10|307|481.040|-4.832|-1.005|
|11|all|474|540.797|-3.737|-0.691|
|12|1|474|540.797|-2.074|-0.383|
|12|2|393|512.534|-0.671|-0.131|
|12|3|401|499.722|-0.026|-0.005|
|12|4|384|514.644|-3.552|-0.690|
|12|5|366|491.135|-0.471|-0.096|
|12|6|427|535.869|-5.522|-1.031|
|12|7|399|512.813|-10.881|-2.122|
|12|8|386|501.035|-8.966|-1.790|
|12|9|408|510.821|-5.991|-1.173|
|12|10|307|481.040|-4.487|-0.933|
|12|all|474|540.797|-4.259|-0.788|
|13|1|474|540.797|0.448|0.083|
|13|2|393|512.534|1.570|0.306|
|13|3|401|499.722|2.844|0.569|
|13|4|384|514.644|-1.117|-0.217|
|13|5|366|491.135|3.034|0.618|
|13|6|427|535.869|-2.395|-0.447|
|13|7|399|512.813|-8.361|-1.630|
|13|8|386|501.035|-4.885|-0.975|
|13|9|408|510.821|-2.317|-0.454|
|13|10|307|481.040|-0.630|-0.131|
|13|all|474|540.797|-1.209|-0.224|
|14|1|474|540.797|-3.872|-0.716|
|14|2|393|512.534|-2.673|-0.522|
|14|3|401|499.722|-1.584|-0.317|
|14|4|384|514.644|-5.242|-1.019|
|14|5|366|491.135|-2.557|-0.521|
|14|6|427|535.869|-7.379|-1.377|
|14|7|399|512.813|-12.785|-2.493|
|14|8|386|501.035|-10.645|-2.125|
|14|9|408|510.821|-8.193|-1.604|
|14|10|307|481.040|-6.771|-1.407|
|14|all|474|540.797|-6.153|-1.138|
|15|1|474|540.797|-2.870|-0.531|
|15|2|393|512.534|-1.549|-0.302|
|15|3|401|499.722|-1.196|-0.239|
|15|4|384|514.644|-3.996|-0.776|
|15|5|366|491.135|-2.104|-0.428|
|15|6|427|535.869|-6.286|-1.173|
|15|7|399|512.813|-11.151|-2.174|
|15|8|386|501.035|-9.838|-1.964|
|15|9|408|510.821|-6.987|-1.368|
|15|10|307|481.040|-6.589|-1.370|
|15|all|474|540.797|-5.215|-0.964|
|16|1|474|540.797|-3.472|-0.642|
|16|2|393|512.534|-1.654|-0.323|
|16|3|401|499.722|-0.409|-0.082|
|16|4|384|514.644|-5.018|-0.975|
|16|5|366|491.135|-1.911|-0.389|
|16|6|427|535.869|-6.029|-1.125|
|16|7|399|512.813|-11.017|-2.148|
|16|8|386|501.035|-9.142|-1.825|
|16|9|408|510.821|-6.324|-1.238|
|16|10|307|481.040|-6.381|-1.326|
|16|all|474|540.797|-5.108|-0.945|
|17|1|474|540.797|-3.119|-0.577|
|17|2|393|512.534|-1.665|-0.325|
|17|3|401|499.722|-2.085|-0.417|
|17|4|384|514.644|-4.131|-0.803|
|17|5|366|491.135|-2.234|-0.455|
|17|6|427|535.869|-7.115|-1.328|
|17|7|399|512.813|-11.862|-2.313|
|17|8|386|501.035|-9.048|-1.806|
|17|9|408|510.821|-6.850|-1.341|
|17|10|307|481.040|-6.020|-1.252|
|17|all|474|540.797|-5.400|-0.999|
|18|1|474|540.797|-2.143|-0.396|
|18|2|393|512.534|-0.335|-0.065|
|18|3|401|499.722|-0.214|-0.043|
|18|4|384|514.644|-3.755|-0.730|
|18|5|366|491.135|0.097|0.020|
|18|6|427|535.869|-5.335|-0.996|
|18|7|399|512.813|-10.359|-2.020|
|18|8|386|501.035|-8.325|-1.661|
|18|9|408|510.821|-5.253|-1.028|
|18|10|307|481.040|-5.394|-1.121|
|18|all|474|540.797|-4.080|-0.754|
|all|1|474|540.797|-3.454|-0.639|
|all|2|393|512.534|-2.221|-0.433|
|all|3|401|499.722|-1.696|-0.339|
|all|4|384|514.644|-4.970|-0.966|
|all|5|366|491.135|-2.354|-0.479|
|all|6|427|535.869|-6.799|-1.269|
|all|7|399|512.813|-12.117|-2.363|
|all|8|386|501.035|-9.876|-1.971|
|all|9|408|510.821|-7.290|-1.427|
|all|10|307|481.040|-6.648|-1.382|
|all|all|474|540.797|-5.715|-1.057|

删除：

|被删名次|窗口数|分母基线均值 (mm)|平均 D_rem (mm)|相对值 (%)|
|---:|---:|---:|---:|---:|
|1|474|540.797|4.954|0.916|
|2|474|540.797|0.739|0.137|
|3|474|540.797|-3.514|-0.650|
|4|474|540.797|-2.798|-0.517|
|5|474|540.797|-3.629|-0.671|
|6|474|540.797|-3.654|-0.676|
|7|474|540.797|-1.596|-0.295|
|8|474|540.797|-1.867|-0.345|
|9|474|540.797|-3.156|-0.584|
|10|474|540.797|-2.610|-0.483|
|11|474|540.797|0.625|0.116|
|12|474|540.797|-1.133|-0.209|
|13|474|540.797|0.534|0.099|
|14|474|540.797|-1.327|-0.245|
|15|474|540.797|-0.363|-0.067|
|16|474|540.797|-1.407|-0.260|
|17|474|540.797|2.299|0.425|
|18|474|540.797|0.003|0.001|

平移：名次 × δ；同一名次各 δ 的窗口和分母相同，代码逐格断言。

|被平移名次|δ (cm)|窗口数|分母基线均值 (mm)|Abs(Δ) (mm)|相对值 (%)|
|---:|---:|---:|---:|---:|---:|
|1|2.4|454|538.487|1.049|0.195|
|1|5|454|538.487|2.132|0.396|
|1|10|454|538.487|3.928|0.729|
|1|11.5|454|538.487|4.366|0.811|
|1|20|454|538.487|6.162|1.144|
|2|2.4|449|538.333|0.250|0.046|
|2|5|449|538.333|0.521|0.097|
|2|10|449|538.333|1.049|0.195|
|2|11.5|449|538.333|1.208|0.224|
|2|20|449|538.333|2.111|0.392|
|3|2.4|459|535.158|0.183|0.034|
|3|5|459|535.158|0.379|0.071|
|3|10|459|535.158|0.747|0.140|
|3|11.5|459|535.158|0.854|0.160|
|3|20|459|535.158|1.450|0.271|
|4|2.4|456|547.006|0.127|0.023|
|4|5|456|547.006|0.265|0.049|
|4|10|456|547.006|0.528|0.096|
|4|11.5|456|547.006|0.606|0.111|
|4|20|456|547.006|1.049|0.192|
|5|2.4|450|543.427|0.172|0.032|
|5|5|450|543.427|0.361|0.066|
|5|10|450|543.427|0.737|0.136|
|5|11.5|450|543.427|0.851|0.157|
|5|20|450|543.427|1.498|0.276|
|6|2.4|455|545.048|0.093|0.017|
|6|5|455|545.048|0.192|0.035|
|6|10|455|545.048|0.379|0.070|
|6|11.5|455|545.048|0.435|0.080|
|6|20|455|545.048|0.757|0.139|
|7|2.4|446|531.758|0.107|0.020|
|7|5|446|531.758|0.225|0.042|
|7|10|446|531.758|0.459|0.086|
|7|11.5|446|531.758|0.531|0.100|
|7|20|446|531.758|0.969|0.182|
|8|2.4|454|534.717|0.101|0.019|
|8|5|454|534.717|0.208|0.039|
|8|10|454|534.717|0.412|0.077|
|8|11.5|454|534.717|0.473|0.088|
|8|20|454|534.717|0.816|0.153|
|9|2.4|457|539.491|0.082|0.015|
|9|5|457|539.491|0.170|0.032|
|9|10|457|539.491|0.339|0.063|
|9|11.5|457|539.491|0.389|0.072|
|9|20|457|539.491|0.660|0.122|
|10|2.4|454|529.529|0.068|0.013|
|10|5|454|529.529|0.141|0.027|
|10|10|454|529.529|0.284|0.054|
|10|11.5|454|529.529|0.328|0.062|
|10|20|454|529.529|0.579|0.109|
|11|2.4|458|529.343|0.070|0.013|
|11|5|458|529.343|0.146|0.028|
|11|10|458|529.343|0.288|0.054|
|11|11.5|458|529.343|0.330|0.062|
|11|20|458|529.343|0.559|0.106|
|12|2.4|451|545.902|0.070|0.013|
|12|5|451|545.902|0.145|0.027|
|12|10|451|545.902|0.294|0.054|
|12|11.5|451|545.902|0.340|0.062|
|12|20|451|545.902|0.595|0.109|
|13|2.4|460|542.760|0.059|0.011|
|13|5|460|542.760|0.124|0.023|
|13|10|460|542.760|0.248|0.046|
|13|11.5|460|542.760|0.285|0.053|
|13|20|460|542.760|0.498|0.092|
|14|2.4|461|536.682|0.064|0.012|
|14|5|461|536.682|0.133|0.025|
|14|10|461|536.682|0.264|0.049|
|14|11.5|461|536.682|0.302|0.056|
|14|20|461|536.682|0.520|0.097|
|15|2.4|451|542.218|0.049|0.009|
|15|5|451|542.218|0.102|0.019|
|15|10|451|542.218|0.201|0.037|
|15|11.5|451|542.218|0.231|0.043|
|15|20|451|542.218|0.404|0.075|
|16|2.4|455|533.550|0.062|0.012|
|16|5|455|533.550|0.128|0.024|
|16|10|455|533.550|0.253|0.047|
|16|11.5|455|533.550|0.291|0.054|
|16|20|455|533.550|0.495|0.093|
|17|2.4|457|535.128|0.065|0.012|
|17|5|457|535.128|0.137|0.026|
|17|10|457|535.128|0.277|0.052|
|17|11.5|457|535.128|0.320|0.060|
|17|20|457|535.128|0.564|0.105|
|18|2.4|450|541.459|0.058|0.011|
|18|5|450|541.459|0.121|0.022|
|18|10|450|541.459|0.239|0.044|
|18|11.5|450|541.459|0.273|0.050|
|18|20|450|541.459|0.466|0.086|

<!-- R2 rank-relative end:top1 -->
#### SF · top-m 集合多样性（A 部分主要观察单元：64 组、p = 5%；只用 m ≥ 2 的窗口）

|对象|窗口数|recording 数|top-m 中不重复 agent 数的均值|等概率取 m 个的精确期望的均值|差（观察 − 期望）|
|---|---:|---:|---|---|---|
|换出 agent|459|58|5.903 [5.245, 6.556]|10.046 [9.030, 10.990]|-4.144 [-4.824, -3.470]，整体低于 0|
|换入 agent|459|58|7.694 [6.328, 9.116]|12.855 [10.342, 15.400]|-5.162 [-6.593, -3.797]，整体低于 0|

#### SF · 摘要（逐项列出整条曲线）

- Top-1 ADE，主口径 ρ(δ)，δ 由小到大：2.4 cm：0.0180 [0.0102, 0.0298]，整体低于 1；5 cm：0.0384 [0.0211, 0.0650]，整体低于 1；10 cm：0.0768 [0.0423, 0.1310]，整体低于 1；11.5 cm：0.0873 [0.0488, 0.1478]，整体低于 1；20 cm：0.1383 [0.0844, 0.2208]，整体低于 1。Σ S_w / Σ G1_w = 0.8970 [0.8778, 0.9184]，整体低于 1。
- Top-1 ADE，固定 M = 8（474 个窗口），δ 由小到大：2.4 cm：0.0091 [0.0060, 0.0140]，整体低于 1；5 cm：0.0193 [0.0124, 0.0303]，整体低于 1；10 cm：0.0388 [0.0249, 0.0612]，整体低于 1；11.5 cm：0.0443 [0.0287, 0.0694]，整体低于 1；20 cm：0.0730 [0.0505, 0.1068]，整体低于 1。
- Top-1 ADE，固定 M = 16（474 个窗口），δ 由小到大：2.4 cm：0.0118 [0.0073, 0.0187]，整体低于 1；5 cm：0.0249 [0.0150, 0.0406]，整体低于 1；10 cm：0.0501 [0.0301, 0.0818]，整体低于 1；11.5 cm：0.0571 [0.0347, 0.0926]，整体低于 1；20 cm：0.0928 [0.0610, 0.1407]，整体低于 1。
- Top-1 ADE，固定 M = 32（459 个窗口），δ 由小到大：2.4 cm：0.0162 [0.0087, 0.0277]，整体低于 1；5 cm：0.0345 [0.0180, 0.0605]，整体低于 1；10 cm：0.0693 [0.0362, 0.1224]，整体低于 1；11.5 cm：0.0788 [0.0416, 0.1379]，整体低于 1；20 cm：0.1247 [0.0728, 0.2050]，整体低于 1。
- Top-1 ADE，固定 M = 64（422 个窗口），δ 由小到大：2.4 cm：0.0130 [0.0097, 0.0172]，整体低于 1；5 cm：0.0266 [0.0202, 0.0351]，整体低于 1；10 cm：0.0526 [0.0404, 0.0683]，整体低于 1；11.5 cm：0.0603 [0.0467, 0.0780]，整体低于 1；20 cm：0.1025 [0.0810, 0.1296]，整体低于 1。
- Top-1 ADE，删除对照 ρ_rem = 0.9053 [0.7885, 1.0207]，包含 1。
- Top-1 ADE，换入增量 I 的有符号均值 = -3.346 [-7.505, 0.757]，包含 0 mm。
- 分层、M = 1 口径、名次表与多样性见上表，均只作描述。

### WF

窗口 459 个，recordings 58 个；自助法 B = 10000，百分位区间取 numpy.quantile(…, [0.025, 0.975], method='linear')。
收益类量一律为“之前的 J 减之后的 J”（正值表示 J 下降）。方括号为 95% 区间；比值后注明区间相对 1 的位置，有符号均值后注明区间相对 0 的位置。mm 列为窗口等权均值，相对值列为同一组窗口上该量之和除以 J_1(S0) 之和。

#### WF · Top-1 ADE

基线 J_1(S0) 的窗口均值：1066.593 [952.189, 1192.672] mm。

**(a) 主口径 ρ(δ)**

|δ|分子 Σ E_{M_w}(D_pert) 的窗口均值 (mm)|分子相对值 (%)|ρ(δ)|
|---|---|---|---|
|2.4 cm|1.029 [0.841, 1.249]|0.096 [0.080, 0.116]|0.0072 [0.0054, 0.0092]，整体低于 1|
|5 cm|2.155 [1.761, 2.617]|0.202 [0.167, 0.244]|0.0150 [0.0113, 0.0193]，整体低于 1|
|10 cm|4.348 [3.544, 5.307]|0.408 [0.333, 0.495]|0.0302 [0.0228, 0.0390]，整体低于 1|
|11.5 cm|9.034 [4.154, 18.675]|0.847 [0.393, 1.744]|0.0628 [0.0280, 0.1301]，整体低于 1|
|20 cm|12.655 [7.103, 22.701]|1.187 [0.674, 2.117]|0.0880 [0.0482, 0.1579]，整体低于 1|

分母 S_w = E_{M_w}(D_w) 的窗口均值：143.745 [114.980, 180.112] mm（相对值 13.477 [10.733, 16.751] %）。G1_w 的窗口均值：157.423 [127.648, 194.304] mm（相对值 14.759 [11.890, 18.070] %）。Σ S_w / Σ G1_w = 0.9131 [0.8903, 0.9342]，整体低于 1。

**(b) 固定 M（只用 n_w ≥ M 的窗口）**

|M|窗口数|δ|分子 (mm)|分子相对值 (%)|分母 (mm)|分母相对值 (%)|比值|
|---|---:|---|---|---|---|---|---|
|8|459|2.4 cm|0.358 [0.299, 0.427]|0.034 [0.028, 0.040]|89.632 [65.811, 123.021]|8.404 [6.089, 11.425]|0.0040 [0.0028, 0.0056]，整体低于 1|
|8|459|5 cm|0.748 [0.625, 0.894]|0.070 [0.059, 0.083]|89.632 [65.811, 123.021]|8.404 [6.089, 11.425]|0.0084 [0.0058, 0.0118]，整体低于 1|
|8|459|10 cm|1.507 [1.258, 1.805]|0.141 [0.119, 0.168]|89.632 [65.811, 123.021]|8.404 [6.089, 11.425]|0.0168 [0.0116, 0.0238]，整体低于 1|
|8|459|11.5 cm|2.239 [1.476, 3.564]|0.210 [0.139, 0.330]|89.632 [65.811, 123.021]|8.404 [6.089, 11.425]|0.0250 [0.0145, 0.0435]，整体低于 1|
|8|459|20 cm|3.972 [2.561, 6.432]|0.372 [0.242, 0.597]|89.632 [65.811, 123.021]|8.404 [6.089, 11.425]|0.0443 [0.0253, 0.0784]，整体低于 1|
|16|459|2.4 cm|0.559 [0.463, 0.673]|0.052 [0.044, 0.063]|111.890 [86.144, 146.504]|10.490 [8.022, 13.617]|0.0050 [0.0036, 0.0067]，整体低于 1|
|16|459|5 cm|1.170 [0.968, 1.410]|0.110 [0.092, 0.131]|111.890 [86.144, 146.504]|10.490 [8.022, 13.617]|0.0105 [0.0075, 0.0141]，整体低于 1|
|16|459|10 cm|2.360 [1.949, 2.853]|0.221 [0.184, 0.266]|111.890 [86.144, 146.504]|10.490 [8.022, 13.617]|0.0211 [0.0152, 0.0284]，整体低于 1|
|16|459|11.5 cm|3.724 [2.286, 6.293]|0.349 [0.216, 0.585]|111.890 [86.144, 146.504]|10.490 [8.022, 13.617]|0.0333 [0.0189, 0.0582]，整体低于 1|
|16|459|20 cm|6.499 [3.960, 11.001]|0.609 [0.375, 1.023]|111.890 [86.144, 146.504]|10.490 [8.022, 13.617]|0.0581 [0.0329, 0.1020]，整体低于 1|
|32|439|2.4 cm|0.809 [0.660, 0.985]|0.079 [0.065, 0.095]|124.705 [99.127, 160.428]|12.170 [9.761, 15.314]|0.0065 [0.0048, 0.0083]，整体低于 1|
|32|439|5 cm|1.694 [1.381, 2.068]|0.165 [0.137, 0.199]|124.705 [99.127, 160.428]|12.170 [9.761, 15.314]|0.0136 [0.0101, 0.0174]，整体低于 1|
|32|439|10 cm|3.422 [2.781, 4.200]|0.334 [0.275, 0.405]|124.705 [99.127, 160.428]|12.170 [9.761, 15.314]|0.0274 [0.0204, 0.0353]，整体低于 1|
|32|439|11.5 cm|6.049 [3.263, 11.281]|0.590 [0.323, 1.091]|124.705 [99.127, 160.428]|12.170 [9.761, 15.314]|0.0485 [0.0251, 0.0908]，整体低于 1|
|32|439|20 cm|10.008 [5.613, 18.002]|0.977 [0.555, 1.739]|124.705 [99.127, 160.428]|12.170 [9.761, 15.314]|0.0803 [0.0434, 0.1448]，整体低于 1|
|64|408|2.4 cm|1.043 [0.838, 1.284]|0.105 [0.085, 0.127]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0075 [0.0056, 0.0096]，整体低于 1|
|64|408|5 cm|2.189 [1.762, 2.696]|0.220 [0.179, 0.266]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0157 [0.0117, 0.0201]，整体低于 1|
|64|408|10 cm|4.442 [3.562, 5.504]|0.445 [0.361, 0.544]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0318 [0.0237, 0.0410]，整体低于 1|
|64|408|11.5 cm|9.654 [4.195, 20.728]|0.968 [0.427, 2.066]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0691 [0.0294, 0.1476]，整体低于 1|
|64|408|20 cm|13.386 [7.182, 24.824]|1.342 [0.731, 2.480]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0958 [0.0506, 0.1771]，整体低于 1|

**(c) 主口径按 M_w 分层**

|M_w 层|窗口数|recording 数|δ|分子 (mm)|分子相对值 (%)|分母 (mm)|分母相对值 (%)|ρ(δ)|
|---|---:|---:|---|---|---|---|---|---|
|1-15|0|0|2.4 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|5 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|10 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|11.5 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|20 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|16-31|20|16|2.4 cm|0.569 [0.269, 0.950]|0.029 [0.014, 0.052]|270.093 [45.393, 728.428]|13.594 [2.817, 34.285]|0.0021 [0.0006, 0.0150]，整体低于 1|
|16-31|20|16|5 cm|1.252 [0.600, 2.135]|0.063 [0.030, 0.116]|270.093 [45.393, 728.428]|13.594 [2.817, 34.285]|0.0046 [0.0013, 0.0340]，整体低于 1|
|16-31|20|16|10 cm|2.490 [1.184, 4.321]|0.125 [0.060, 0.231]|270.093 [45.393, 728.428]|13.594 [2.817, 34.285]|0.0092 [0.0025, 0.0684]，整体低于 1|
|16-31|20|16|11.5 cm|2.825 [1.337, 4.916]|0.142 [0.067, 0.263]|270.093 [45.393, 728.428]|13.594 [2.817, 34.285]|0.0105 [0.0028, 0.0775]，整体低于 1|
|16-31|20|16|20 cm|5.056 [2.538, 7.972]|0.254 [0.142, 0.410]|270.093 [45.393, 728.428]|13.594 [2.817, 34.285]|0.0187 [0.0054, 0.1219]，整体低于 1|
|32-47|17|13|2.4 cm|0.786 [0.460, 1.209]|0.055 [0.035, 0.085]|90.823 [53.647, 146.840]|6.330 [3.898, 10.054]|0.0087 [0.0045, 0.0165]，整体低于 1|
|32-47|17|13|5 cm|1.586 [0.953, 2.392]|0.111 [0.072, 0.168]|90.823 [53.647, 146.840]|6.330 [3.898, 10.054]|0.0175 [0.0095, 0.0326]，整体低于 1|
|32-47|17|13|10 cm|2.969 [1.881, 4.303]|0.207 [0.143, 0.300]|90.823 [53.647, 146.840]|6.330 [3.898, 10.054]|0.0327 [0.0192, 0.0584]，整体低于 1|
|32-47|17|13|11.5 cm|3.330 [2.138, 4.758]|0.232 [0.163, 0.333]|90.823 [53.647, 146.840]|6.330 [3.898, 10.054]|0.0367 [0.0220, 0.0642]，整体低于 1|
|32-47|17|13|20 cm|4.966 [3.189, 7.089]|0.346 [0.232, 0.490]|90.823 [53.647, 146.840]|6.330 [3.898, 10.054]|0.0547 [0.0360, 0.0886]，整体低于 1|
|48-63|14|12|2.4 cm|1.564 [0.932, 2.395]|0.118 [0.063, 0.216]|146.461 [73.496, 249.461]|11.019 [4.538, 22.417]|0.0107 [0.0068, 0.0214]，整体低于 1|
|48-63|14|12|5 cm|3.126 [1.904, 4.742]|0.235 [0.130, 0.421]|146.461 [73.496, 249.461]|11.019 [4.538, 22.417]|0.0213 [0.0141, 0.0410]，整体低于 1|
|48-63|14|12|10 cm|5.928 [3.597, 9.017]|0.446 [0.250, 0.775]|146.461 [73.496, 249.461]|11.019 [4.538, 22.417]|0.0405 [0.0280, 0.0753]，整体低于 1|
|48-63|14|12|11.5 cm|6.757 [4.073, 10.352]|0.508 [0.286, 0.882]|146.461 [73.496, 249.461]|11.019 [4.538, 22.417]|0.0461 [0.0323, 0.0849]，整体低于 1|
|48-63|14|12|20 cm|11.559 [6.723, 18.227]|0.870 [0.482, 1.521]|146.461 [73.496, 249.461]|11.019 [4.538, 22.417]|0.0789 [0.0580, 0.1372]，整体低于 1|
|64|408|55|2.4 cm|1.043 [0.838, 1.284]|0.105 [0.085, 0.127]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0075 [0.0056, 0.0096]，整体低于 1|
|64|408|55|5 cm|2.189 [1.762, 2.696]|0.220 [0.179, 0.266]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0157 [0.0117, 0.0201]，整体低于 1|
|64|408|55|10 cm|4.442 [3.562, 5.504]|0.445 [0.361, 0.544]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0318 [0.0237, 0.0410]，整体低于 1|
|64|408|55|11.5 cm|9.654 [4.195, 20.728]|0.968 [0.427, 2.066]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0691 [0.0294, 0.1476]，整体低于 1|
|64|408|55|20 cm|13.386 [7.182, 24.824]|1.342 [0.731, 2.480]|139.663 [110.409, 179.256]|14.006 [11.262, 17.587]|0.0958 [0.0506, 0.1771]，整体低于 1|

**(d) 删除对照 ρ_rem（m_w = min(k_w, n_w) = k_w）**

分子 Σ E_{m_w}(D_rem) 的窗口均值：105.537 [75.762, 144.134] mm（相对值 9.895 [7.253, 13.103] %）；分母 Σ E_{m_w}(D_w) 的窗口均值：117.331 [91.113, 152.196] mm（相对值 11.001 [8.497, 14.144] %）；ρ_rem = 0.8995 [0.7676, 1.0396]，包含 1。

**(e) M = 1 口径（先在窗口内平均，再按窗口等权平均；只作与文献可比的参照）**

|对象|有符号均值 (mm)|有符号均值相对值 (%)|Abs(Δ) (mm)|%Abs(Δ) (%)|
|---|---|---|---|---|
|平移 δ = 2.4 cm|0.002 [-0.003, 0.006]，包含 0|0.000 [-0.000, 0.001]，包含 0|0.127 [0.109, 0.148]|0.012 [0.010, 0.014]|
|平移 δ = 5 cm|0.005 [-0.004, 0.015]，包含 0|0.000 [-0.000, 0.001]，包含 0|0.264 [0.226, 0.308]|0.025 [0.021, 0.028]|
|平移 δ = 10 cm|0.013 [-0.008, 0.035]，包含 0|0.001 [-0.001, 0.003]，包含 0|0.528 [0.452, 0.615]|0.049 [0.043, 0.057]|
|平移 δ = 11.5 cm|0.079 [-0.005, 0.228]，包含 0|0.007 [-0.001, 0.021]，包含 0|0.670 [0.528, 0.869]|0.063 [0.050, 0.080]|
|平移 δ = 20 cm|0.151 [-0.017, 0.446]，包含 0|0.014 [-0.002, 0.042]，包含 0|1.188 [0.925, 1.566]|0.111 [0.088, 0.146]|
|删除 D_rem|9.869 [0.719, 23.761]，整体高于 0|0.925 [0.068, 2.233]，整体高于 0|27.336 [17.942, 40.998]|2.563 [1.680, 3.870]|
|swap D（机会参照）|4.866 [-10.734, 26.838]，包含 0|0.456 [-1.011, 2.509]，包含 0|58.447 [43.224, 78.599]|5.480 [3.961, 7.493]|
|换入增量 I(o,i)|-5.004 [-16.414, 8.471]，包含 0|-0.469 [-1.547, 0.773]，包含 0|48.153 [37.307, 61.148]|4.515 [3.434, 5.775]|

**(j) 按原生名次的描述表（只列点估计与计数；格内全部事件等权合并，不做检验）**

swap 的平均 D（mm）：行 = 换出名次，列 = 换入候选相对位置十分位（第 1 档离 ego 最近）。

|换出名次|第1档|第2档|第3档|第4档|第5档|第6档|第7档|第8档|第9档|第10档|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|-0.162|-5.648|-4.350|16.877|15.789|1.076|-3.457|-9.549|-9.963|-31.633|-2.533|
|2|2.809|-1.676|-2.294|19.024|22.438|3.649|-1.555|-11.777|-5.495|-35.889|-0.356|
|3|5.064|0.907|0.414|21.173|25.736|8.286|1.780|-5.053|-0.992|-30.918|3.301|
|4|-0.044|-5.090|-4.315|18.372|20.581|0.535|-0.059|-11.816|-7.104|-37.006|-1.919|
|5|6.784|-3.381|0.258|20.058|19.367|-0.421|-3.824|-7.128|-11.515|-39.734|-1.091|
|6|5.814|-1.722|0.244|19.482|18.444|5.477|-2.124|-10.828|-5.389|-35.182|0.245|
|7|9.495|0.761|2.749|22.893|23.300|5.079|3.075|-7.135|-1.405|-29.465|3.677|
|8|3.477|-4.874|-2.374|19.058|17.220|0.716|-7.936|-16.601|-23.118|-42.628|-4.838|
|9|5.361|-2.832|-0.355|20.710|19.836|-0.242|-8.161|-13.768|-18.358|-40.923|-3.031|
|10|5.616|-2.013|0.165|19.832|20.262|5.611|-1.619|-7.443|-5.104|-33.471|0.938|
|11|3.826|-8.009|-4.681|19.921|14.626|-2.151|-5.065|-10.806|-12.383|-40.762|-3.696|
|12|19.454|15.280|8.878|21.996|26.723|9.005|4.320|3.334|-2.641|-17.970|9.495|
|13|4.178|-1.134|-1.696|19.807|18.174|-2.392|-8.954|-11.931|-20.507|-36.450|-3.404|
|14|6.329|-1.603|-1.038|21.350|17.674|3.159|-3.554|-10.474|-12.403|-41.518|-1.271|
|15|6.506|0.287|0.779|22.437|21.134|4.014|-6.807|-8.620|-17.986|-33.111|-0.448|
|16|6.696|-0.136|-1.228|18.899|16.955|2.706|-9.062|-15.359|-22.148|-43.835|-3.675|
|17|18.477|11.916|-0.260|20.864|25.050|5.795|-0.691|-6.836|-4.073|-36.440|4.443|
|18|7.314|-3.358|-1.967|18.754|20.698|3.857|-6.998|-15.139|-21.235|-44.136|-3.228|
|19|5.862|-3.143|-1.164|21.439|20.863|1.249|-6.634|-9.455|-17.806|-33.280|-1.537|
|合计|6.466|-0.814|-0.644|20.155|20.256|2.895|-3.543|-9.810|-11.559|-36.019|-0.470|

swap 的 P(D > 0)：

|换出名次|第1档|第2档|第3档|第4档|第5档|第6档|第7档|第8档|第9档|第10档|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|53.7%|54.2%|57.0%|54.9%|53.6%|53.9%|55.0%|49.0%|45.6%|43.7%|52.3%|
|2|52.0%|51.3%|53.2%|52.8%|54.4%|50.3%|51.2%|48.0%|43.4%|43.0%|50.1%|
|3|53.4%|54.3%|56.2%|54.3%|55.5%|52.8%|53.9%|50.9%|46.4%|44.3%|52.4%|
|4|49.6%|47.7%|52.0%|47.5%|49.6%|48.5%|48.6%|46.4%|42.3%|40.8%|47.5%|
|5|52.1%|49.5%|53.5%|50.1%|54.5%|50.7%|51.5%|48.3%|44.5%|40.8%|49.8%|
|6|50.8%|49.1%|52.6%|51.5%|52.0%|51.4%|48.5%|47.2%|43.5%|39.4%|48.9%|
|7|52.7%|49.7%|53.9%|50.7%|51.9%|50.5%|50.6%|49.0%|44.3%|39.9%|49.6%|
|8|51.7%|48.7%|52.1%|51.7%|52.5%|51.6%|50.5%|47.8%|44.1%|40.2%|49.4%|
|9|50.7%|50.6%|50.5%|50.9%|51.5%|50.9%|49.9%|47.8%|44.2%|42.0%|49.1%|
|10|49.7%|49.7%|52.3%|50.1%|51.5%|49.2%|48.7%|47.5%|43.0%|40.5%|48.4%|
|11|50.2%|48.2%|51.2%|49.4%|53.0%|49.9%|50.2%|49.4%|45.0%|41.4%|49.0%|
|12|49.5%|50.0%|52.4%|49.4%|53.4%|49.3%|47.7%|46.1%|42.9%|42.4%|48.4%|
|13|48.2%|47.0%|46.9%|47.2%|48.7%|46.2%|45.7%|45.0%|40.6%|38.2%|45.6%|
|14|49.9%|50.1%|51.0%|50.0%|52.5%|48.4%|47.4%|44.8%|41.5%|39.7%|47.7%|
|15|51.3%|50.3%|49.7%|52.7%|51.9%|48.6%|50.4%|47.3%|44.2%|42.2%|49.0%|
|16|48.0%|46.2%|49.5%|45.6%|49.9%|46.7%|46.8%|45.5%|41.1%|38.4%|46.0%|
|17|47.8%|46.2%|47.9%|46.9%|48.7%|46.6%|46.5%|43.6%|41.1%|38.2%|45.6%|
|18|50.3%|47.7%|51.0%|48.5%|50.4%|49.1%|48.4%|46.3%|41.2%|39.4%|47.5%|
|19|48.0%|47.0%|49.1%|49.1%|49.8%|47.9%|48.6%|46.0%|42.1%|40.8%|47.0%|
|合计|50.5%|49.4%|51.7%|50.2%|51.9%|49.6%|49.5%|47.2%|43.2%|40.8%|48.6%|

swap 的计数（swap 数 / 窗口数）：

|换出名次|第1档|第2档|第3档|第4档|第5档|第6档|第7档|第8档|第9档|第10档|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|2|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|3|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|4|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|5|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|6|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|7|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|8|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|9|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|10|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|11|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|12|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|13|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|14|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|15|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|16|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|17|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|18|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|19|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|合计|21356 / 459|16682 / 372|17404 / 382|16758 / 365|15751 / 349|18506 / 404|17708 / 386|16454 / 361|17632 / 393|13224 / 292|171475 / 459|

删除：按被删 agent 的名次。

|名次|删除次数（= 窗口数）|平均 D_rem (mm)|P(D_rem > 0)|
|---:|---:|---:|---:|
|1|459|-3.269|62.5%|
|2|459|5.228|61.0%|
|3|459|15.011|64.3%|
|4|459|-2.660|56.4%|
|5|459|14.022|63.4%|
|6|459|11.040|63.0%|
|7|459|15.156|63.4%|
|8|459|9.957|64.5%|
|9|459|10.905|66.9%|
|10|459|14.367|60.6%|
|11|459|7.589|61.9%|
|12|459|10.958|59.9%|
|13|459|-0.137|62.3%|
|14|459|14.511|59.5%|
|15|459|6.541|65.6%|
|16|459|12.954|61.2%|
|17|459|18.932|63.2%|
|18|459|11.324|60.8%|
|19|459|15.086|60.1%|

平移的 Abs(Δ)（mm）：按被平移 agent 的名次与 δ；括号内为抽样次数 / 窗口数。

|名次|δ = 2.4 cm|δ = 5 cm|δ = 10 cm|δ = 11.5 cm|δ = 20 cm|
|---:|---:|---:|---:|---:|---:|
|1|0.160（1490 / 437）|0.331（1490 / 437）|0.664（1490 / 437）|0.764（1490 / 437）|1.338（1490 / 437）|
|2|0.187（1431 / 432）|0.390（1431 / 432）|0.789（1431 / 432）|2.211（1431 / 432）|4.214（1431 / 432）|
|3|0.219（1437 / 437）|0.454（1437 / 437）|0.889（1437 / 437）|1.018（1437 / 437）|1.722（1437 / 437）|
|4|0.147（1417 / 436）|0.307（1417 / 436）|0.620（1417 / 436）|0.717（1417 / 436）|1.298（1417 / 436）|
|5|0.178（1443 / 436）|0.371（1443 / 436）|0.747（1443 / 436）|0.862（1443 / 436）|1.528（1443 / 436）|
|6|0.145（1460 / 429）|0.304（1460 / 429）|0.616（1460 / 429）|0.711（1460 / 429）|1.274（1460 / 429）|
|7|0.129（1432 / 426）|0.264（1432 / 426）|0.515（1432 / 426）|0.590（1432 / 426）|1.007（1432 / 426）|
|8|0.109（1487 / 438）|0.226（1487 / 438）|0.449（1487 / 438）|0.516（1487 / 438）|0.881（1487 / 438）|
|9|0.106（1472 / 437）|0.220（1472 / 437）|0.437（1472 / 437）|0.502（1472 / 437）|0.864（1472 / 437）|
|10|0.125（1578 / 444）|0.261（1578 / 444）|0.528（1578 / 444）|0.608（1578 / 444）|1.103（1578 / 444）|
|11|0.105（1459 / 443）|0.217（1459 / 443）|0.436（1459 / 443）|0.500（1459 / 443）|0.865（1459 / 443）|
|12|0.107（1423 / 434）|0.225（1423 / 434）|0.466（1423 / 434）|0.530（1423 / 434）|0.909（1423 / 434）|
|13|0.150（1484 / 441）|0.305（1484 / 441）|0.602（1484 / 441）|0.688（1484 / 441）|1.153（1484 / 441）|
|14|0.075（1482 / 436）|0.156（1482 / 436）|0.316（1482 / 436）|0.364（1482 / 436）|0.672（1482 / 436）|
|15|0.090（1539 / 437）|0.188（1539 / 437）|0.372（1539 / 437）|0.427（1539 / 437）|0.735（1539 / 437）|
|16|0.086（1457 / 433）|0.180（1457 / 433）|0.363（1457 / 433）|0.418（1457 / 433）|0.725（1457 / 433）|
|17|0.088（1498 / 436）|0.184（1498 / 436）|0.370（1498 / 436）|0.426（1498 / 436）|0.746（1498 / 436）|
|18|0.094（1465 / 435）|0.194（1465 / 435）|0.387（1465 / 435）|0.447（1465 / 435）|0.796（1465 / 435）|
|19|0.097（1482 / 435）|0.203（1482 / 435）|0.407（1482 / 435）|0.469（1482 / 435）|0.816（1482 / 435）|

<!-- R2 rank-relative begin:top1 -->

**补充：名次描述表的相对值（获准量纲修复）**

每格原均值保留格内事件等权口径；相对值 = 该均值 ÷ 该格覆盖的不同窗口的 J_1(S0) 均值（窗口等权）。分母与窗口数逐格列出；WF 各指标使用自己的基线。P(D > 0) 与计数不换算。以下只列点估计与计数。

swap：

|换出名次|换入候选十分位|窗口数|分母基线均值 (mm)|平均 D (mm)|相对值 (%)|
|---|---|---:|---:|---:|---:|
|1|1|459|1066.593|-0.162|-0.015|
|1|2|372|974.018|-5.648|-0.580|
|1|3|382|974.352|-4.350|-0.446|
|1|4|365|972.255|16.877|1.736|
|1|5|349|957.542|15.789|1.649|
|1|6|404|1005.271|1.076|0.107|
|1|7|386|984.365|-3.457|-0.351|
|1|8|361|961.525|-9.549|-0.993|
|1|9|393|985.818|-9.963|-1.011|
|1|10|292|916.151|-31.633|-3.453|
|1|all|459|1066.593|-2.533|-0.237|
|2|1|459|1066.593|2.809|0.263|
|2|2|372|974.018|-1.676|-0.172|
|2|3|382|974.352|-2.294|-0.235|
|2|4|365|972.255|19.024|1.957|
|2|5|349|957.542|22.438|2.343|
|2|6|404|1005.271|3.649|0.363|
|2|7|386|984.365|-1.555|-0.158|
|2|8|361|961.525|-11.777|-1.225|
|2|9|393|985.818|-5.495|-0.557|
|2|10|292|916.151|-35.889|-3.917|
|2|all|459|1066.593|-0.356|-0.033|
|3|1|459|1066.593|5.064|0.475|
|3|2|372|974.018|0.907|0.093|
|3|3|382|974.352|0.414|0.042|
|3|4|365|972.255|21.173|2.178|
|3|5|349|957.542|25.736|2.688|
|3|6|404|1005.271|8.286|0.824|
|3|7|386|984.365|1.780|0.181|
|3|8|361|961.525|-5.053|-0.526|
|3|9|393|985.818|-0.992|-0.101|
|3|10|292|916.151|-30.918|-3.375|
|3|all|459|1066.593|3.301|0.309|
|4|1|459|1066.593|-0.044|-0.004|
|4|2|372|974.018|-5.090|-0.523|
|4|3|382|974.352|-4.315|-0.443|
|4|4|365|972.255|18.372|1.890|
|4|5|349|957.542|20.581|2.149|
|4|6|404|1005.271|0.535|0.053|
|4|7|386|984.365|-0.059|-0.006|
|4|8|361|961.525|-11.816|-1.229|
|4|9|393|985.818|-7.104|-0.721|
|4|10|292|916.151|-37.006|-4.039|
|4|all|459|1066.593|-1.919|-0.180|
|5|1|459|1066.593|6.784|0.636|
|5|2|372|974.018|-3.381|-0.347|
|5|3|382|974.352|0.258|0.026|
|5|4|365|972.255|20.058|2.063|
|5|5|349|957.542|19.367|2.023|
|5|6|404|1005.271|-0.421|-0.042|
|5|7|386|984.365|-3.824|-0.388|
|5|8|361|961.525|-7.128|-0.741|
|5|9|393|985.818|-11.515|-1.168|
|5|10|292|916.151|-39.734|-4.337|
|5|all|459|1066.593|-1.091|-0.102|
|6|1|459|1066.593|5.814|0.545|
|6|2|372|974.018|-1.722|-0.177|
|6|3|382|974.352|0.244|0.025|
|6|4|365|972.255|19.482|2.004|
|6|5|349|957.542|18.444|1.926|
|6|6|404|1005.271|5.477|0.545|
|6|7|386|984.365|-2.124|-0.216|
|6|8|361|961.525|-10.828|-1.126|
|6|9|393|985.818|-5.389|-0.547|
|6|10|292|916.151|-35.182|-3.840|
|6|all|459|1066.593|0.245|0.023|
|7|1|459|1066.593|9.495|0.890|
|7|2|372|974.018|0.761|0.078|
|7|3|382|974.352|2.749|0.282|
|7|4|365|972.255|22.893|2.355|
|7|5|349|957.542|23.300|2.433|
|7|6|404|1005.271|5.079|0.505|
|7|7|386|984.365|3.075|0.312|
|7|8|361|961.525|-7.135|-0.742|
|7|9|393|985.818|-1.405|-0.143|
|7|10|292|916.151|-29.465|-3.216|
|7|all|459|1066.593|3.677|0.345|
|8|1|459|1066.593|3.477|0.326|
|8|2|372|974.018|-4.874|-0.500|
|8|3|382|974.352|-2.374|-0.244|
|8|4|365|972.255|19.058|1.960|
|8|5|349|957.542|17.220|1.798|
|8|6|404|1005.271|0.716|0.071|
|8|7|386|984.365|-7.936|-0.806|
|8|8|361|961.525|-16.601|-1.727|
|8|9|393|985.818|-23.118|-2.345|
|8|10|292|916.151|-42.628|-4.653|
|8|all|459|1066.593|-4.838|-0.454|
|9|1|459|1066.593|5.361|0.503|
|9|2|372|974.018|-2.832|-0.291|
|9|3|382|974.352|-0.355|-0.036|
|9|4|365|972.255|20.710|2.130|
|9|5|349|957.542|19.836|2.072|
|9|6|404|1005.271|-0.242|-0.024|
|9|7|386|984.365|-8.161|-0.829|
|9|8|361|961.525|-13.768|-1.432|
|9|9|393|985.818|-18.358|-1.862|
|9|10|292|916.151|-40.923|-4.467|
|9|all|459|1066.593|-3.031|-0.284|
|10|1|459|1066.593|5.616|0.527|
|10|2|372|974.018|-2.013|-0.207|
|10|3|382|974.352|0.165|0.017|
|10|4|365|972.255|19.832|2.040|
|10|5|349|957.542|20.262|2.116|
|10|6|404|1005.271|5.611|0.558|
|10|7|386|984.365|-1.619|-0.165|
|10|8|361|961.525|-7.443|-0.774|
|10|9|393|985.818|-5.104|-0.518|
|10|10|292|916.151|-33.471|-3.653|
|10|all|459|1066.593|0.938|0.088|
|11|1|459|1066.593|3.826|0.359|
|11|2|372|974.018|-8.009|-0.822|
|11|3|382|974.352|-4.681|-0.480|
|11|4|365|972.255|19.921|2.049|
|11|5|349|957.542|14.626|1.527|
|11|6|404|1005.271|-2.151|-0.214|
|11|7|386|984.365|-5.065|-0.515|
|11|8|361|961.525|-10.806|-1.124|
|11|9|393|985.818|-12.383|-1.256|
|11|10|292|916.151|-40.762|-4.449|
|11|all|459|1066.593|-3.696|-0.347|
|12|1|459|1066.593|19.454|1.824|
|12|2|372|974.018|15.280|1.569|
|12|3|382|974.352|8.878|0.911|
|12|4|365|972.255|21.996|2.262|
|12|5|349|957.542|26.723|2.791|
|12|6|404|1005.271|9.005|0.896|
|12|7|386|984.365|4.320|0.439|
|12|8|361|961.525|3.334|0.347|
|12|9|393|985.818|-2.641|-0.268|
|12|10|292|916.151|-17.970|-1.961|
|12|all|459|1066.593|9.495|0.890|
|13|1|459|1066.593|4.178|0.392|
|13|2|372|974.018|-1.134|-0.116|
|13|3|382|974.352|-1.696|-0.174|
|13|4|365|972.255|19.807|2.037|
|13|5|349|957.542|18.174|1.898|
|13|6|404|1005.271|-2.392|-0.238|
|13|7|386|984.365|-8.954|-0.910|
|13|8|361|961.525|-11.931|-1.241|
|13|9|393|985.818|-20.507|-2.080|
|13|10|292|916.151|-36.450|-3.979|
|13|all|459|1066.593|-3.404|-0.319|
|14|1|459|1066.593|6.329|0.593|
|14|2|372|974.018|-1.603|-0.165|
|14|3|382|974.352|-1.038|-0.106|
|14|4|365|972.255|21.350|2.196|
|14|5|349|957.542|17.674|1.846|
|14|6|404|1005.271|3.159|0.314|
|14|7|386|984.365|-3.554|-0.361|
|14|8|361|961.525|-10.474|-1.089|
|14|9|393|985.818|-12.403|-1.258|
|14|10|292|916.151|-41.518|-4.532|
|14|all|459|1066.593|-1.271|-0.119|
|15|1|459|1066.593|6.506|0.610|
|15|2|372|974.018|0.287|0.030|
|15|3|382|974.352|0.779|0.080|
|15|4|365|972.255|22.437|2.308|
|15|5|349|957.542|21.134|2.207|
|15|6|404|1005.271|4.014|0.399|
|15|7|386|984.365|-6.807|-0.691|
|15|8|361|961.525|-8.620|-0.896|
|15|9|393|985.818|-17.986|-1.825|
|15|10|292|916.151|-33.111|-3.614|
|15|all|459|1066.593|-0.448|-0.042|
|16|1|459|1066.593|6.696|0.628|
|16|2|372|974.018|-0.136|-0.014|
|16|3|382|974.352|-1.228|-0.126|
|16|4|365|972.255|18.899|1.944|
|16|5|349|957.542|16.955|1.771|
|16|6|404|1005.271|2.706|0.269|
|16|7|386|984.365|-9.062|-0.921|
|16|8|361|961.525|-15.359|-1.597|
|16|9|393|985.818|-22.148|-2.247|
|16|10|292|916.151|-43.835|-4.785|
|16|all|459|1066.593|-3.675|-0.345|
|17|1|459|1066.593|18.477|1.732|
|17|2|372|974.018|11.916|1.223|
|17|3|382|974.352|-0.260|-0.027|
|17|4|365|972.255|20.864|2.146|
|17|5|349|957.542|25.050|2.616|
|17|6|404|1005.271|5.795|0.576|
|17|7|386|984.365|-0.691|-0.070|
|17|8|361|961.525|-6.836|-0.711|
|17|9|393|985.818|-4.073|-0.413|
|17|10|292|916.151|-36.440|-3.977|
|17|all|459|1066.593|4.443|0.417|
|18|1|459|1066.593|7.314|0.686|
|18|2|372|974.018|-3.358|-0.345|
|18|3|382|974.352|-1.967|-0.202|
|18|4|365|972.255|18.754|1.929|
|18|5|349|957.542|20.698|2.162|
|18|6|404|1005.271|3.857|0.384|
|18|7|386|984.365|-6.998|-0.711|
|18|8|361|961.525|-15.139|-1.574|
|18|9|393|985.818|-21.235|-2.154|
|18|10|292|916.151|-44.136|-4.818|
|18|all|459|1066.593|-3.228|-0.303|
|19|1|459|1066.593|5.862|0.550|
|19|2|372|974.018|-3.143|-0.323|
|19|3|382|974.352|-1.164|-0.119|
|19|4|365|972.255|21.439|2.205|
|19|5|349|957.542|20.863|2.179|
|19|6|404|1005.271|1.249|0.124|
|19|7|386|984.365|-6.634|-0.674|
|19|8|361|961.525|-9.455|-0.983|
|19|9|393|985.818|-17.806|-1.806|
|19|10|292|916.151|-33.280|-3.633|
|19|all|459|1066.593|-1.537|-0.144|
|all|1|459|1066.593|6.466|0.606|
|all|2|372|974.018|-0.814|-0.084|
|all|3|382|974.352|-0.644|-0.066|
|all|4|365|972.255|20.155|2.073|
|all|5|349|957.542|20.256|2.115|
|all|6|404|1005.271|2.895|0.288|
|all|7|386|984.365|-3.543|-0.360|
|all|8|361|961.525|-9.810|-1.020|
|all|9|393|985.818|-11.559|-1.173|
|all|10|292|916.151|-36.019|-3.932|
|all|all|459|1066.593|-0.470|-0.044|

删除：

|被删名次|窗口数|分母基线均值 (mm)|平均 D_rem (mm)|相对值 (%)|
|---:|---:|---:|---:|---:|
|1|459|1066.593|-3.269|-0.306|
|2|459|1066.593|5.228|0.490|
|3|459|1066.593|15.011|1.407|
|4|459|1066.593|-2.660|-0.249|
|5|459|1066.593|14.022|1.315|
|6|459|1066.593|11.040|1.035|
|7|459|1066.593|15.156|1.421|
|8|459|1066.593|9.957|0.934|
|9|459|1066.593|10.905|1.022|
|10|459|1066.593|14.367|1.347|
|11|459|1066.593|7.589|0.712|
|12|459|1066.593|10.958|1.027|
|13|459|1066.593|-0.137|-0.013|
|14|459|1066.593|14.511|1.361|
|15|459|1066.593|6.541|0.613|
|16|459|1066.593|12.954|1.215|
|17|459|1066.593|18.932|1.775|
|18|459|1066.593|11.324|1.062|
|19|459|1066.593|15.086|1.414|

平移：名次 × δ；同一名次各 δ 的窗口和分母相同，代码逐格断言。

|被平移名次|δ (cm)|窗口数|分母基线均值 (mm)|Abs(Δ) (mm)|相对值 (%)|
|---:|---:|---:|---:|---:|---:|
|1|2.4|437|1046.694|0.160|0.015|
|1|5|437|1046.694|0.331|0.032|
|1|10|437|1046.694|0.664|0.063|
|1|11.5|437|1046.694|0.764|0.073|
|1|20|437|1046.694|1.338|0.128|
|2|2.4|432|1016.964|0.187|0.018|
|2|5|432|1016.964|0.390|0.038|
|2|10|432|1016.964|0.789|0.078|
|2|11.5|432|1016.964|2.211|0.217|
|2|20|432|1016.964|4.214|0.414|
|3|2.4|437|1060.979|0.219|0.021|
|3|5|437|1060.979|0.454|0.043|
|3|10|437|1060.979|0.889|0.084|
|3|11.5|437|1060.979|1.018|0.096|
|3|20|437|1060.979|1.722|0.162|
|4|2.4|436|1047.213|0.147|0.014|
|4|5|436|1047.213|0.307|0.029|
|4|10|436|1047.213|0.620|0.059|
|4|11.5|436|1047.213|0.717|0.068|
|4|20|436|1047.213|1.298|0.124|
|5|2.4|436|1037.997|0.178|0.017|
|5|5|436|1037.997|0.371|0.036|
|5|10|436|1037.997|0.747|0.072|
|5|11.5|436|1037.997|0.862|0.083|
|5|20|436|1037.997|1.528|0.147|
|6|2.4|429|1058.657|0.145|0.014|
|6|5|429|1058.657|0.304|0.029|
|6|10|429|1058.657|0.616|0.058|
|6|11.5|429|1058.657|0.711|0.067|
|6|20|429|1058.657|1.274|0.120|
|7|2.4|426|1042.428|0.129|0.012|
|7|5|426|1042.428|0.264|0.025|
|7|10|426|1042.428|0.515|0.049|
|7|11.5|426|1042.428|0.590|0.057|
|7|20|426|1042.428|1.007|0.097|
|8|2.4|438|1038.262|0.109|0.011|
|8|5|438|1038.262|0.226|0.022|
|8|10|438|1038.262|0.449|0.043|
|8|11.5|438|1038.262|0.516|0.050|
|8|20|438|1038.262|0.881|0.085|
|9|2.4|437|1039.284|0.106|0.010|
|9|5|437|1039.284|0.220|0.021|
|9|10|437|1039.284|0.437|0.042|
|9|11.5|437|1039.284|0.502|0.048|
|9|20|437|1039.284|0.864|0.083|
|10|2.4|444|1065.060|0.125|0.012|
|10|5|444|1065.060|0.261|0.025|
|10|10|444|1065.060|0.528|0.050|
|10|11.5|444|1065.060|0.608|0.057|
|10|20|444|1065.060|1.103|0.104|
|11|2.4|443|1043.917|0.105|0.010|
|11|5|443|1043.917|0.217|0.021|
|11|10|443|1043.917|0.436|0.042|
|11|11.5|443|1043.917|0.500|0.048|
|11|20|443|1043.917|0.865|0.083|
|12|2.4|434|1053.022|0.107|0.010|
|12|5|434|1053.022|0.225|0.021|
|12|10|434|1053.022|0.466|0.044|
|12|11.5|434|1053.022|0.530|0.050|
|12|20|434|1053.022|0.909|0.086|
|13|2.4|441|1049.397|0.150|0.014|
|13|5|441|1049.397|0.305|0.029|
|13|10|441|1049.397|0.602|0.057|
|13|11.5|441|1049.397|0.688|0.066|
|13|20|441|1049.397|1.153|0.110|
|14|2.4|436|1047.659|0.075|0.007|
|14|5|436|1047.659|0.156|0.015|
|14|10|436|1047.659|0.316|0.030|
|14|11.5|436|1047.659|0.364|0.035|
|14|20|436|1047.659|0.672|0.064|
|15|2.4|437|1060.186|0.090|0.009|
|15|5|437|1060.186|0.188|0.018|
|15|10|437|1060.186|0.372|0.035|
|15|11.5|437|1060.186|0.427|0.040|
|15|20|437|1060.186|0.735|0.069|
|16|2.4|433|1049.141|0.086|0.008|
|16|5|433|1049.141|0.180|0.017|
|16|10|433|1049.141|0.363|0.035|
|16|11.5|433|1049.141|0.418|0.040|
|16|20|433|1049.141|0.725|0.069|
|17|2.4|436|1029.479|0.088|0.009|
|17|5|436|1029.479|0.184|0.018|
|17|10|436|1029.479|0.370|0.036|
|17|11.5|436|1029.479|0.426|0.041|
|17|20|436|1029.479|0.746|0.072|
|18|2.4|435|1076.198|0.094|0.009|
|18|5|435|1076.198|0.194|0.018|
|18|10|435|1076.198|0.387|0.036|
|18|11.5|435|1076.198|0.447|0.042|
|18|20|435|1076.198|0.796|0.074|
|19|2.4|435|1053.425|0.097|0.009|
|19|5|435|1053.425|0.203|0.019|
|19|10|435|1053.425|0.407|0.039|
|19|11.5|435|1053.425|0.469|0.045|
|19|20|435|1053.425|0.816|0.077|

<!-- R2 rank-relative end:top1 -->
#### WF · minADE@6

基线 J_1(S0) 的窗口均值：489.331 [439.124, 546.114] mm。

**(a) 主口径 ρ(δ)**

|δ|分子 Σ E_{M_w}(D_pert) 的窗口均值 (mm)|分子相对值 (%)|ρ(δ)|
|---|---|---|---|
|2.4 cm|0.773 [0.630, 0.940]|0.158 [0.127, 0.193]|0.0098 [0.0080, 0.0123]，整体低于 1|
|5 cm|1.598 [1.302, 1.944]|0.327 [0.262, 0.398]|0.0203 [0.0166, 0.0255]，整体低于 1|
|10 cm|3.198 [2.606, 3.893]|0.653 [0.524, 0.800]|0.0406 [0.0333, 0.0508]，整体低于 1|
|11.5 cm|3.689 [3.004, 4.498]|0.754 [0.603, 0.925]|0.0468 [0.0385, 0.0586]，整体低于 1|
|20 cm|6.320 [5.126, 7.767]|1.292 [1.029, 1.599]|0.0802 [0.0657, 0.1007]，整体低于 1|

分母 S_w = E_{M_w}(D_w) 的窗口均值：78.793 [65.717, 92.015] mm（相对值 16.102 [13.067, 19.227] %）。G1_w 的窗口均值：88.307 [72.928, 103.906] mm（相对值 18.046 [14.497, 21.640] %）。Σ S_w / Σ G1_w = 0.8923 [0.8674, 0.9185]，整体低于 1。

**(b) 固定 M（只用 n_w ≥ M 的窗口）**

|M|窗口数|δ|分子 (mm)|分子相对值 (%)|分母 (mm)|分母相对值 (%)|比值|
|---|---:|---|---|---|---|---|---|
|8|459|2.4 cm|0.270 [0.226, 0.321]|0.055 [0.045, 0.066]|48.577 [39.898, 57.553]|9.927 [7.885, 12.053]|0.0056 [0.0045, 0.0070]，整体低于 1|
|8|459|5 cm|0.563 [0.471, 0.671]|0.115 [0.094, 0.139]|48.577 [39.898, 57.553]|9.927 [7.885, 12.053]|0.0116 [0.0095, 0.0147]，整体低于 1|
|8|459|10 cm|1.134 [0.945, 1.357]|0.232 [0.190, 0.281]|48.577 [39.898, 57.553]|9.927 [7.885, 12.053]|0.0233 [0.0191, 0.0296]，整体低于 1|
|8|459|11.5 cm|1.308 [1.089, 1.569]|0.267 [0.218, 0.324]|48.577 [39.898, 57.553]|9.927 [7.885, 12.053]|0.0269 [0.0220, 0.0342]，整体低于 1|
|8|459|20 cm|2.270 [1.886, 2.729]|0.464 [0.377, 0.563]|48.577 [39.898, 57.553]|9.927 [7.885, 12.053]|0.0467 [0.0382, 0.0591]，整体低于 1|
|16|459|2.4 cm|0.422 [0.349, 0.507]|0.086 [0.070, 0.104]|61.733 [51.088, 72.641]|12.616 [10.129, 15.201]|0.0068 [0.0056, 0.0086]，整体低于 1|
|16|459|5 cm|0.879 [0.727, 1.057]|0.180 [0.146, 0.218]|61.733 [51.088, 72.641]|12.616 [10.129, 15.201]|0.0142 [0.0116, 0.0180]，整体低于 1|
|16|459|10 cm|1.767 [1.457, 2.135]|0.361 [0.293, 0.439]|61.733 [51.088, 72.641]|12.616 [10.129, 15.201]|0.0286 [0.0233, 0.0362]，整体低于 1|
|16|459|11.5 cm|2.037 [1.680, 2.460]|0.416 [0.338, 0.508]|61.733 [51.088, 72.641]|12.616 [10.129, 15.201]|0.0330 [0.0269, 0.0417]，整体低于 1|
|16|459|20 cm|3.524 [2.897, 4.281]|0.720 [0.582, 0.881]|61.733 [51.088, 72.641]|12.616 [10.129, 15.201]|0.0571 [0.0466, 0.0722]，整体低于 1|
|32|439|2.4 cm|0.602 [0.493, 0.730]|0.125 [0.101, 0.153]|73.338 [61.091, 85.884]|15.260 [12.421, 18.193]|0.0082 [0.0067, 0.0104]，整体低于 1|
|32|439|5 cm|1.247 [1.021, 1.513]|0.259 [0.209, 0.318]|73.338 [61.091, 85.884]|15.260 [12.421, 18.193]|0.0170 [0.0138, 0.0215]，整体低于 1|
|32|439|10 cm|2.504 [2.045, 3.050]|0.521 [0.419, 0.641]|73.338 [61.091, 85.884]|15.260 [12.421, 18.193]|0.0341 [0.0278, 0.0430]，整体低于 1|
|32|439|11.5 cm|2.889 [2.357, 3.526]|0.601 [0.483, 0.741]|73.338 [61.091, 85.884]|15.260 [12.421, 18.193]|0.0394 [0.0320, 0.0497]，整体低于 1|
|32|439|20 cm|4.980 [4.036, 6.131]|1.036 [0.828, 1.286]|73.338 [61.091, 85.884]|15.260 [12.421, 18.193]|0.0679 [0.0552, 0.0862]，整体低于 1|
|64|408|2.4 cm|0.766 [0.609, 0.953]|0.164 [0.127, 0.206]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0095 [0.0077, 0.0122]，整体低于 1|
|64|408|5 cm|1.586 [1.262, 1.977]|0.339 [0.264, 0.426]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0197 [0.0159, 0.0252]，整体低于 1|
|64|408|10 cm|3.200 [2.552, 3.977]|0.683 [0.534, 0.859]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0398 [0.0322, 0.0507]，整体低于 1|
|64|408|11.5 cm|3.700 [2.945, 4.598]|0.790 [0.617, 0.994]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0460 [0.0372, 0.0588]，整体低于 1|
|64|408|20 cm|6.379 [5.057, 7.991]|1.362 [1.060, 1.720]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0793 [0.0639, 0.1019]，整体低于 1|

**(c) 主口径按 M_w 分层**

|M_w 层|窗口数|recording 数|δ|分子 (mm)|分子相对值 (%)|分母 (mm)|分母相对值 (%)|ρ(δ)|
|---|---:|---:|---|---|---|---|---|---|
|1-15|0|0|2.4 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|5 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|10 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|11.5 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|1-15|0|0|20 cm|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|—（窗口数 0，只报计数）|
|16-31|20|16|2.4 cm|0.597 [0.170, 1.147]|0.088 [0.022, 0.198]|45.313 [10.468, 86.100]|6.649 [1.626, 13.723]|0.0132 [0.0048, 0.0555]，整体低于 1|
|16-31|20|16|5 cm|1.311 [0.351, 2.598]|0.192 [0.046, 0.446]|45.313 [10.468, 86.100]|6.649 [1.626, 13.723]|0.0289 [0.0098, 0.1262]，整体低于 1|
|16-31|20|16|10 cm|2.595 [0.695, 5.161]|0.381 [0.091, 0.884]|45.313 [10.468, 86.100]|6.649 [1.626, 13.723]|0.0573 [0.0189, 0.2516]，整体低于 1|
|16-31|20|16|11.5 cm|2.963 [0.803, 5.836]|0.435 [0.105, 1.003]|45.313 [10.468, 86.100]|6.649 [1.626, 13.723]|0.0654 [0.0220, 0.2841]，整体低于 1|
|16-31|20|16|20 cm|5.061 [1.474, 9.033]|0.743 [0.199, 1.573]|45.313 [10.468, 86.100]|6.649 [1.626, 13.723]|0.1117 [0.0456, 0.4141]，整体低于 1|
|32-47|17|13|2.4 cm|0.804 [0.370, 1.355]|0.109 [0.044, 0.215]|57.906 [33.759, 88.414]|7.862 [3.845, 14.056]|0.0139 [0.0061, 0.0246]，整体低于 1|
|32-47|17|13|5 cm|1.622 [0.760, 2.718]|0.220 [0.091, 0.430]|57.906 [33.759, 88.414]|7.862 [3.845, 14.056]|0.0280 [0.0124, 0.0494]，整体低于 1|
|32-47|17|13|10 cm|3.006 [1.456, 5.025]|0.408 [0.175, 0.780]|57.906 [33.759, 88.414]|7.862 [3.845, 14.056]|0.0519 [0.0234, 0.0902]，整体低于 1|
|32-47|17|13|11.5 cm|3.377 [1.644, 5.636]|0.459 [0.199, 0.871]|57.906 [33.759, 88.414]|7.862 [3.845, 14.056]|0.0583 [0.0263, 0.1010]，整体低于 1|
|32-47|17|13|20 cm|5.106 [2.516, 8.528]|0.693 [0.305, 1.288]|57.906 [33.759, 88.414]|7.862 [3.845, 14.056]|0.0882 [0.0404, 0.1523]，整体低于 1|
|48-63|14|12|2.4 cm|1.192 [0.625, 1.934]|0.225 [0.098, 0.514]|104.452 [37.857, 180.238]|19.678 [6.705, 39.657]|0.0114 [0.0059, 0.0329]，整体低于 1|
|48-63|14|12|5 cm|2.310 [1.226, 3.720]|0.435 [0.192, 0.965]|104.452 [37.857, 180.238]|19.678 [6.705, 39.657]|0.0221 [0.0118, 0.0616]，整体低于 1|
|48-63|14|12|10 cm|4.234 [2.217, 6.884]|0.798 [0.357, 1.727]|104.452 [37.857, 180.238]|19.678 [6.705, 39.657]|0.0405 [0.0227, 0.1072]，整体低于 1|
|48-63|14|12|11.5 cm|4.803 [2.479, 7.895]|0.905 [0.401, 1.961]|104.452 [37.857, 180.238]|19.678 [6.705, 39.657]|0.0460 [0.0257, 0.1206]，整体低于 1|
|48-63|14|12|20 cm|7.898 [3.825, 13.453]|1.488 [0.648, 3.245]|104.452 [37.857, 180.238]|19.678 [6.705, 39.657]|0.0756 [0.0415, 0.1979]，整体低于 1|
|64|408|55|2.4 cm|0.766 [0.609, 0.953]|0.164 [0.127, 0.206]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0095 [0.0077, 0.0122]，整体低于 1|
|64|408|55|5 cm|1.586 [1.262, 1.977]|0.339 [0.264, 0.426]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0197 [0.0159, 0.0252]，整体低于 1|
|64|408|55|10 cm|3.200 [2.552, 3.977]|0.683 [0.534, 0.859]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0398 [0.0322, 0.0507]，整体低于 1|
|64|408|55|11.5 cm|3.700 [2.945, 4.598]|0.790 [0.617, 0.994]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0460 [0.0372, 0.0588]，整体低于 1|
|64|408|55|20 cm|6.379 [5.057, 7.991]|1.362 [1.060, 1.720]|80.424 [66.111, 95.210]|17.178 [13.753, 20.796]|0.0793 [0.0639, 0.1019]，整体低于 1|

**(d) 删除对照 ρ_rem（m_w = min(k_w, n_w) = k_w）**

分子 Σ E_{m_w}(D_rem) 的窗口均值：46.014 [38.410, 54.128] mm（相对值 9.403 [7.832, 10.993] %）；分母 Σ E_{m_w}(D_w) 的窗口均值：64.760 [53.699, 76.063] mm（相对值 13.234 [10.645, 15.909] %）；ρ_rem = 0.7105 [0.6197, 0.8283]，整体低于 1。

**(e) M = 1 口径（先在窗口内平均，再按窗口等权平均；只作与文献可比的参照）**

|对象|有符号均值 (mm)|有符号均值相对值 (%)|Abs(Δ) (mm)|%Abs(Δ) (%)|
|---|---|---|---|---|
|平移 δ = 2.4 cm|0.002 [-0.002, 0.007]，包含 0|0.000 [-0.000, 0.001]，包含 0|0.096 [0.082, 0.111]|0.020 [0.016, 0.023]|
|平移 δ = 5 cm|0.006 [-0.003, 0.017]，包含 0|0.001 [-0.001, 0.004]，包含 0|0.199 [0.169, 0.231]|0.041 [0.034, 0.048]|
|平移 δ = 10 cm|0.018 [-0.004, 0.042]，包含 0|0.004 [-0.001, 0.009]，包含 0|0.397 [0.338, 0.461]|0.081 [0.068, 0.095]|
|平移 δ = 11.5 cm|0.022 [-0.004, 0.051]，包含 0|0.004 [-0.001, 0.010]，包含 0|0.457 [0.389, 0.530]|0.093 [0.078, 0.110]|
|平移 δ = 20 cm|0.040 [-0.008, 0.094]，包含 0|0.008 [-0.002, 0.019]，包含 0|0.795 [0.679, 0.921]|0.162 [0.136, 0.190]|
|删除 D_rem|0.269 [-0.719, 1.156]，包含 0|0.055 [-0.145, 0.238]，包含 0|12.878 [11.394, 14.332]|2.632 [2.260, 3.017]|
|swap D（机会参照）|-0.961 [-4.714, 2.586]，包含 0|-0.196 [-0.990, 0.531]，包含 0|28.421 [24.271, 32.329]|5.808 [4.702, 6.966]|
|换入增量 I(o,i)|-1.230 [-4.813, 2.110]，包含 0|-0.251 [-1.015, 0.430]，包含 0|23.631 [19.520, 27.529]|4.829 [3.785, 5.926]|

**(j) 按原生名次的描述表（只列点估计与计数；格内全部事件等权合并，不做检验）**

swap 的平均 D（mm）：行 = 换出名次，列 = 换入候选相对位置十分位（第 1 档离 ego 最近）。

|换出名次|第1档|第2档|第3档|第4档|第5档|第6档|第7档|第8档|第9档|第10档|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|0.291|6.029|-0.486|6.090|7.057|5.264|7.022|4.707|0.283|2.674|3.797|
|2|-1.322|3.261|-0.815|4.276|5.819|2.719|4.392|1.955|-2.951|-0.148|1.642|
|3|-1.720|3.990|-1.393|3.447|4.718|2.832|3.062|3.483|-1.277|0.829|1.691|
|4|-4.020|4.316|-1.084|3.125|4.191|1.634|1.659|2.795|-4.698|-0.895|0.563|
|5|-1.747|4.445|-0.367|4.885|6.591|3.777|5.864|3.363|-1.543|0.376|2.467|
|6|-2.647|3.399|-1.477|2.501|5.155|2.779|2.379|2.414|-2.426|0.163|1.109|
|7|2.663|8.240|2.812|7.306|9.158|6.268|7.070|5.768|2.367|3.072|5.414|
|8|0.300|5.744|1.813|5.448|7.633|3.902|5.489|5.098|-0.942|2.259|3.568|
|9|-0.886|5.156|0.599|5.062|6.590|3.567|5.246|4.378|-2.008|1.516|2.809|
|10|-0.149|5.552|1.239|4.502|8.008|3.324|3.755|4.165|-1.929|2.196|2.940|
|11|-0.248|6.132|0.837|5.193|7.704|3.345|5.547|4.751|-2.224|1.610|3.151|
|12|0.630|6.826|1.823|9.629|10.793|3.897|5.977|4.935|-0.702|2.341|4.480|
|13|-0.253|5.421|1.335|5.042|7.532|4.039|5.091|4.589|-1.504|1.321|3.165|
|14|-0.049|5.621|0.710|4.063|5.959|2.511|4.705|4.745|-2.435|1.595|2.642|
|15|-0.505|5.591|0.845|3.481|6.467|4.320|4.842|2.979|-2.644|1.350|2.585|
|16|0.333|5.688|2.189|3.037|8.499|3.417|5.216|4.323|0.013|0.011|3.219|
|17|-0.815|5.076|1.656|4.010|7.033|2.416|3.657|3.292|-2.526|1.800|2.431|
|18|-0.268|5.938|1.922|4.794|7.691|2.609|4.887|4.636|-0.303|3.370|3.374|
|19|-0.988|4.887|-0.043|4.415|7.307|3.370|4.336|2.896|-1.179|1.645|2.546|
|合计|-0.600|5.332|0.638|4.753|7.048|3.473|4.747|3.962|-1.507|1.425|2.821|

swap 的 P(D > 0)：

|换出名次|第1档|第2档|第3档|第4档|第5档|第6档|第7档|第8档|第9档|第10档|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|51.2%|54.2%|53.9%|54.8%|52.0%|54.4%|53.8%|48.2%|46.9%|44.3%|51.5%|
|2|50.0%|51.5%|52.4%|51.9%|50.8%|51.6%|49.9%|46.8%|43.9%|41.7%|49.2%|
|3|50.3%|50.7%|51.5%|52.6%|51.5%|51.0%|49.8%|49.5%|45.0%|42.4%|49.6%|
|4|51.2%|51.1%|52.4%|49.2%|51.6%|51.2%|46.8%|47.3%|44.4%|42.7%|49.0%|
|5|49.2%|49.3%|49.2%|50.3%|49.1%|49.2%|49.6%|47.9%|44.5%|41.4%|48.1%|
|6|49.5%|48.7%|49.2%|50.2%|49.5%|50.3%|47.7%|48.4%|44.3%|40.8%|48.1%|
|7|53.6%|53.1%|53.2%|52.8%|53.2%|51.8%|51.2%|50.3%|49.1%|41.8%|51.3%|
|8|53.8%|49.8%|52.7%|50.8%|49.2%|48.8%|47.9%|47.0%|44.8%|40.8%|48.9%|
|9|49.9%|51.8%|51.3%|50.6%|50.1%|50.4%|49.2%|49.1%|43.3%|43.2%|49.0%|
|10|48.9%|49.2%|50.3%|47.7%|49.7%|46.9%|47.1%|47.9%|43.2%|42.8%|47.5%|
|11|52.9%|52.4%|55.2%|52.0%|54.9%|53.2%|51.3%|51.5%|47.5%|45.0%|51.8%|
|12|49.5%|51.6%|51.1%|49.4%|51.7%|49.7%|48.2%|47.6%|43.9%|45.1%|48.8%|
|13|47.7%|48.4%|48.7%|47.6%|49.7%|49.1%|47.1%|46.8%|43.4%|40.4%|47.0%|
|14|50.5%|50.2%|51.7%|49.7%|49.9%|49.0%|46.7%|45.5%|44.8%|42.7%|48.2%|
|15|50.4%|51.8%|49.6%|51.8%|50.5%|51.0%|49.6%|47.8%|44.3%|43.5%|49.2%|
|16|52.8%|54.4%|53.2%|50.9%|52.2%|52.4%|50.1%|48.6%|45.7%|41.5%|50.4%|
|17|50.3%|51.4%|50.9%|49.4%|48.4%|49.5%|47.9%|45.4%|41.8%|41.4%|47.8%|
|18|51.8%|50.7%|50.9%|48.8%|48.7%|50.3%|48.0%|47.3%|44.5%|43.4%|48.6%|
|19|48.8%|53.1%|51.4%|51.4%|50.8%|50.9%|49.4%|46.7%|45.9%|43.7%|49.3%|
|合计|50.7%|51.2%|51.5%|50.6%|50.7%|50.6%|49.0%|47.9%|44.8%|42.6%|49.1%|

swap 的计数（swap 数 / 窗口数）：

|换出名次|第1档|第2档|第3档|第4档|第5档|第6档|第7档|第8档|第9档|第10档|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|2|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|3|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|4|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|5|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|6|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|7|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|8|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|9|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|10|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|11|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|12|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|13|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|14|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|15|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|16|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|17|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|18|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|19|1124 / 459|878 / 372|916 / 382|882 / 365|829 / 349|974 / 404|932 / 386|866 / 361|928 / 393|696 / 292|9025 / 459|
|合计|21356 / 459|16682 / 372|17404 / 382|16758 / 365|15751 / 349|18506 / 404|17708 / 386|16454 / 361|17632 / 393|13224 / 292|171475 / 459|

删除：按被删 agent 的名次。

|名次|删除次数（= 窗口数）|平均 D_rem (mm)|P(D_rem > 0)|
|---:|---:|---:|---:|
|1|459|1.947|62.1%|
|2|459|0.100|57.5%|
|3|459|-0.640|59.9%|
|4|459|-6.932|59.7%|
|5|459|-0.695|57.5%|
|6|459|-1.537|59.0%|
|7|459|1.854|62.5%|
|8|459|1.042|62.5%|
|9|459|0.339|61.4%|
|10|459|0.767|59.9%|
|11|459|-0.625|63.4%|
|12|459|1.804|58.8%|
|13|459|2.425|62.7%|
|14|459|-0.391|59.5%|
|15|459|1.716|65.1%|
|16|459|1.926|64.1%|
|17|459|0.799|63.2%|
|18|459|-0.600|61.2%|
|19|459|1.803|63.2%|

平移的 Abs(Δ)（mm）：按被平移 agent 的名次与 δ；括号内为抽样次数 / 窗口数。

|名次|δ = 2.4 cm|δ = 5 cm|δ = 10 cm|δ = 11.5 cm|δ = 20 cm|
|---:|---:|---:|---:|---:|---:|
|1|0.132（1490 / 437）|0.273（1490 / 437）|0.548（1490 / 437）|0.631（1490 / 437）|1.088（1490 / 437）|
|2|0.131（1431 / 432）|0.270（1431 / 432）|0.549（1431 / 432）|0.637（1431 / 432）|1.116（1431 / 432）|
|3|0.158（1437 / 437）|0.316（1437 / 437）|0.611（1437 / 437）|0.700（1437 / 437）|1.177（1437 / 437）|
|4|0.114（1417 / 436）|0.235（1417 / 436）|0.471（1417 / 436）|0.546（1417 / 436）|0.981（1417 / 436）|
|5|0.136（1443 / 436）|0.283（1443 / 436）|0.570（1443 / 436）|0.658（1443 / 436）|1.158（1443 / 436）|
|6|0.104（1460 / 429）|0.222（1460 / 429）|0.469（1460 / 429）|0.546（1460 / 429）|1.002（1460 / 429）|
|7|0.098（1432 / 426）|0.192（1432 / 426）|0.374（1432 / 426）|0.431（1432 / 426）|0.747（1432 / 426）|
|8|0.084（1487 / 438）|0.175（1487 / 438）|0.348（1487 / 438）|0.399（1487 / 438）|0.681（1487 / 438）|
|9|0.082（1472 / 437）|0.171（1472 / 437）|0.342（1472 / 437）|0.392（1472 / 437）|0.665（1472 / 437）|
|10|0.097（1578 / 444）|0.202（1578 / 444）|0.407（1578 / 444）|0.468（1578 / 444）|0.836（1578 / 444）|
|11|0.078（1459 / 443）|0.161（1459 / 443）|0.317（1459 / 443）|0.367（1459 / 443）|0.659（1459 / 443）|
|12|0.086（1423 / 434）|0.178（1423 / 434）|0.354（1423 / 434）|0.405（1423 / 434）|0.696（1423 / 434）|
|13|0.097（1484 / 441）|0.202（1484 / 441）|0.398（1484 / 441）|0.448（1484 / 441）|0.717（1484 / 441）|
|14|0.053（1482 / 436）|0.111（1482 / 436）|0.224（1482 / 436）|0.259（1482 / 436）|0.455（1482 / 436）|
|15|0.070（1539 / 437）|0.146（1539 / 437）|0.288（1539 / 437）|0.331（1539 / 437）|0.580（1539 / 437）|
|16|0.069（1457 / 433）|0.146（1457 / 433）|0.296（1457 / 433）|0.341（1457 / 433）|0.595（1457 / 433）|
|17|0.068（1498 / 436）|0.142（1498 / 436）|0.287（1498 / 436）|0.331（1498 / 436）|0.579（1498 / 436）|
|18|0.075（1465 / 435）|0.156（1465 / 435）|0.308（1465 / 435）|0.358（1465 / 435）|0.636（1465 / 435）|
|19|0.084（1482 / 435）|0.175（1482 / 435）|0.352（1482 / 435）|0.405（1482 / 435）|0.703（1482 / 435）|

<!-- R2 rank-relative begin:minADE6 -->

**补充：名次描述表的相对值（获准量纲修复）**

每格原均值保留格内事件等权口径；相对值 = 该均值 ÷ 该格覆盖的不同窗口的 J_1(S0) 均值（窗口等权）。分母与窗口数逐格列出；WF 各指标使用自己的基线。P(D > 0) 与计数不换算。以下只列点估计与计数。

swap：

|换出名次|换入候选十分位|窗口数|分母基线均值 (mm)|平均 D (mm)|相对值 (%)|
|---|---|---:|---:|---:|---:|
|1|1|459|489.331|0.291|0.060|
|1|2|372|458.497|6.029|1.315|
|1|3|382|457.491|-0.486|-0.106|
|1|4|365|459.765|6.090|1.324|
|1|5|349|457.917|7.057|1.541|
|1|6|404|473.368|5.264|1.112|
|1|7|386|466.620|7.022|1.505|
|1|8|361|450.028|4.707|1.046|
|1|9|393|465.298|0.283|0.061|
|1|10|292|451.281|2.674|0.592|
|1|all|459|489.331|3.797|0.776|
|2|1|459|489.331|-1.322|-0.270|
|2|2|372|458.497|3.261|0.711|
|2|3|382|457.491|-0.815|-0.178|
|2|4|365|459.765|4.276|0.930|
|2|5|349|457.917|5.819|1.271|
|2|6|404|473.368|2.719|0.574|
|2|7|386|466.620|4.392|0.941|
|2|8|361|450.028|1.955|0.434|
|2|9|393|465.298|-2.951|-0.634|
|2|10|292|451.281|-0.148|-0.033|
|2|all|459|489.331|1.642|0.336|
|3|1|459|489.331|-1.720|-0.352|
|3|2|372|458.497|3.990|0.870|
|3|3|382|457.491|-1.393|-0.305|
|3|4|365|459.765|3.447|0.750|
|3|5|349|457.917|4.718|1.030|
|3|6|404|473.368|2.832|0.598|
|3|7|386|466.620|3.062|0.656|
|3|8|361|450.028|3.483|0.774|
|3|9|393|465.298|-1.277|-0.274|
|3|10|292|451.281|0.829|0.184|
|3|all|459|489.331|1.691|0.346|
|4|1|459|489.331|-4.020|-0.822|
|4|2|372|458.497|4.316|0.941|
|4|3|382|457.491|-1.084|-0.237|
|4|4|365|459.765|3.125|0.680|
|4|5|349|457.917|4.191|0.915|
|4|6|404|473.368|1.634|0.345|
|4|7|386|466.620|1.659|0.356|
|4|8|361|450.028|2.795|0.621|
|4|9|393|465.298|-4.698|-1.010|
|4|10|292|451.281|-0.895|-0.198|
|4|all|459|489.331|0.563|0.115|
|5|1|459|489.331|-1.747|-0.357|
|5|2|372|458.497|4.445|0.969|
|5|3|382|457.491|-0.367|-0.080|
|5|4|365|459.765|4.885|1.062|
|5|5|349|457.917|6.591|1.439|
|5|6|404|473.368|3.777|0.798|
|5|7|386|466.620|5.864|1.257|
|5|8|361|450.028|3.363|0.747|
|5|9|393|465.298|-1.543|-0.332|
|5|10|292|451.281|0.376|0.083|
|5|all|459|489.331|2.467|0.504|
|6|1|459|489.331|-2.647|-0.541|
|6|2|372|458.497|3.399|0.741|
|6|3|382|457.491|-1.477|-0.323|
|6|4|365|459.765|2.501|0.544|
|6|5|349|457.917|5.155|1.126|
|6|6|404|473.368|2.779|0.587|
|6|7|386|466.620|2.379|0.510|
|6|8|361|450.028|2.414|0.536|
|6|9|393|465.298|-2.426|-0.521|
|6|10|292|451.281|0.163|0.036|
|6|all|459|489.331|1.109|0.227|
|7|1|459|489.331|2.663|0.544|
|7|2|372|458.497|8.240|1.797|
|7|3|382|457.491|2.812|0.615|
|7|4|365|459.765|7.306|1.589|
|7|5|349|457.917|9.158|2.000|
|7|6|404|473.368|6.268|1.324|
|7|7|386|466.620|7.070|1.515|
|7|8|361|450.028|5.768|1.282|
|7|9|393|465.298|2.367|0.509|
|7|10|292|451.281|3.072|0.681|
|7|all|459|489.331|5.414|1.106|
|8|1|459|489.331|0.300|0.061|
|8|2|372|458.497|5.744|1.253|
|8|3|382|457.491|1.813|0.396|
|8|4|365|459.765|5.448|1.185|
|8|5|349|457.917|7.633|1.667|
|8|6|404|473.368|3.902|0.824|
|8|7|386|466.620|5.489|1.176|
|8|8|361|450.028|5.098|1.133|
|8|9|393|465.298|-0.942|-0.202|
|8|10|292|451.281|2.259|0.501|
|8|all|459|489.331|3.568|0.729|
|9|1|459|489.331|-0.886|-0.181|
|9|2|372|458.497|5.156|1.125|
|9|3|382|457.491|0.599|0.131|
|9|4|365|459.765|5.062|1.101|
|9|5|349|457.917|6.590|1.439|
|9|6|404|473.368|3.567|0.753|
|9|7|386|466.620|5.246|1.124|
|9|8|361|450.028|4.378|0.973|
|9|9|393|465.298|-2.008|-0.432|
|9|10|292|451.281|1.516|0.336|
|9|all|459|489.331|2.809|0.574|
|10|1|459|489.331|-0.149|-0.031|
|10|2|372|458.497|5.552|1.211|
|10|3|382|457.491|1.239|0.271|
|10|4|365|459.765|4.502|0.979|
|10|5|349|457.917|8.008|1.749|
|10|6|404|473.368|3.324|0.702|
|10|7|386|466.620|3.755|0.805|
|10|8|361|450.028|4.165|0.925|
|10|9|393|465.298|-1.929|-0.414|
|10|10|292|451.281|2.196|0.487|
|10|all|459|489.331|2.940|0.601|
|11|1|459|489.331|-0.248|-0.051|
|11|2|372|458.497|6.132|1.337|
|11|3|382|457.491|0.837|0.183|
|11|4|365|459.765|5.193|1.130|
|11|5|349|457.917|7.704|1.682|
|11|6|404|473.368|3.345|0.707|
|11|7|386|466.620|5.547|1.189|
|11|8|361|450.028|4.751|1.056|
|11|9|393|465.298|-2.224|-0.478|
|11|10|292|451.281|1.610|0.357|
|11|all|459|489.331|3.151|0.644|
|12|1|459|489.331|0.630|0.129|
|12|2|372|458.497|6.826|1.489|
|12|3|382|457.491|1.823|0.399|
|12|4|365|459.765|9.629|2.094|
|12|5|349|457.917|10.793|2.357|
|12|6|404|473.368|3.897|0.823|
|12|7|386|466.620|5.977|1.281|
|12|8|361|450.028|4.935|1.097|
|12|9|393|465.298|-0.702|-0.151|
|12|10|292|451.281|2.341|0.519|
|12|all|459|489.331|4.480|0.915|
|13|1|459|489.331|-0.253|-0.052|
|13|2|372|458.497|5.421|1.182|
|13|3|382|457.491|1.335|0.292|
|13|4|365|459.765|5.042|1.097|
|13|5|349|457.917|7.532|1.645|
|13|6|404|473.368|4.039|0.853|
|13|7|386|466.620|5.091|1.091|
|13|8|361|450.028|4.589|1.020|
|13|9|393|465.298|-1.504|-0.323|
|13|10|292|451.281|1.321|0.293|
|13|all|459|489.331|3.165|0.647|
|14|1|459|489.331|-0.049|-0.010|
|14|2|372|458.497|5.621|1.226|
|14|3|382|457.491|0.710|0.155|
|14|4|365|459.765|4.063|0.884|
|14|5|349|457.917|5.959|1.301|
|14|6|404|473.368|2.511|0.531|
|14|7|386|466.620|4.705|1.008|
|14|8|361|450.028|4.745|1.054|
|14|9|393|465.298|-2.435|-0.523|
|14|10|292|451.281|1.595|0.353|
|14|all|459|489.331|2.642|0.540|
|15|1|459|489.331|-0.505|-0.103|
|15|2|372|458.497|5.591|1.219|
|15|3|382|457.491|0.845|0.185|
|15|4|365|459.765|3.481|0.757|
|15|5|349|457.917|6.467|1.412|
|15|6|404|473.368|4.320|0.913|
|15|7|386|466.620|4.842|1.038|
|15|8|361|450.028|2.979|0.662|
|15|9|393|465.298|-2.644|-0.568|
|15|10|292|451.281|1.350|0.299|
|15|all|459|489.331|2.585|0.528|
|16|1|459|489.331|0.333|0.068|
|16|2|372|458.497|5.688|1.240|
|16|3|382|457.491|2.189|0.478|
|16|4|365|459.765|3.037|0.661|
|16|5|349|457.917|8.499|1.856|
|16|6|404|473.368|3.417|0.722|
|16|7|386|466.620|5.216|1.118|
|16|8|361|450.028|4.323|0.961|
|16|9|393|465.298|0.013|0.003|
|16|10|292|451.281|0.011|0.003|
|16|all|459|489.331|3.219|0.658|
|17|1|459|489.331|-0.815|-0.167|
|17|2|372|458.497|5.076|1.107|
|17|3|382|457.491|1.656|0.362|
|17|4|365|459.765|4.010|0.872|
|17|5|349|457.917|7.033|1.536|
|17|6|404|473.368|2.416|0.510|
|17|7|386|466.620|3.657|0.784|
|17|8|361|450.028|3.292|0.731|
|17|9|393|465.298|-2.526|-0.543|
|17|10|292|451.281|1.800|0.399|
|17|all|459|489.331|2.431|0.497|
|18|1|459|489.331|-0.268|-0.055|
|18|2|372|458.497|5.938|1.295|
|18|3|382|457.491|1.922|0.420|
|18|4|365|459.765|4.794|1.043|
|18|5|349|457.917|7.691|1.680|
|18|6|404|473.368|2.609|0.551|
|18|7|386|466.620|4.887|1.047|
|18|8|361|450.028|4.636|1.030|
|18|9|393|465.298|-0.303|-0.065|
|18|10|292|451.281|3.370|0.747|
|18|all|459|489.331|3.374|0.690|
|19|1|459|489.331|-0.988|-0.202|
|19|2|372|458.497|4.887|1.066|
|19|3|382|457.491|-0.043|-0.009|
|19|4|365|459.765|4.415|0.960|
|19|5|349|457.917|7.307|1.596|
|19|6|404|473.368|3.370|0.712|
|19|7|386|466.620|4.336|0.929|
|19|8|361|450.028|2.896|0.643|
|19|9|393|465.298|-1.179|-0.253|
|19|10|292|451.281|1.645|0.365|
|19|all|459|489.331|2.546|0.520|
|all|1|459|489.331|-0.600|-0.123|
|all|2|372|458.497|5.332|1.163|
|all|3|382|457.491|0.638|0.139|
|all|4|365|459.765|4.753|1.034|
|all|5|349|457.917|7.048|1.539|
|all|6|404|473.368|3.473|0.734|
|all|7|386|466.620|4.747|1.017|
|all|8|361|450.028|3.962|0.880|
|all|9|393|465.298|-1.507|-0.324|
|all|10|292|451.281|1.425|0.316|
|all|all|459|489.331|2.821|0.576|

删除：

|被删名次|窗口数|分母基线均值 (mm)|平均 D_rem (mm)|相对值 (%)|
|---:|---:|---:|---:|---:|
|1|459|489.331|1.947|0.398|
|2|459|489.331|0.100|0.020|
|3|459|489.331|-0.640|-0.131|
|4|459|489.331|-6.932|-1.417|
|5|459|489.331|-0.695|-0.142|
|6|459|489.331|-1.537|-0.314|
|7|459|489.331|1.854|0.379|
|8|459|489.331|1.042|0.213|
|9|459|489.331|0.339|0.069|
|10|459|489.331|0.767|0.157|
|11|459|489.331|-0.625|-0.128|
|12|459|489.331|1.804|0.369|
|13|459|489.331|2.425|0.496|
|14|459|489.331|-0.391|-0.080|
|15|459|489.331|1.716|0.351|
|16|459|489.331|1.926|0.394|
|17|459|489.331|0.799|0.163|
|18|459|489.331|-0.600|-0.123|
|19|459|489.331|1.803|0.368|

平移：名次 × δ；同一名次各 δ 的窗口和分母相同，代码逐格断言。

|被平移名次|δ (cm)|窗口数|分母基线均值 (mm)|Abs(Δ) (mm)|相对值 (%)|
|---:|---:|---:|---:|---:|---:|
|1|2.4|437|495.084|0.132|0.027|
|1|5|437|495.084|0.273|0.055|
|1|10|437|495.084|0.548|0.111|
|1|11.5|437|495.084|0.631|0.127|
|1|20|437|495.084|1.088|0.220|
|2|2.4|432|476.600|0.131|0.028|
|2|5|432|476.600|0.270|0.057|
|2|10|432|476.600|0.549|0.115|
|2|11.5|432|476.600|0.637|0.134|
|2|20|432|476.600|1.116|0.234|
|3|2.4|437|491.230|0.158|0.032|
|3|5|437|491.230|0.316|0.064|
|3|10|437|491.230|0.611|0.124|
|3|11.5|437|491.230|0.700|0.142|
|3|20|437|491.230|1.177|0.240|
|4|2.4|436|486.886|0.114|0.023|
|4|5|436|486.886|0.235|0.048|
|4|10|436|486.886|0.471|0.097|
|4|11.5|436|486.886|0.546|0.112|
|4|20|436|486.886|0.981|0.201|
|5|2.4|436|478.857|0.136|0.028|
|5|5|436|478.857|0.283|0.059|
|5|10|436|478.857|0.570|0.119|
|5|11.5|436|478.857|0.658|0.137|
|5|20|436|478.857|1.158|0.242|
|6|2.4|429|489.201|0.104|0.021|
|6|5|429|489.201|0.222|0.045|
|6|10|429|489.201|0.469|0.096|
|6|11.5|429|489.201|0.546|0.112|
|6|20|429|489.201|1.002|0.205|
|7|2.4|426|489.400|0.098|0.020|
|7|5|426|489.400|0.192|0.039|
|7|10|426|489.400|0.374|0.076|
|7|11.5|426|489.400|0.431|0.088|
|7|20|426|489.400|0.747|0.153|
|8|2.4|438|480.860|0.084|0.017|
|8|5|438|480.860|0.175|0.036|
|8|10|438|480.860|0.348|0.072|
|8|11.5|438|480.860|0.399|0.083|
|8|20|438|480.860|0.681|0.142|
|9|2.4|437|487.349|0.082|0.017|
|9|5|437|487.349|0.171|0.035|
|9|10|437|487.349|0.342|0.070|
|9|11.5|437|487.349|0.392|0.080|
|9|20|437|487.349|0.665|0.137|
|10|2.4|444|489.608|0.097|0.020|
|10|5|444|489.608|0.202|0.041|
|10|10|444|489.608|0.407|0.083|
|10|11.5|444|489.608|0.468|0.096|
|10|20|444|489.608|0.836|0.171|
|11|2.4|443|486.737|0.078|0.016|
|11|5|443|486.737|0.161|0.033|
|11|10|443|486.737|0.317|0.065|
|11|11.5|443|486.737|0.367|0.075|
|11|20|443|486.737|0.659|0.135|
|12|2.4|434|482.923|0.086|0.018|
|12|5|434|482.923|0.178|0.037|
|12|10|434|482.923|0.354|0.073|
|12|11.5|434|482.923|0.405|0.084|
|12|20|434|482.923|0.696|0.144|
|13|2.4|441|487.005|0.097|0.020|
|13|5|441|487.005|0.202|0.041|
|13|10|441|487.005|0.398|0.082|
|13|11.5|441|487.005|0.448|0.092|
|13|20|441|487.005|0.717|0.147|
|14|2.4|436|486.818|0.053|0.011|
|14|5|436|486.818|0.111|0.023|
|14|10|436|486.818|0.224|0.046|
|14|11.5|436|486.818|0.259|0.053|
|14|20|436|486.818|0.455|0.094|
|15|2.4|437|481.821|0.070|0.015|
|15|5|437|481.821|0.146|0.030|
|15|10|437|481.821|0.288|0.060|
|15|11.5|437|481.821|0.331|0.069|
|15|20|437|481.821|0.580|0.120|
|16|2.4|433|485.548|0.069|0.014|
|16|5|433|485.548|0.146|0.030|
|16|10|433|485.548|0.296|0.061|
|16|11.5|433|485.548|0.341|0.070|
|16|20|433|485.548|0.595|0.123|
|17|2.4|436|477.456|0.068|0.014|
|17|5|436|477.456|0.142|0.030|
|17|10|436|477.456|0.287|0.060|
|17|11.5|436|477.456|0.331|0.069|
|17|20|436|477.456|0.579|0.121|
|18|2.4|435|500.098|0.075|0.015|
|18|5|435|500.098|0.156|0.031|
|18|10|435|500.098|0.308|0.062|
|18|11.5|435|500.098|0.358|0.072|
|18|20|435|500.098|0.636|0.127|
|19|2.4|435|482.869|0.084|0.017|
|19|5|435|482.869|0.175|0.036|
|19|10|435|482.869|0.352|0.073|
|19|11.5|435|482.869|0.405|0.084|
|19|20|435|482.869|0.703|0.146|

<!-- R2 rank-relative end:minADE6 -->
#### WF · top-m 集合多样性（A 部分主要观察单元：64 组、p = 5%；只用 m ≥ 2 的窗口）

|对象|窗口数|recording 数|top-m 中不重复 agent 数的均值|等概率取 m 个的精确期望的均值|差（观察 − 期望）|
|---|---:|---:|---|---|---|
|换出 agent|439|56|6.856 [6.282, 7.391]|10.498 [9.426, 11.509]|-3.642 [-4.205, -3.044]，整体低于 0|
|换入 agent|439|56|7.055 [5.764, 8.333]|13.141 [10.558, 15.719]|-6.087 [-7.553, -4.667]，整体低于 0|

#### WF · 摘要（逐项列出整条曲线）

- Top-1 ADE，主口径 ρ(δ)，δ 由小到大：2.4 cm：0.0072 [0.0054, 0.0092]，整体低于 1；5 cm：0.0150 [0.0113, 0.0193]，整体低于 1；10 cm：0.0302 [0.0228, 0.0390]，整体低于 1；11.5 cm：0.0628 [0.0280, 0.1301]，整体低于 1；20 cm：0.0880 [0.0482, 0.1579]，整体低于 1。Σ S_w / Σ G1_w = 0.9131 [0.8903, 0.9342]，整体低于 1。
- Top-1 ADE，固定 M = 8（459 个窗口），δ 由小到大：2.4 cm：0.0040 [0.0028, 0.0056]，整体低于 1；5 cm：0.0084 [0.0058, 0.0118]，整体低于 1；10 cm：0.0168 [0.0116, 0.0238]，整体低于 1；11.5 cm：0.0250 [0.0145, 0.0435]，整体低于 1；20 cm：0.0443 [0.0253, 0.0784]，整体低于 1。
- Top-1 ADE，固定 M = 16（459 个窗口），δ 由小到大：2.4 cm：0.0050 [0.0036, 0.0067]，整体低于 1；5 cm：0.0105 [0.0075, 0.0141]，整体低于 1；10 cm：0.0211 [0.0152, 0.0284]，整体低于 1；11.5 cm：0.0333 [0.0189, 0.0582]，整体低于 1；20 cm：0.0581 [0.0329, 0.1020]，整体低于 1。
- Top-1 ADE，固定 M = 32（439 个窗口），δ 由小到大：2.4 cm：0.0065 [0.0048, 0.0083]，整体低于 1；5 cm：0.0136 [0.0101, 0.0174]，整体低于 1；10 cm：0.0274 [0.0204, 0.0353]，整体低于 1；11.5 cm：0.0485 [0.0251, 0.0908]，整体低于 1；20 cm：0.0803 [0.0434, 0.1448]，整体低于 1。
- Top-1 ADE，固定 M = 64（408 个窗口），δ 由小到大：2.4 cm：0.0075 [0.0056, 0.0096]，整体低于 1；5 cm：0.0157 [0.0117, 0.0201]，整体低于 1；10 cm：0.0318 [0.0237, 0.0410]，整体低于 1；11.5 cm：0.0691 [0.0294, 0.1476]，整体低于 1；20 cm：0.0958 [0.0506, 0.1771]，整体低于 1。
- Top-1 ADE，删除对照 ρ_rem = 0.8995 [0.7676, 1.0396]，包含 1。
- Top-1 ADE，换入增量 I 的有符号均值 = -5.004 [-16.414, 8.471]，包含 0 mm。
- minADE@6，主口径 ρ(δ)，δ 由小到大：2.4 cm：0.0098 [0.0080, 0.0123]，整体低于 1；5 cm：0.0203 [0.0166, 0.0255]，整体低于 1；10 cm：0.0406 [0.0333, 0.0508]，整体低于 1；11.5 cm：0.0468 [0.0385, 0.0586]，整体低于 1；20 cm：0.0802 [0.0657, 0.1007]，整体低于 1。Σ S_w / Σ G1_w = 0.8923 [0.8674, 0.9185]，整体低于 1。
- minADE@6，固定 M = 8（459 个窗口），δ 由小到大：2.4 cm：0.0056 [0.0045, 0.0070]，整体低于 1；5 cm：0.0116 [0.0095, 0.0147]，整体低于 1；10 cm：0.0233 [0.0191, 0.0296]，整体低于 1；11.5 cm：0.0269 [0.0220, 0.0342]，整体低于 1；20 cm：0.0467 [0.0382, 0.0591]，整体低于 1。
- minADE@6，固定 M = 16（459 个窗口），δ 由小到大：2.4 cm：0.0068 [0.0056, 0.0086]，整体低于 1；5 cm：0.0142 [0.0116, 0.0180]，整体低于 1；10 cm：0.0286 [0.0233, 0.0362]，整体低于 1；11.5 cm：0.0330 [0.0269, 0.0417]，整体低于 1；20 cm：0.0571 [0.0466, 0.0722]，整体低于 1。
- minADE@6，固定 M = 32（439 个窗口），δ 由小到大：2.4 cm：0.0082 [0.0067, 0.0104]，整体低于 1；5 cm：0.0170 [0.0138, 0.0215]，整体低于 1；10 cm：0.0341 [0.0278, 0.0430]，整体低于 1；11.5 cm：0.0394 [0.0320, 0.0497]，整体低于 1；20 cm：0.0679 [0.0552, 0.0862]，整体低于 1。
- minADE@6，固定 M = 64（408 个窗口），δ 由小到大：2.4 cm：0.0095 [0.0077, 0.0122]，整体低于 1；5 cm：0.0197 [0.0159, 0.0252]，整体低于 1；10 cm：0.0398 [0.0322, 0.0507]，整体低于 1；11.5 cm：0.0460 [0.0372, 0.0588]，整体低于 1；20 cm：0.0793 [0.0639, 0.1019]，整体低于 1。
- minADE@6，删除对照 ρ_rem = 0.7105 [0.6197, 0.8283]，整体低于 1。
- minADE@6，换入增量 I 的有符号均值 = -1.230 [-4.813, 2.110]，包含 0 mm。
- 分层、M = 1 口径、名次表与多样性见上表，均只作描述。
