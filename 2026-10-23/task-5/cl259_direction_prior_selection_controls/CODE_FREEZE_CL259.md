# CL259 代码冻结记录（真值读取之前）

写于 2026-11-18 13:05（UTC+08:00；干跑 13:04:05 结束之后、ssh_log #461 启动真实运行之前（#461 于 13:05:38 开始核对 SHA，真实运行的进程 13:06:37 启动）；本行原写"13:06（本机时钟）"，是估计值，启动后按 241 时钟订正过两次，其余内容未改），执行方 Claude Code。按规格 v1.2 执行：`SPEC_CL259_v1_2.md` `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`；派发 `PROMPT_CL259_v1_2.md` `c37bf5b62f0b30060d8b5fc66dfa17759f01a5f6126401b420c0ed9cd8bf1145`；修订 `AMENDMENT_01_CL259.md` `bffa1dc5…`、`AMENDMENT_02_CL259.md` `2f69d45d…`（均与 `SHA256SUMS_SPEC_v1_2.txt` 一致）。

| 文件 | SHA-256 | 来源 |
|---|---|---|
| `code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` | 被绑定，原样 |
| `code/cl240_run.py` | `59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad` | 被绑定，原样（随包携带，经 `cl253_run.py` 导入） |
| `code/cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` | 被绑定，原样 |
| `code/cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` | 被绑定，原样 |
| `code/cl244_run.py` | `667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702` | 被绑定，原样 |
| `code/cl245_core.py` | `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb` | 被绑定，原样 |
| `code/cl245_run.py` | `8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096` | 被绑定，原样 |
| `code/cl247_core.py` | `4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db` | 被绑定，原样 |
| `code/cl248_core.py` | `2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de` | 被绑定，原样 |
| `code/cl248_run.py` | `c599b5e18785f7e8388db6fb60b10148c2ea14ff4f5ceaf46cd8f209a011c4c9` | 被绑定，原样（只随包携带） |
| `code/cl253_core.py` | `e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2` | 被绑定，原样 |
| `code/cl253_run.py` | `d3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f` | 被绑定，原样（新驱动调用其 `avg_tree`、`bval`、`endpoint`） |
| `code/cl259_core.py` | `1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68` | 新增 |
| `code/cl259_run.py` | `f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291` | 新增（以 `cl253_run.py` 为底本） |
| `code/config_real.json` | `392e105247e283c58a3c09c1e4d751c734b2155f8ff94ace5ded801941f2b4bd` | 新增 |
| `code/config_dry.json` | `a7f0f5ee3ce77653f058e90238a4403d45e9c5688b300531df42c48ea3253659` | 新增 |
| `code/tests/test_cl259.py` | `01e4e1f2a2f42f27933e9c16e5ab393e9047c4593d50c0633a189ef1e1bf3798` | 新增 |
| `deploy_cl259_v1.tar` | `57f46afaf62e989bb6f71807081542364897295fe49ac5ad0f32dcfde9e8641f` | 以上 17 个文件 |

冻结前已完成（都不读真值，不构造 `H5Truth`，不调用 `check_split`）：

- 241 `cl259_dirprior/v1/`（ssh_log #451，2026-11-18 11:39）：合成测试 9 项通过（`tests.log` `a3cfc5a2…`）。
- 同一目录的三系统干跑（替身真值公式与 CL245 / CL248 / CL253 干跑相同），11:39:39 – 13:04:05，用时 1:24:25，rc = 0（`dry_out/SUMMARY.json` `1293b9b5…`，`RUN_CHECKS.json` `d8005555…`）：
  - 规格第 1 节回归核对的干跑版：`B|total|baseline`、`B|total|C|F0`、`B|total|CG|F0`、`B|total|S|F0` 四列逐窗总收益，对 241 上 CL253 的干跑输出 `cl253_swapinfo/v1/dry_out/PER_WINDOW_s*.csv`（`40808c85…` / `30b0fe5b…` / `6292a77b…`），三个系统全部逐位相同。
  - 运行内核对（选出的 (α, λ) 单独成网格、τ = −∞ 时 CG 逐窗等于 C）三个系统通过。
  - 内存中保留的全部动作 Top-1 轨迹 1,684,821 条（0.75 GB）；常驻内存最大 1.84 GB（上限 12 GB）。
  - 干跑里 G_c 对 CL244 真实输出、重算收益对真实标签表的比较不适用（替身真值），驱动在干跑模式下不以它们为中止条件；真实运行时二者都是中止条件。
- 本机（不连 241，不读任何真实数据）：合成测试 9 项通过；用合成的窗口结构与合成账本把 `cl248_run.py`、`cl253_run.py`、`cl259_run.py` 依次各跑一遍：四列总收益与 `cl253_run.py` 的输出逐位相同；打开测试钩子（供体取自己、配对取恒等、子集取全部替换、S⁺ 只留 CL253 的 8 个 λ）时，S_donor、S_perm、S_rand58、S⁺ 的逐窗总收益与出手集合都与 S(F0) 逐位相同；把参照值改动 1e-9 后新驱动以 rc = 4 停下，只写 `REGRESSION_FAILED.json`。

测试钩子：`cl259_run.py` 里有四个只用于本机合成数据测试的开关（`test_hooks`），只有配置里同时写了 `synthetic_test` 才允许打开；`config_real.json` 与 `config_dry.json` 都没有这两个键，钩子状态写入 `RUN_CHECKS.json`（干跑为全部关闭）。

冻结之后不改代码。真实运行只做一次。
