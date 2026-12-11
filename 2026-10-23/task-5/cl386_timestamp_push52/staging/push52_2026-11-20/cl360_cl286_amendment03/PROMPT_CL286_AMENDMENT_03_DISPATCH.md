# CL286 修订 03 的执行派发（给 CL286 执行方会话）

审查方派发，2026-11-19（UTC+08:00）。

- 不要使用 workflow skill、子代理或多代理编排。
- 不读任何真值，不打开开发集 H5，不向访问日志追加。
- 本派发在正式预检通过（或失败）后就结束，不开始真值阶段。

## 读什么

先核对 SHA-256，任何一个不符就停下报告。路径都在 `D:\Codex\2026-10-23\task-5\` 下。

- 用户裁定，桌面门槛：`cl360_cl286_amendment03\RULINGS_2026-11-19_2039_desktop_free_space.md` — `f59ea81d6127f3fecf3df6ba3cb0dc85480be378188196b42038a376e02e6fc6`
- 用户裁定，CL168 许可区间（即 `cross_permitted.authority` 的依据文件）：`cl359_rulings_cl168_permits\RULINGS_2026-11-19_2037_cl168_permits.md` — `8ed97f179d0f9b4b34a5a9f1c42e370703fdee7273abb81cfd988e24d5d9ff78`
- 审查方对修订 02 的把关：`cl358_gate_cl286_amendment02\GATE_RECORD_CL286_AMENDMENT_02.md` — `d223d798f09685f284526b80594ca5e220b56496d83efc379862c2f243f82cb4`
- 修订 02 的派发：`cl351_cl286_amendment02\PROMPT_CL286_AMENDMENT_02_DISPATCH.md` — `7571cf9f9672af5e459c17f4ed511b1fcd9e4ffc3f81b66023e979f49b0f8c43`
- 你的修订 02 冻结记录：`cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_02.md` — `5711e3736cbe2147aa46e6e670109d6908621b516ea49e532d3331efe104b0e3`
- 你的修订 02 回报：`cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_02.md` — `313c355398d80bf9c2827a590b557c50074b4d347c59304074723cdfb1a6a20a`
- 绑定文件草稿：`cl286_noise_controls_execution\BINDINGS_CL286_TRUTH.json` — `aed3929be452588174ab7cf649d1f7e7296acbde3cbdbe93d82f66086f3f4f51`

## 为什么改

修订 02 的桌面检查套用了 241 `/home` 的 1 TB 门槛（`cl286_preflight.py` 72–74）。桌面 D 盘总容量约 652 GB，正式预检必然在桌面端失败。这是审查方派发 M2 g 的措辞错误所致，不是你的实现错误。

用户已裁定：桌面门槛为 80,000,000,000 字节；241 的 1 TB 门槛不变。

## 范围

**只改这些文件：**
- `cl286_controller.py`、`cl286_preflight.py`；
- `cl286_runtime.py`：只改部署包的文件名常量；
- `config.json`：只新增 `desktop.free_bytes`，并在 `access_authorities` 中追加三项（见 R4），原有键值都不动；
- `tests/` 下的文件。

**修订 02 派发"范围"一节列出的不改项，全部照旧。** 包括：分析模块、构造算例、外置文件、研究辅助模块、冻结文件、封存预测、15 次访问预算，以及 config 里已有的 1 TB 门槛。

## 要做的修改

**R1 桌面门槛。**
- `config.json` 的 `desktop` 段新增 `"free_bytes": 80000000000`。
- `desktop_checks` 改用这个字段。
- 241 上的所有容量检查仍用顶层的 `free_bytes`（1 TB）。
- 判定：可用空间不低于门槛即通过，正好等于门槛也算通过。

**R2 生产运行也做桌面检查。**
- 生产模式的控制端 `main` 在建好本机证据目录之后、检查正式日志与第一条远程命令（`nvidia-smi`）之前，对同样三个本机位置做可用空间与可写性检查，门槛用 R1 的字段。
- 不做电源查询。
- 可写性的探针文件只建在本机证据目录内，用后删除。
- 不通过即停：写 `desktop_failure.json`，不发出任何远程命令，正式日志不变。

**R3 改名为修订 03。**
- 新部署目录 `amendment03/`、新部署包 `amendment03_deploy.tar`、新冻结记录 `CODE_FREEZE_CL286_AMENDMENT_03.md`。
- 代码中所有写死的 `amendment02` 字样都改为 `amendment03`，包括：
  - 日志去重键 `CL286-amendment02/…`；
  - 报告的标记注释；
  - 冻结记录文件名；
  - 包路径；
  - 部署包名。
- 日志条目标题改为"CL286 修订 03"。
- 不覆盖、不改动 `amendment02/` 及其记录。

**R4 绑定文件与依据。**
1. 把 2037 裁定原样复制到 241 的 `/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/`，核对 SHA。
2. 写新的绑定文件 `BINDINGS_CL286_TRUTH_v2.json`，同时放在本机与 241，不覆盖旧草稿：
   - `freeze_sha256` 为修订 03 冻结记录的 SHA；
   - `files` 增加一项，指向上述依据文件的副本；
   - `cross_permitted` 写作 `{"authority": "<该项的键名>", "rho_D": [6, 2455], "st": [6, 2455], "ts": [6, 2455]}`。
3. 其余各项照草稿，并重新核对每个 SHA。
4. 写 `BINDINGS_SOURCES_CL286_v2.md`，逐项写明出处。
5. `config.json` 的 `access_authorities` 追加三项：2037 与 2039 两份裁定（SHA 照上面"读什么"一节），以及本派发（SHA 由你在本机计算）。三份都原样复制到 241 的 `amendment03_authority/`，并核对 SHA。这样日志条目的"依据"一项会列出它们。

## 测试

全部写入 `ACCEPTANCE.json`，逐条记断言。

1. 修订 02 的全部断言（1,155 条）重跑并通过。期望值只在 `amendment02` → `amendment03` 的字样处变化，逐条说明。
2. 预检，桌面可用空间低于 80 GB：在远端启动之前停止。桩 ssh 没有收到任何调用，写出了 `desktop_failure.json`。
3. 边界：可用 80,000,000,000 字节时通过；79,999,999,999 字节时停止。
4. 生产，桌面可用空间低于门槛：在 `nvidia-smi` 之前停止。桩 ssh 没有收到任何调用，正式日志（测试副本）的 SHA 不变。
5. 241 的容量检查仍用 1 TB：用夹具断言远端检查拿到的门槛等于顶层的 `free_bytes`。
6. 许可区间 [6, 2455]：计数为 5 和 2456 时停止，计数为 6 和 2455 时通过。

## 重新冻结与部署

1. 部署到 241 的 `amendment03/`。首条远程命令是 `nvidia-smi`。
2. 写 `CODE_FREEZE_CL286_AMENDMENT_03.md` 并签署。内容照修订 02 冻结记录的各节，另加：
   - 与修订 02 逐文件、逐函数的差异；
   - 两份裁定；
   - R2 的检查位置。

## 正式预检

用修订 03 的冻结 SHA 与 `BINDINGS_CL286_TRUTH_v2.json`，在两端运行 `--preflight`，做完修订 02 派发 M2 的 a–j 全部各项，包括 h 的全规模合成彩排。

修订 02 派发对预检的约束全部照旧：
- `nice -n 19`、单线程 BLAS；
- 训练 epoch 超过 30 分钟即停止彩排；
- 输出不取回本机；
- 正式日志前后 SHA 相同；
- 不碰任何其他进程。

**预检失败时：**
- 任何一项失败，就停下报告，不改代码后重跑。
- 只有操作性问题（例如目录权限）可以写明原因后重跑一次。
- CL152 或 CL168 在合成数据上触发写前停止，照修订 02 派发的规定记录。

## 不变的规则

照修订 02 派发"不变的规则"一节：
- 不读真值，不开 H5，不追加正式日志，不跑新的前向；
- 不动封存的预测与已有记录；
- 241 上的各条规则照旧，首条远端命令为 `nvidia-smi`，不用 sudo，不碰其他进程，只在本任务目录里写，只删本任务自建的临时文件；
- 写进文件的时间取当时的时钟。

预检通过后，不写任何"可以开始真值"的话。真值阶段由审查方在第 52 次推送之后另行派发。

## 回报

在 `cl286_noise_controls_execution\` 写：
- `REPORT_CL286_AMENDMENT_03.md`
- `SHA256SUMS_CL286_AMENDMENT_03.txt`
- `PREFLIGHT_REPORT_CL286_AMENDMENT_03.md`：两端 a–j 各项的结果与证据；彩排各角色的时长、峰值内存与写盘量；15 次访问全程时长与峰值资源的估计；预检目录在 241 上的路径，以及待删除文件的清单。

回复里给出：
- 冻结记录、部署包、新绑定文件及其来源说明、两份回报的路径与 SHA；
- 改动过的文件及其新旧 SHA；
- 测试清单与结果；
- 预检各项的结果；
- 与本派发不符之处。
