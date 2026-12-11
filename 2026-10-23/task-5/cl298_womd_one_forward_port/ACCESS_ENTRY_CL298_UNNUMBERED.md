（CL298 B：一次前向各臂移植到 WOMD 数据布局后的 nuPlan dev 精确回测，三颗种子各一次 dev 真值读取）

- 执行方：Claude Code。预记写于 2026-11-19（UTC+08:00），先于打开任何真实参考数据行或 H5。
- 用途：只用于回测，核对 CL298 移植后的代码逐窗、逐折精确重现已交付的 CL259（N1–N6、S_donor）与 CL290（M1、M2）结果。规格 `SPEC_CL298_v0_2.md` `ee74e296d142c1caca09cea2a0499a535e42fcbdb4d079703f5994dcfab0c487`，简报 `PROMPT_CL298_v0_2.md` `eeb11bbb79468a5fafaa37df70a132cff1311daf58f04e6b737b4e2a64dd70fb`，派发 `PROMPT_CL298_DISPATCH.md` `9085cfd8321d3a2bd92bc9d149219b69b360a4566874c795b8991ecef3d73883`（审查方派发 2026-11-18 23:50，第 47 次推送之后执行；B 的真值只读一次，失败不改码重读）。
- 冻结件：`T5\cl298_womd_one_forward_port\CODE_FREEZE_CL298.md` `87d5b9e14594d50ecb3a60836a9a3420a487d9839d960cfb83dad64847139d6b`；部署包 `deploy_v1.tar` `33d7068fa25d098543771c9886c73425c08639e02e94f93693e3ff29fbcacd7a`；`cl298_b.py` `ccdf44dc…e7e1`、`cl298_core.py` `a197e7db…2fc6`、`config_b_real.json` `aa750271…9f4b`。
- 读取路径：241 `/home/thsxw/cl131/cl298_womd_port/real_b/`，`cl298_b.py real`。每颗种子先 `check_split("dev", "scoring", unlock)`，再至多构造一次 `H5Truth("dev", h5, cache_v2, "scoring", unlock)`，对每个 dev ego 的唯一 window_id 只调用一次 `get`，取前 30 帧：mask 必须恰为 (30,) 且全真，float64 xy 恰为 (30, 2) 且有限；读完即关闭读取器。构造、调用、完成、失败均写入逐种子审计文件。
- 读取对象：dev H5 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5` 的 ego 组 `center_gt_trajs`、`center_gt_trajs_mask`；缓存 `/home/thsxw/cl131/formal_s20261007/cache_v2`（HEADER `b3beef9b…`）；三颗种子的账本（`formal_s20261006/07/08/ledger`）。评分解锁沿用 CL240–CL290 的三份原件（用途 `scoring`）：`a9b85f65…`（20261006）、`b41769c9…`（20261007）、`861dbfbb…`（20261008）；没有新建解锁或登记绑定。
- 独立参照（同一进程只读，整件摘要先核）：CL259 真实输出 `PER_WINDOW_s20261006/07/08.csv`（`c8f7b5d6…` / `a6c09657…` / `9f40002e…`）与 `SUMMARY.json`（`937d3004…`）；CL290 真实输出三份逐窗表（`0fe2a20c…` / `a646a76e…` / `4bdc91a9…`）与 `SUMMARY.json`（`bd0b169b…`）。用于核对窗口身份、fold、replaceable，以及九对总收益/开关与逐折 chosen。
- 不打开：dev 标签表（不调用 `R244.load_env`）、其他 split、非 ego、留出集、封存集、任何 WOMD 评估真值。e、r、残差与真值坐标只在 241 进程内存；落盘只有逐窗总收益与开关、逐折选择、核对结论和审计计数，无真值坐标、逐帧误差或残差、窗口数 ≤ 4 的组分位数。N6-1se 在 B 中不计算。
- 先于本条（都不读真值）：本机合成测试；241 `cl298_womd_port/v1/` 闭集测试 11 项（ssh_log #502）、B 计时（#502–#503，合成替身真值）、C 计时（#504）、B 合成预演（#506），都不构造 `H5Truth`、不调用 `check_split`、不打开标签表或参照表体。
- 预计：一次运行，三颗种子各一个 `H5Truth` 实例，每颗 `get` 2,915 次（共 8,745 次）；B 墙钟估计约 1.5 小时。服务器上放本条的未编号副本 `/home/thsxw/cl131/cl298_womd_port/access/ACCESS_ENTRY_CL298_UNNUMBERED.md` 供开门；每颗种子独占创建启动标记 `DEV_TRUTH_STARTED_s<seed>.json`。
- 时间、计数、评分门、退出状态与查看：见补记。
