# CL436 设计第 3 版（只提案，未实现、未运行）：真实提供者走完四个阶段、三个种子进程与 joint

取代第 2 版（`ec99d0bfa6b8e92dbc52ee63eccc594950ffa1c9d0b01632f83020d2d8dc4054`）。依据 CL525 第 3 节 4.4、CL530 第 3 节、CL536 第 2 点、CL538 第 4 节。代码行号指 dev33（`07f382a5…`）。所有数据都在训练侧：训练侧未来轨迹是训练标签。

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

### 2.4 进程、顺序与完整命令行

分两次启动，各是一个 bash 主脚本。每个 python 进程都是主脚本的直接子进程，依次运行，任何一个返回码不是预期就停。

三个摘要 `<POP_SHA>`、`<RELEASE_SHA>`、`<NEGATIVE_RELEASE_SHA>` 只有 A 段生成文件以后才有。B 段主脚本写入这三个值的原文，再按整份脚本的 SHA 送审。

两个主脚本共同的环境：

```
cd /home/thsxw/cl436_womd_reader/dev_33
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=/home/thsxw/cl436_womd_reader/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=/home/thsxw/cl436_womd_reader/dev_33:/home/thsxw/cl436_womd_reader/dev_33/cl298:/home/thsxw/cl436_womd_reader/dev_33/frozen:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
```

A 段，准备与运行前核对（不启动读取器）：

```
nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_t1d/t1d_prepare.py --package /home/thsxw/cl436_womd_reader/dev_33 --out /home/thsxw/cl436_womd_reader/t1d --shard /mnt/evo/thsxw/womd_train/converted_v2/00008 --shard /mnt/evo/thsxw/womd_train/converted_v2/00020 --per-shard 100 < /dev/null
nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/cl436_womd_reader/tests_t1d/t1d_check.py before --package /home/thsxw/cl436_womd_reader/dev_33 --out /home/thsxw/cl436_womd_reader/t1d < /dev/null
```

B 段，读取器。预期返回码依次是 0、0、0、0、4、0：

```
nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_t1d/t1d_seed.py --population /home/thsxw/cl436_womd_reader/t1d/inputs/population.json --population-sha <POP_SHA> -- --config /home/thsxw/cl436_womd_reader/t1d/inputs/config.json --mode real --root /home/thsxw/cl436_womd_reader/t1d/run --release /home/thsxw/cl436_womd_reader/t1d/release/RELEASE.json --release-sha <RELEASE_SHA> seed 20261006 < /dev/null
nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_t1d/t1d_seed.py --population /home/thsxw/cl436_womd_reader/t1d/inputs/population.json --population-sha <POP_SHA> -- --config /home/thsxw/cl436_womd_reader/t1d/inputs/config.json --mode real --root /home/thsxw/cl436_womd_reader/t1d/run --release /home/thsxw/cl436_womd_reader/t1d/release/RELEASE.json --release-sha <RELEASE_SHA> seed 20261007 < /dev/null
nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/tests_t1d/t1d_seed.py --population /home/thsxw/cl436_womd_reader/t1d/inputs/population.json --population-sha <POP_SHA> -- --config /home/thsxw/cl436_womd_reader/t1d/inputs/config.json --mode real --root /home/thsxw/cl436_womd_reader/t1d/run --release /home/thsxw/cl436_womd_reader/t1d/release/RELEASE.json --release-sha <RELEASE_SHA> seed 20261008 < /dev/null
nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m womdr.entry --config /home/thsxw/cl436_womd_reader/t1d/inputs/config.json --mode real --root /home/thsxw/cl436_womd_reader/t1d/run joint < /dev/null
nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m womdr.entry --config /home/thsxw/cl436_womd_reader/t1d/inputs/config.json --mode real --root /home/thsxw/cl436_womd_reader/t1d/negative/run --release /home/thsxw/cl436_womd_reader/t1d/negative/release/RELEASE.json --release-sha <NEGATIVE_RELEASE_SHA> seed 20261006 < /dev/null
nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/cl436_womd_reader/tests_t1d/t1d_check.py after --package /home/thsxw/cl436_womd_reader/dev_33 --out /home/thsxw/cl436_womd_reader/t1d < /dev/null
```

