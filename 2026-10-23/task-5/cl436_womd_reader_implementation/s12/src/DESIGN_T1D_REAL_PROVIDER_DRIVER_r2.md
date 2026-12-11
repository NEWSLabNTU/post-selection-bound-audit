# CL436 设计（只提案，未实现、未运行）：真实提供者走完四个阶段、三个种子进程与 joint

依据 CL525 第 3 节 4.4、CL530 第 3 节。代码行号指 dev33（`07f382a5…`）。所有数据都在训练侧：训练侧未来轨迹是训练标签。

## 1 要回答的问题

在正式访问之前，让“真实提供者 + 真实阶段顺序 + 正式进程布局”完整走一次：`--mode real`、带放行、四个阶段、三个种子各一个进程、joint 一个进程。T1 的 24 项只在一个进程里测提供者与放行边界，替身全流程只有合成提供者，两者都没有走过这条路。

## 2 做法

### 2.1 只替换一个生产常量

`--mode real` 唯一不能在训练侧通过的闸门是 `womdr/receipts.py:548`：人群回执必须等于登记的 5,867 / 5,858（常量在 `receipts.py:514-523`）。

- 包外驱动 `t1d_seed.py` 只做一件事：在导入后把内存中的 `receipts.REGISTERED_POPULATION` 换成一份运行前写定、按 SHA 读入的演练人群文件，然后原样调用 `womdr.entry.main`。
- 包里任何文件都不改。
- joint 不需要替换，用原样的 `python -B -m womdr.entry … joint`。
- 我没有选“`--mode standin` 再替换 `select_provider`”：那样会跳过 `seed_main.py:105-106`（无放行即拒绝）、`163-164`（来源元数据核对）和放行在 real 模式下的保护范围（`release.py:76`），恰好是要走的分支。

### 2.2 场景

| 项 | 值 |
|---|---|
| 来源 | `/mnt/evo/thsxw/womd_train/converted_v2/{00008,00020}`，与 T1 相同的两个分片 |
| 选法 | 各分片 `raw_identity.jsonl` 按文件顺序取前 100 个 `sdc_type == 1` 且 `sdc_current_valid` 的场景 |
| 个数 | **200**（访问前人群）。不足 200 即停 |
| 原生失败 | 只登记实际发生的、`IndexError` 且函数为 `find_true_segments` 者（`census.py:11`）。其它异常即停。上限仍是 `floor((C+F)/100)` |
| 未来不合格 | 只用自然发生的，不派生。T1 在这两个分片的 60 个场景里是 0 个，所以这一分支可能走不到。T1 已单独测过它 |

### 2.3 输入：哪些是真的，哪些是替身

| 输入 | 内容 |
|---|---|
| 转换场景、有效位、目标轨迹 | **真实**（训练侧），只经 `RealProvider` 进入读取器 |
| 场景与 SDC 标识、stage-0 对象表、槽位与候选标识、L、占用数 | **真实**：用提供者所绑定的 `window_candidates_stage0_v2.get_candidates`（该文件第 66 行起）从历史帧生成 |
| 缓存里 ego 与上下文的历史张量 | **真实**：清零第 21 帧以后（同 `window_candidates_cl250.py:123-125`）再走原生预处理 |
| 三颗种子的账本预测 | 替身：训练目标加定种子噪声。**不是模型输出**，目的只是让三颗种子过闸，使两两阶段与 S1 跨种子读法都走到 |
| 噪声波、回执、特征、CL429 表、因果标注 | 替身：沿用 `standin/cohort.py` 的生成器与 `rehearse_real.py` 的合成 proto |
| 放行 | 演练凭据。格式与 `make_release`（`standin/cohort.py:877`）相同，另加 `locators`、`annotations`，并把驱动文件列进最终代码清单 |

生成器与放行构造器都用包外派生副本（`patch -o`，附 diff），与补充 11 的 `t11_cohort.py` 同法。生成器的改动只在取值处（`cohort.py:549-617`）。

### 2.4 进程与顺序

```
bash master_t1d.sh                         固定环境；nice -n 19 ionice -c2 -n7；CUDA_VISIBLE_DEVICES=
├─ 准备与运行前核对（独立进程，生成后退出）
├─ python -B t1d_seed.py --config C --mode real --root RUN --release P --release-sha S seed 20261006
├─ python -B t1d_seed.py …                                                             seed 20261007
├─ python -B t1d_seed.py …                                                             seed 20261008
├─ python -B -m womdr.entry --config C --mode real --root RUN joint
├─ 负对照：未替换常量的 python -B -m womdr.entry … seed 20261006，另一个运行根
└─ 核对（只读已存结果）
```

