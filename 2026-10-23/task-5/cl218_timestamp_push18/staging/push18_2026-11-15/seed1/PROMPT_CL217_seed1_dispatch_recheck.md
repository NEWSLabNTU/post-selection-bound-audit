# CL217：种子 1 后续派发（CL182 v3、CL183 v3）在当前状态下的复核（只读）

执行方：Claude Code（新会话）。审查方派发，2026-11-15；用户同日 20:04 同意。不使用多代理工作流。

`T5` = `D:\Codex\2026-10-23\task-5\`。

## 目标

种子 1 预计 11-16 凌晨训练结束，之后依次派发 CL181 v2 → CL182 v3 → CL183 v3。CL182、CL183 写于 11-14，之后环境变了。请判断：**按现文字派发，它们能否正确执行、并与种子 2、3 的流程一致**；不能的地方，给出最小的修改文字。你不修改这两份派发文件。

## 输入（先核对 SHA，不符就停下报告）

| 文件 | SHA-256 |
|---|---|
| `T5\cl182_seed1_scoring_store_b6\PROMPT_CL182_seed1_scoring_store_b6_v3.md` | `1c8481e666cdace49e6f523bf92835ab295e0623e099191e1e71a87a33511c29` |
| `T5\cl183_seed1_cross_seed_and_slices\PROMPT_CL183_seed1_cross_seed_and_slices_v3.md` | `fff262ef661d2021ca3d72c69cf900ecd745fa48936cc48e0ab2b419b84e012f` |
| `T5\cl181_seed1_labelfree_and_gate\PROMPT_CL181_seed1_labelfree_and_gate_v2.md` | `e948c352dbc5b86317aac7c3103512558f150ca82a20a53b835f863a923a0f5c` |
| `T5\cl185_seed1_consistency_review\REPORT_CL185.md`（Codex 对 11-14 草稿的复查） | `35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156` |
| `T5\cl189_cross_seed_wrappers\WRAPPER_BINDING.md` | `79d25e9b86debdc840684fbdb815c5e7330567ae12042e14742fa97357545b1d` |
| `T5\cl189_cross_seed_wrappers\REPORT_CL189.md` | `a4818de571b713cb38b5b8d99f671dc66ff07b6549deee9c664154aff50164f2` |
| `T5\cl207_delete_nuplan_copy_241\REPORT_CL207.md`（241 上 nuPlan AutoBot 训练 H5 副本已删除） | `65cf116c2d3f29929b44ca2513fe87d22b56c1baa2e355b40abeb6aa4be73e24` |

派发文里引用的其他文件和 SHA，你按需打开并重算。

## 要回答的问题

1. **CL185 的每一项**（甲 T-A1、丙 T-C1、甲 E-A1～E-A4、丙 E-C1、§4/§6 的乙类）：现在由哪份文件的哪一处解决了（CL181 v2、CL182 v3、CL183 v3、CL189 包装与绑定），或仍未解决。只列证据，不重做 CL185。
2. **与 CL181 v2 的衔接**：CL182、CL183 要读的东西（checkpoint 及其 SHA 的来源、账本、门报告、S0 对账目标、输出目录）是否正是 CL181 v2 会产出的名字和位置。CL182 写"共卡规则同 CL181"，按 v2 读是否清楚、无歧义。
3. **241 现状下能否执行**（只读查看）：
   - CL182、CL183（含 B6）运行要读的每一个服务器文件仍存在、SHA 与派发或其引用一致；特别确认没有任何一步依赖 CL207 删除的训练 H5 副本。
   - 两张卡目前都在跑 WOMD 训练（CL213）。按种子 2、3 的实测显存与用时记录，判断 CL182、CL183 在 ≥8 GiB 空余的共卡规则下能否运行；只做判断，不启动任何 GPU 任务。
   - 输出盘剩余空间是否够种子 2、3 同类产物的规模。
4. 派发文里引用的 SHA 有没有对不上的。

## 约束

- 只写 `T5\cl217_seed1_dispatch_recheck\`（报告和你的核对脚本）。不改任何已有文件，包括 CL182、CL183 派发文。
- 241 只读：基于密钥的 SSH，加 `-o BatchMode=yes`；先 `nvidia-smi`；只读文件和进程状态，不写入、不启动、不终止任何进程，尤其不碰 WOMD 训练进程和 `nvidia-cuda-mps-server`。不要向任何已存在的终端发送输入。不使用 `sudo`。VPN 需要时 `rasdial NEWSLAB442`，只试一次。
- 不读真值（`center_gt_trajs*` 等）、confirmation 或 sealed 数据，不列它们的目录。
- 不连 243（种子 1 的训练状态以后由 CL181 v2 读取）。
- 不做本文没列出的测试；不确定的路径或逻辑停下标"丙"，不要猜。

## 回报

写 `T5\cl217_seed1_dispatch_recheck\REPORT_CL217.md`：
- 一页结论：CL182 v3、CL183 v3 各自"可按现文字派发 / 需改后派发"。
- 发现按 甲（会导致失败、数值变化或缺结果）/ 乙（文字不清但不改变结果）/ 丙（本次无法确认）分级，每项给文件与行号证据。
- 每个甲、乙项附建议修改的原文和替换文字。
- 附读过的文件及 SHA 清单。