两段在 241 上各自的启动行（首条命令 `nvidia-smi`）：

```
setsid nohup bash /home/thsxw/cl436_womd_reader/tests_t1d/master_t1d_a.sh > /home/thsxw/cl436_womd_reader/t1d_a.log 2>&1 < /dev/null &
setsid nohup bash /home/thsxw/cl436_womd_reader/tests_t1d/master_t1d_b.sh > /home/thsxw/cl436_womd_reader/t1d_b.log 2>&1 < /dev/null &
```

- `--release` 与 `--release-sha` 必须写在 `seed` 之前：`womdr/entry.py:50-51` 把它们定义在顶层解析器上。`entry.py:3` 的用法说明写在 `seed` 之后，那一行是错的（没有改代码）。
- 负对照用未替换常量的原样入口。放行绑定运行根（`release.py:139`），所以它有自己的一份演练放行。

### 2.5 在哪里跑

241。CPU、`nice 19`、`ionice -c2 -n7`。CL536 第 2 点与说明 02 补充 01 第 2 点：上面各进程的命令行只含本任务自己的路径与模块名，不需要点名的例外。命令行里出现的任务外路径只有 Python 解释器、`PYTHONPATH` 中冻结的策略代码目录与两个训练侧分片目录。

启动前按说明 02 A1 读一次空间与进程表并保存：`/home`、`/mnt/evo`、MemAvailable 用 T2 的三个阈值。

## 3 读哪些文件

| 读者 | 文件 |
|---|---|
| 准备 | 两个分片的 `raw_identity.jsonl`；其中点名的 200 个转换文件 |
| 提供者 | 同一批 200 个文件；`/home/thsxw/cl131/cl196_womd_stage0` 的 `window_candidates_stage0_v2.py` 与 `compiled_proto/causal_labels_pb2.py`；UniTraj 源码树中该模块导入的文件与两份 yaml；该模块导入的 ScenarioNet 与 MetaDrive |
| 读取器 | dev33；本演练目录里生成的输入；`/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code` |
| 独立核对 | 同一批 200 个训练文件（按 `rehearse_real.centred_future` 的写法独立重算目标） |

不列目录，只按标识文件里的路径逐个打开。运行前核对配置与放行全文不含 `womd_eval`。

## 4 产物写到哪

脚本放在 241 `/home/thsxw/cl436_womd_reader/tests_t1d/`（新目录），日志是 `/home/thsxw/cl436_womd_reader/t1d_a.log` 与 `t1d_b.log`。产物全部写在 `/home/thsxw/cl436_womd_reader/t1d/`（新目录，独占创建）：`inputs/`（配置、人群、替身输入）、`labels/`、`release/`、`run/`、`negative/`、`out/`。登记照 T1：运行根里的 ACCESS 记录、证据文件与报告。是否另入登记册由审查方定。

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

驱动关掉的是 real 模式的一道闸，所以它自己在替换之前用代码强制下面各条，任何一条不成立即退出，不进入 `entry.main`：

- `--root` 的 realpath 在 `/home/thsxw/cl436_womd_reader/t1d/` 之内，`--mode` 是 real；
- 配置与放行全文不含 `womd_eval`；放行 `locators` 的每个路径都在两个训练侧分片目录之内；
- 人群文件的摘要等于 `--population-sha`，并且与登记人群不相等。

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

在哪里跑已由 CL536 第 2 点定了。其余按顺序：

1. 本设计，以及第 3 节各路径的点名（含读 200 个训练侧文件，其中有训练标签）。
2. 脚本写好、在合成数据上跑通并报 SHA 之后：批准 A 段一次。
3. A 段通过、B 段主脚本填入三个摘要并报 SHA 之后：批准 B 段一次。

任何一步都还没有实现或运行。任一项不符即停，不重跑。我估计总共 30 分钟以内（未实测）。