### 2.5 在哪里跑（核对纪律适用说明 02 第 2 版 A 节）

A2 要求“会启动替身进程、或要改动状态的演练”留在本机隔离环境。这个演练两条都占，但它在本机做不了：本机是 Windows，而读取器的环境边界只接受 Linux（`womdr/environment.py:57-58`）；训练侧文件、绑定的 UniTraj 与 ScenarioNet 环境也只在 241。

- **甲（建议）：** 请你给一次点名的例外，在 241 上跑。启动前按 A1 做一次一次性只读的进程表读取并保存；演练各进程的命令行只含本演练自己的路径与模块名；同账号其它任务的守护按什么模式计数，需要它们的负责会话或你确认一次（我没有读它们的脚本）。
- **乙：** 在本机另建 Linux 隔离环境，并复制 200 个训练场景与原生代码。环境不是正式环境，演练的意义减半，而且要另批复制。

## 3 读哪些文件

| 读者 | 文件 |
|---|---|
| 准备 | 两个分片的 `raw_identity.jsonl`；其中点名的 200 个转换文件 |
| 提供者 | 同一批 200 个文件；`/home/thsxw/cl131/cl196_womd_stage0` 的 `window_candidates_stage0_v2.py` 与 `compiled_proto/causal_labels_pb2.py`；UniTraj 源码树中该模块导入的文件与两份 yaml；该模块导入的 ScenarioNet 与 MetaDrive |
| 读取器 | dev33；本演练目录里生成的输入；`/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code` |
| 独立核对 | 同一批 200 个训练文件（按 `rehearse_real.centred_future` 的写法独立重算目标） |

不列目录，只按标识文件里的路径逐个打开。运行前核对配置与放行全文不含 `womd_eval`。

## 4 产物写到哪

全部写在 241 `/home/thsxw/cl436_womd_reader/t1d/`（新目录，独占创建）：`inputs/`（配置、人群、替身输入）、`labels/`、`release/`、`run/`、`negative/`、`out/`。登记照 T1：运行根里的 ACCESS 记录、证据文件与报告。是否另入登记册由审查方定。

## 5 与正式入口差在哪

| # | 正式入口 | 演练 | 位置 |
|---|---|---|---|
| 1 | 登记人群常量 | 内存中换成演练人群 | `receipts.py:514-523`，被 `548` 比较 |
| 2 | 种子进程 `__main__` 是 `womdr.entry` | 是 `t1d_seed.py`，再调 `entry.main`（`entry.py:45`） | 多一个包外模块，列进演练清单 |
| 3 | 评估侧来源与标注 | 训练侧来源、合成标注 | 放行的 `locators`、`annotations` |
| 4 | 真实账本、噪声波、回执、表 | 替身 | 配置 |
| 5 | 5,867 个场景 | 200 个 | 规模由 T2 另测 |
| 6 | joint | 相同 | 无 |

进入 `run_seed` 以后，除第 1 行外走的代码行与正式相同。

**内存替换不会被代码清单发现**（`match_manifest` 只核磁盘文件）。所以驱动与演练放行不得进入正式放行，正式只能用 `-m womdr.entry`。

## 6 运行前写定的预期

1. 四个返回码 0；`run/RELEASE.json` 在；每颗种子恰一条 ACCESS，`provider = real`。
2. `INPUT_STATUS.boundary`：`real_constructed` 1、`real_lookups` 200、`real_annotation_lookups` 1、合成扫描 0。
3. 普查 `prenative` 200；C、F 等于准备阶段独立算出的值；三颗种子的最终名单与摘要相同。
4. 四个 S1 文件 `status = complete`，供体摘要相等，没有失败文件；`windows_aligned` 为真。
5. 真值与账本在读取器内对齐：每颗种子的 `E_mean_mm` 与独立重算之差不超过 1 mm（提供者走 float32；T1 的坐标界是 0.05 m，这里更严）。
6. 所有清单项重算差异 0。
7. 负对照：返回码 4，类别 `population_registered`，阶段 `receipts`，没有 ACCESS 记录。
8. 驱动在 `entry.main` 返回后列出“已载入、但不在最终代码清单里”的包外文件与摘要。**只列示**：用来给报告里“提供者代码在清单核对之后才载入”一条提供实际名单。

任何一项不符即停，不重跑。

## 7 需要批准的

- 本设计；
- 第 3 节各路径的点名；
- 第 2.5 节在哪里跑；
- 脚本写好、在合成数据上跑通并报 SHA 之后，再批准一次运行。

规模与 T1、base160 相近，我估计 30 分钟以内（未实测）。
