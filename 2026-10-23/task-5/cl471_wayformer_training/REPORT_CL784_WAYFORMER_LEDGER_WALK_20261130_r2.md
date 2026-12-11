# CL784 Wayformer 正式账本与证书账本只读走查 r2

Tier 1 - 源码路径或模型常数认错会写错实现规格，恢复由规格派发前复核本报告完成。
Action: none

## 0. 派发、范围与状态

已核对 r2 文件的 SHA-256，等于用户提供值与旁置 CLAIMS 记录的摘要，回执末行 PASS [C01][C02]。修订 r10 与签字记录的本机摘要与派发相符。旧路线图把前两颗正常结束和第三颗检查点列为未核或早期读数，下面用更新的执行方读数取代。开发 H5 的既有交付和候选计划并不证明 31 槽账本工具已冻结，未见与本次走查理由冲突的材料 [C03][C04][C05]。

r2 根据补充 01 纠正原 C14 和 17 处同句引用，并增加 #165 的三个种子检查点文本记录。原草稿和拒收回执保留。本次只读训练文本记录、守护状态和原走查已列的源码，没有打开或哈希检查点、H5、场景或标签，没有前向、打分、测速或服务器写入。原 #163、#164 与补充 #165 均先运行 nvidia-smi，原始 SSH 记录独立留存 [C04][C06][C15][C16]。

## 1. 三颗种子（执行方读数）

观察时刻为 **2026-11-30 02:34:05（台北时间）**。补充 SSH 回执 #165 的 stdout 第 2–9 行含守护状态、检查点记录与前两颗终态交叉核对 [C16]。

| 种子 | 守护状态及完成轮数 | RUN_LINEAGE 记录的检查点绝对路径 | 记录 SHA-256 与定位 |
| --- | --- | --- | --- |
| 20261006，v1 | 正常完成 **150 / 150**，退出 0，2026-11-28 07:47:30 结束 | `/tmp3/thsxw_wf/train/formal-s20261006-v1/checkpoints/epoch=150-bddd2883f92674868.ckpt` | `aee1b31ce302…9e3504f3056f`。谱系记录行 151，完整 SHA 见声明 [C17] 和原始 stdout 行 3 |
| 20261007，v1 | 正常完成 **150 / 150**，退出 0，2026-11-28 09:37:49 结束 | `/tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt` | `1ed3f76a4214…585a2f3cd98f`。谱系记录行 151，完整 SHA 见声明 [C18] 和原始 stdout 行 6 |
| 20261008，v1 | 运行中，最新完整记录 **68 / 150** | `/tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints/epoch=068-b38af0583069d4375.ckpt` | `b4fcc441c5ad…b4eba7ce0998`。谱系记录行 69，完整 SHA 见声明 [C19] 和原始 stdout 行 9 |

前两颗 RUN_LINEAGE 的末轮路径和记录 SHA 与各自 run_end_record 的 last_complete_checkpoint 一致，守护均报 finished、退出 0 和 150 轮。三颗选中的记录也各有唯一匹配的 after_save 和 post_complete，均为 passed=true [C16][C17][C18][C19]。

**20261008 的 epoch 68 在 2026-11-30 02:06:31.282201（台北时间）写入谱系记录。** 该时点是 RUN_LINEAGE.jsonl 的末次写入时间。第 69 行是此文件的最后一条完整记录，读取期间文件大小及 mtime 稳定，记录行没有独立时间字段。因此报告的是登记时间，作为检查点发布时间的近似。未查询检查点文件本身，也无法从这些记录得到精确的发布时刻 [C16][C19]。

## 2. 正式账本，按调用顺序

下面的 `CL131` 表示 `cl131_post_seed2_tools/tools/cl131/`。原型与输出结构可以追到旧登记和有摘要的代码。训练可执行件、AutoBot 同名件、Wayformer 评估专用件分别按证据标明。下列没有执行前向 [C07][C08][C09]。

| 步骤 | 代码与调用 | 输入、主机、绑定及状态 |
| --- | --- | --- |
| 1 固定末轮 [C07][C11] | `CL131/ledger.py:202–220` 读 `--checkpoint`、`--checkpoint-sha256`、`--unitraj-root`、`--bound-json`，传给 `model_adapter.load_checkpoint_model`。后者在 85–116 行先核原始字节哈希，再设评估精度和确定性，构造模型、严格加载 `state_dict`，记录 checkpoint、配置指纹和运行环境。 | 原例是 `phase_b/b5.sh:7–14`，241 AutoBot 中间第 48 轮，只是旧实验，脚本同一位置已记录其路径及完整摘要。Wayformer 规划取 142 各颗固定末轮，前两颗末轮路径及记录摘要见第 1 节，第三颗仍在训练，账本部署主机和输入搬运身份未见已绑定证据 [C16][C17][C18] [C07][C11]。 [C07][C11] |
| 2 Wayformer 路由与模型输入 [C06][C07] | `CL131/model_adapter.py:21–59,70–116` 是 AutoBot 专用：加载 AutoBot YAML 和固定源码，39–42 行对对象、ego、地图取 xy，57–59 行直接保存 AutoBot `_forward` 的概率。142 原版 Wayformer `wayformer.py:160–178` 从历史四类张量和中心索引组输入，不作 AutoBot 的 xy 切片；180–182 行开始读标签并算 loss。 | 142 源码及配置见 #164，使用 CL471 已知 UniTraj 树。scorer 无标签路径应看的两个界标是 Wayformer 的 `_forward` 与外层 `forward` 的 loss 分支。现有 Wayformer **训练**路由见 `cl471_wayformer_training/entry/train_entry.py:173–196`，没有在搜索范围找到末轮加载与无标签推理结合的 Wayformer 正式账本适配器或冻结记录 [C06][C07]。 [C06][C07] |
| 3 历史缓存 [C07][C11] | `CL131/cache_build.py:323–365` 固定窗名单、场景清单、provenance、H5、读配置和本原类的摘要。28–54 行对 H5 限定白名单，162–242 行按历史重建 S0、查锚点及槽身份、验证 T1、构造候选。其下游 `native_rows.py:51–80,99–162` 核场景原始摘要、做历史投影、固定来源类和读配置。缓存头和分窗文件在 `cache_build.py:282–318` 写入。 | 按 CL447 Supplement 14 的已存记录，Wayformer dev H5 在 241 的 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5`，记录 SHA **b31ee1e9…b8560**，完整原文见附录中 CL447 报告 15 行。输入逐文件及来源绑定见其 84–95 行。本次没有读取 H5。该 H5 已有构建验收记录，现有 CL131 缓存入口还绑定 AutoBot 读配置和槽布局。未找到用于账本的 Wayformer 缓存头、三颗对账快照与绑定摘要。 |
| 4 动作构造与分组 [C05][C07] | `ledger.actions_for:34–35` → `semantics.enumerate_actions:28–37` → `ledger.run_window:77–99`。具体次序和约束见下文。 | 输入是已按身份和摘要核验的单窗缓存。CL131 原代码有摘要清单，Wayformer 31 槽代码未找到已绑定版本。 |
| 5 六模态与落盘 [C07] | `ledger.run_window:81–106` 预留 float32 轨迹和概率，保存原模态顺序、Top-1、动作类型和索引、输入身份。 `ledger.run_ledger:124–172` 读取缓存头和索引，检查容量，创建头部、每窗一个 NPZ 与带分片 SHA 的 `LEDGER.jsonl`。 | 输入是同一 checkpoint、缓存、绑定工具和指定 packing。旧 CL131 账本头能绑定这些入口身份。未找到 Wayformer 正式账本的已登记输出目录、头部或分片摘要。 |

### 2.1 动作与装批

`semantics.py:17–37` 先验槽 ID 连续非空，再按 **S0 一行、占用槽 D(o) 升序、R(o,i) 槽主序、候选次序为内层**枚举。候选 ID 在 `cache_build.py:225–227` 按 UTF-8 字节顺序排序。候选非空时 `semantics.py:33–36` 要满总槽，所以原样是 **14L**；计划 305 要 **31L** [C05][C07]。 [C05][C07] `semantics.py:40–73,77–104` 排除目标槽，先删除压紧、清尾，再把候选写进末槽，并检查目标和动作集合身份。计划的替换域与动作次序见 304–305 行 [C05][C07]。

`ledger.py:88–96` 用 `for start in range(0, n, batch_size)` 与 `acts[start:start + batch_size]`。147–161 行逐窗处理，广播本窗的地图给实际 chunk 长度。对已正确构造的动作序列，**显式 `--batch-size 128` 得到 r10 §1.1 的连续 128 加余数，无同行补填且不跨窗**，分批这段没有冲突。它不能让旧入口直接生成合规 Wayformer 账本，因为装载仍走 AutoBot，槽动作仍为 14。另，#164 的原模型 YAML 31 行写的是 `eval_batch_size: 512`，r10 §1.1 固定 128；原模型 YAML 默认值不能充当账本批大小 [C03][C06][C07][C09]。 [C03][C06][C07][C09] `ledger.py:137–144` 在头部存 `batch_size`，已有头部不同就拒绝，同注册修订 A4 第 143 行的绑定一致 [C03][C06][C07][C09]。

### 2.2 字段与冲突

`ledger.py:81–82,100–106` 的 `full` 保存每动作全轨迹、概率、`top1`、动作类型／o 槽／i 索引；侧车有窗、槽与候选 ID 和动作后摘要。`xy30` 会在 103 行留下 30 帧 xy，不能满足计划 308 的 **6×60×5** 全输出 [C05][C07]。 [C05][C06][C07] `model_adapter.py:65–67` 以 `np.argmax` 沿原有模态轴取首个最大，返回 int16。142 Wayformer 的 `wayformer.py:80–82,145–155` 生成五参数轨迹和 logits，`wayformer.yaml:7` 定 6 模态，计划 308 定完整 60 帧。其外层 `forward:178–185` 在 loss 路径之后作一次 softmax。原 CL131 适配器的 `model_adapter.py:57–59` 直接取 `_forward` 第二项，所以只把 AutoBot 类替换为 Wayformer 会把 logits 当概率，与计划 308 原文冲突。直接调用 Wayformer 外层 180–182 行又会读标签。未找到已绑定的 Wayformer 无标签概率适配 [C05][C06][C07]。

### 2.3 这条路径的固定量

- `common.py:11–17` 写死 K=14、A=K+1、历史 21、未来 60、评分 30、模式 6。后四个数是共享形状常数；K/A 与计划 303 的 31/32 冲突 [C05][C07]。
- `cache_build.py:20,152,173,182,215,225–227,287` 的 A、K 传到 S0 形状、截断后候选数、占用断言、缓存头；342–359 行固定旧读配置摘要 [C07]。 [C07] `native_rows.py:25–36,99–110,129–158` 绑定旧读配置／来源类并动态构造未截断历史对象。本次没有看到另一个直接写死 14 的来源类参数，依赖仍需模型绑定 [C07]。
- `semantics.py:14,33–36,87–91,103` 和 `ledger.py:23,72–73` 用 A 校验满槽、压紧及候选尾槽。核心账本枚举和写入不固定旧全量动作总数，`ledger.py:38–40,133–138,167–170` 按实际窗和动作数统计 [C07]。
- `model_adapter.py:16,70–82,99–116` 固定 AutoBot 模块身份、YAML 和 seed-2 源码；`phase_b/b5.sh:8–14` 是源主机、种子 2 中间 checkpoint 和旧脚本的显式绑定 [C07][C11]。 [C07][C08][C10] `scoring.py:26–35` 固定评分依赖摘要，槽数经主缓存和动作表传入。下游固定种子、计数和摘要见逐程序表 [C07][C08][C10]。

## 3. 单样本证书账本

**切批器可表达 batch=1，现行可执行链在 Wayformer 上还缺输入与模型适配。** `ledger.py:212` 接受整数且没有 128 白名单；77–96 行会每次取一动作。正式与证书用同窗、同动作、同缓存、同 checkpoint、同精度、full store 时，动作数和形状的检查逻辑依旧；旧槽数与旧读配置断言也依旧。批大小改变 `HEADER.json` 的 `batch_size` 及头部摘要，137–142 行因头部不同拒绝混写，需要传不同 `--out`。分片相对文件名由窗键决定（165 行），不会自动加 packing 后缀；分片 SHA 和索引会按实际输出重算（164–168 行），不预设不同或相同 [C03][C07][C10][C11]。 [C03][C07][C08][C10][C11] `align:185–199` 检查两方缓存头和动作键，不要求批大小相同。 `cl169_store.py:230–245` 将账本头摘要绑定到每个存储，不能沿用旧头的摘要 [C03][C07][C10][C11]。 [C03][C07][C08][C10][C11] `cl137_inplace.py:108–115` 则定义单次相同 batch 的对照，输入 batch 需要和针对的头部一致。r10 §1.2、§2 的跨 packing 完整性检验、证书冻结件、独立结果状态均未找到已绑定实现 [C03][C07][C08][C10][C11]。

## 4. 打分和逐窗选择

1. **入门和读标签。** 单账本 CLI `scoring.py:182–194` 读取一个账本头和一个解锁记录，构造 `H5Truth` [C07]。 [C07] `H5Truth.__init__:55–67` 先过 `common.check_split:56–77`，dev 要 purpose、登记文件已报告的摘要和对应解锁字串一致，过门之后才以读模式开 H5。 `get:69–71` 从窗对应 ego group 取坐标与掩码。 `score_ledger:134–151` 再核 split 和 dev 解锁，核分片摘要后送 `score_window`。这些是代码路径，本次没有构造读取器 [C07]。
2. **float32 落盘，float64 评分。** 账本 `ledger.py:81–82` 把坐标、模态概率留为 float32。标签入口 `scoring.py:69–71` 用 `np.asarray` 保留源 dtype，本次未查 H5 dtype [C07][C13]。 [C07][C13] `score_window:79–92` 只接受前 30 帧均有效的窗，把 xy、概率、标签交给 `_J:74–76`。绑定的 CL100 `ego_scorer.py:106–120` 将三者显式转 float64，117 行当前概率上取首个 argmax，118 行按模态算 ADE；`ade:95–98` 在 97 行先做逐帧 xy 坐标差，再取向量范数，98 行用 `math.fsum` 汇总帧距离、除以有效帧数并换成 mm。J、minADE、per-mode 收进默认 float64 数组（`scoring.py:86–92`）；98–100 行以 J(S0) 减 J(a)，109–119 行形成几何、切换、填补收益及 T6 带相加与相减的残差检查。CL100 源码取自 CL168 已知部署包中的两个确切成员，哈希分别与 `scoring.py:26–35` 的绑定值相同。没有推导误差半径 [C07][C13]。
3. **现已落盘。** `scoring.py:106–121,147–166` 每动作写 `actions.csv`，包括身份、`J_top1_mm`、`D_mm`、minADE、Top-1 及替换分解，另写 `windows.csv` 和 `SUMMARY.json`（159–179 行）。未发现逐动作误差半径列、输出 SHA 回执或失败状态 [C07]。 [C07][C11] `cl169_store.py:51–97` 是另一个单账本复用存储，先收原每模态评分，79 行用 `math.fsum` 得概率加权量，再保存 npz，并非两份 packing 的一体入口 [C07][C11]。
4. **严格正收益、并列和弃权。** 基础 scoring 在 122–128 行把 H 截在 0，但替换非空时 `best_swap` 总填 `np.argmax` 的账本绝对行索引，只有无候选才填 −1。因此有合法替换但最大收益≤0 时，`windows.csv` 仍有候选索引；不能作修订要求的弃权记录。 `cl168_cross.py:167–193` 重查动作数，按槽及候选字节序排（172–178），最大值严格大于 0 才选（181–184），正并列取首行，否则 `None` 即弃权；删除也在 186–193 行作同类门。计划 304 与 r10 §4 的逐窗最佳动作口径在此，与基础 `best_swap` 的存储语义不同 [C03][C05][C07][C11]。
5. **双账本顺序。** 现有 CLI 只有一个 `--ledger`、一个 `--out`，只调用一次 `score_ledger`。函数本身每次处理一份 ledger。同一次已登记访问里先写正式结果与摘要、再计证书、两份各自回执和逐窗最佳动作、误差半径独立记录，这些是 r10 §5A 第 1–2 条的原文约束；`scoring.py:134–179,182–194` 没有这样的入口或事务结构，`cl169_store.py:222–245` 也只收一个账本 [C03][C07][C11]。

## 5. 计划 136 的逐程序清点

[逐程序表](records/cl784_ledger_walk/PROGRAM_MATRIX.tsv) 有 **199 行程序**（另有表头），逐个给相对路径、SHA-256、模型相关代码候选行、同摘要存档清单位置及 Wayformer 版本状态。[逐行原始索引](records/cl784_ledger_walk/PROGRAM_AUDIT.txt) 保留字面值、断言、依赖和行号；候选命中也包括注释，需要按代码上下文判断，不把无命中当作适配通过。摘要清单命中说明这些字节有存档，不独自证明冻结获准。本轮按 [发现清单](records/cl784_ledger_walk/INVENTORY.txt) 点名目录、实际看到的本机版本和 142 确切源码走查，未找到与这些程序对应、已证明 31 槽且有 Wayformer 冻结绑定的版本 [C05][C08][C10]。

| 136 行分组 | 逐程序表的范围，及有判别力的源行 | Wayformer 版本及限制 |
| --- | --- | --- |
| i CL131 工具包与 S0 脚本 | 表中组 131。第 2.3 节列 K、A、固定读配置、固定模型与种子。CL131 A 清单匹配常数、语义、账本、模型适配、来源类、打分等字节。 | 31 槽版本没有找到。原名 `s0_readonly_stats.sh` 也未找到；候选 `phase_b/s0_precision_diff.py` 和 `lw_report.py` 见表，身份未视为等同。 |
| ii 描述、迁移、store、可加性 [C10][C11] | 组 152、168、169、172、176。 `cl152_desc.py:42,51,57,453–457` 绑定 A、AutoBot 汇总和 26／52 分层；`cl168_cross.py:35–47,170–191` 固定两个种子的输入摘要、K=14 和 m，对实际键计数；`cl169_store.py:70–83,230–245` 依输入账本和评分摘要 [C10][C11]。 [C10][C11] `cl172_analysis.py:29`、`cl172_sampler.py:17–25`、`cl172_run.py:21,168–172` 写有 K14、AutoBot 抽样流及旧 L 档；CL176 包内同名副本及 wrapper 摘要在表。 [C10][C11] | 没有找到。 |
| iii 后验脚本和 wrappers [C10] | 组 155、158、160、169。 `cl155_posthoc.py:31–37,49–51` 依 A、固定抽样流和 seed-2 对账；`cl158_posthoc2.py:37–49` 及 `cl160_uncert.py:34–50` 包含 m、槽数和旧输入／对账；CL169 两个 wrapper 以存储替换输入与门，原文件位置和高相关行见表 [C10]。 [C10] | 没有找到。 |
| iv 原位写回及 T3 [C10] | 组 137、143。 `cl137_inplace.py:33,69–87,108–115` 继承 A、存头 batch 检查 [C10]。 [C10] `cl143_t3.py:35,68–88,101–118` 写死 14、423、1400／每批 14 与随机流。 [C10] | 没有找到。 |
| v 策略与转换 [C10][C11] | 组 162、173。 `cl162/core.py:16–25` 固定 K、系统和折数；`features_v1.py:28,52–53` 写死 K 和 o/14 列；`cl173/common.py:9` 与 `convert.py:12–15` 固定 K 和删除行排布 [C10][C11]。 [C10][C11] `REPORT_CL173.md:136–155,185–196` 记载 v1.1 换读表门与摘要前缀。表中原 CL162 代码是明确区分的本机候选版本，不把早期 `labels.py` 当成 v1.1 字节。 [C10][C11] | 没有找到 31 槽版本。本机范围没有独立核对 v1.1 实际部署的完整 `labels.py` 字节。 |
| vi 盲终拟合依赖及入口 | 组 244、253、259、290（含包装中的 `cl240_core.py`、`cl240_run.py` 副本），原路径及不同修订逐一列在表；常数、m、摘要、输入数和层在原始索引中按文件列。原 CL240 根和 F2 入口引用的目录命中路径禁词规则，未开启；使用范围内同名副本和 digest 记录，不推断 F2 实际装载哪个实现。 | 没有找到已绑定 Wayformer 版。F2 的实际可执行入口、绑定指向、原 CL240 独立冻结记录均属于需要但未读。 |
| vii 噪声生产、门和分析 [C10] | 组 286。 `stageA/code/cl286_forward.py:31–36,58–69,135–159` 是固定随机流、实际槽数和旧账本批规则；`cl286_gates.py:41–47,318–332` 固定旧缓存、三种子摘要及 1,647,996 等计数；`cl286_analysis.py:16,148` 的 N1b 抽数和系统，外加多个修订实现及 wrapper 在表 [C10]。 [C10] | 没有找到 31 槽生产、门和分析三者同时带 Wayformer 绑定的版本。 |

本机的 `entry/entry_ledger.py` 和 `entry_v2/entry_ledger.py` 指向 `wayformer_training` 的预算后端（21、189–208 行），`cl447.../remote/s_ledger_tail.sh:3` 读的是空间账本。两类文件均不构成动作账本或 31 槽换入实现。已查看的目录详细到文件列在发现清单。本轮目录检查深度为 CL131 向下四层、其余向下两层，按派发避开受保护路径、SSH 历史回执目录、生成与演练子目录，没有把未扫描处当作空白证据 [C08][C10][C11]。

## 6. 计划 327 标签前验收对照

| 验收项 | 已找到的工具或历史记录 | 是否找到对应 Wayformer 正式版本 |
| --- | --- | --- |
| H5 身份 [C07][C11] | CL447 `code/s14/accept_wf_dev_v1.py:131–156` 绑定回执和输入，Supplement 14 报告 14–20 行存 H5 摘要，173 行记交付核对。原 CL131 `cache_build.py:323–360` 可在给定摘要时验证，本次未执行。 | 构建和身份记录已找到；逐种子评估入口的 SHA 绑定未找到。 |
| 相同锚点 [C07][C11] | `accept_wf_dev_v1.py:173–187,298–319` 查询 20 帧锚点和来源条件，报告 120–152 行记录已对账范围。CL131 `cache_build.py:162–220` 核缓存 T1、中心与 provenance。 | 找到开发构建对账。未找到三颗正式末轮评估缓存的同锚点回执。 |
| 无标签 S0 与动作身份 [C07][C11] | CL131 `cache_build.py:141–242`；`ledger.py:55–74,175–199`；`semantics.py:28–104`。CL447 Supplement 14 第 137–142 行记新增槽和地图字段未对照内容。 | 没有找到 31 槽动作身份和 Wayformer 末轮 S0 的冻结工具／回执。 |
| 列与折表 [C10] | `cl162/features_v1.py:28,52–53`；`core.py:16–25,59–99` 读旧特征与日折。 | 没有找到登记绑定的 Wayformer 列、同一折表及重算后的折计数。 |
| 压紧与置换 [C07][C10] | CL131 `semantics.py:77–104`、`invariants.py:43–138`，CL137 `cl137_inplace.py:51–92`，CL143 `cl143_t3.py:67–118`。 | 找到 14 槽工具，没有找到 31 槽全动作与三颗末轮置换验收。 |
| 7a K=31 与数据依赖常数 [C05][C07][C09] | 登记修订第 148 行命名旧 `cl78_window_counts_v2.py` 和 `seven_a_tools.py`；CL131 `cache_build.py:173,225–242`、计划 310、327 有历史计数与 L 分层规则。旧训练批次数核对不等同于开发窗清单。 | 本派发查找范围内未找到这两个旧工具的可读副本、Wayformer 31 槽全套逐窗计数和数据依赖常数锁定件。 |
| 测速名单摘要 [C07][C09] | CL131 `speed.py:27–61,76–95` 接收窗名单并沿同一 `run_window` 路径，`phase_b/b6.sh:12–14` 的文件是旧探针名单；登记修订 148 行记旧名单由 7a 产生。 | 没有找到本系统账本前向前锁定的确定性测速名单及摘要。 |

本节依据计划表、已存交付与源码，不等同于运行过上述工具 [C05][C07][C08][C09][C11]。

## 7. 前提、缺失与范围扫描

[原始核心行](records/cl784_ledger_walk/EVIDENCE_CORE.txt)、[补充行](records/cl784_ledger_walk/EVIDENCE_SUPPLEMENT.txt)、[CL100 计分源码行](records/cl784_ledger_walk/EVIDENCE_SCORER.txt) 和程序索引记录实际读取路径、文件摘要以及走查所取的行。 [Codex 工具范围原样扫描](records/cl784_ledger_walk/CODEX_SCOPE_SCAN.txt) 从本派发用户消息起覆盖父层工具调用。纪律 v4 对 Codex 指定使用会话自己的扫描，沿用本会话上次的扫描实现并改为本派发的消息标记；共用 Claude 格式扫描器没有拿来解析 Codex JSONL。父层扫描中变量间接路径、工具内部读写和后续本报告生成、CLAIMS 与摘要生成按下表及原始输出补齐 [C14]。

| 角色 | 读取、运行与写入前提 | 支撑的陈述 |
| --- | --- | --- |
| 前提 | 派发 r2、旁置回执，签字和修订 r10、候选计划 136／305／308／327、登记修订 A4／A5 | 0、2–6 节的授权和逐条对照。 |
| 前提 | 既有 #162 及本次 #163 的 stdout、request、meta，两份守护源码、入口和 publisher | 原走查训练状态与记录结构。#163 观察于 11 月 30 日 02:07:55（台北时间） [C04][C07][C12]。 |
| 前提 | 补充 01 及旁置回执、#165 的 request、stdout、stderr、meta 与补充验收记录 | 第 0–1 节范围修订、150 轮的路径和 SHA、第三颗最新完整记录及时间代理。#165 观察于 11 月 30 日 02:34:05（台北时间） [C15][C16][C17][C18][C19]。 |
| 前提 [C06][C07] | #164 读取的三个 Wayformer 源文件，原始 stdout 第 1–319 行、request 和 meta；原 CL131 安全源文件和摘要清单 | 第 2–4 节：模型路由、packing、账本格式、入口和 dtype。#164 为 02:12:21–02:12:22（台北时间）。 |
| 前提 | CL447 开发交付记录与验收源码；CL168 部署包确切两个 CL100 源文件与 CL169 store；CL168 的选择源码 | 第 2、4、6 节：已记录 H5 身份、评分和逐窗选择。 |
| 前提 | 发现清单、逐程序索引、同摘要命中和逐程序表，CL173 报告中的 v1.1 记录 | 第 5 节分组和“未找到”的边界。 |
| 背景 | CL704 路线、CL491 早期门、CL131 A/B 历史报告、CL471 开训报告、上一交付绑定摘要 | 第 0、1、2 节旧读数与环境的来历。 |
| 工具 | research-core、核对纪律 v4、PowerShell、`walk.py`、`program_audit.py`、`program_matrix.py`、`read_scorer_bundle.py`、两份 SSH 只读脚本及包装器、Codex 扫描 | 原始输出从何产生。新写入均位于 CL471 本机目录，SSH 包装器新增 #163、#164 回执并追加本线索引。 |

**需要但未读。** 第三颗独立的精确检查点发布时间，现以谱系末次写入时刻近似 [C16][C19]；Wayformer 正式与证书评估专用配置与冻结码；原 CL240 根和 F2 入口；CL162 v1.1 独立实装文件；现行双账本输出与误差半径实现；逐种子验收与确定性测速名单绑定。两次本机可选背景检索给了不存在的文件名，`rg` 报 OS error 2。所指为不带后缀的旧补充报告和漏写 CL471 名段的开训报告名，保留输出、未用其他路径伪作该文件的证据。已在明确清单中的 CL447 Supplement 14 和 CL471 开训报告仍分别按自身身份引用。CL784 无子代理。没有以缺失项补作已验证事实；**孤儿陈述为 0** [C08][C11][C14]。

**破坏性命令扫描。** 扫描窗口从 Codex rollout 的用户派发开始，截止位置见扫描第二行。人工复核区分了工具调用中真正运行的命令、被查看的源码示例与拒绝规则中的字样。没有执行删除、移动、训练进程信号或覆盖既有交付／已定核对脚本。原走查远端操作为 #163 读守护记录、#164 读三个代码文件。补充 01 的 #165 只读守护 JSON、三份 RUN_LINEAGE、三份预算日志、两份终态 JSON [C04][C06][C15][C16]。原始输出与审阅资料为本机新增；预先写定走查脚本，追加的新工具各自落盘校验和，未改原工具。补充的本机操作为保存新核对脚本、验收记录、生成 r2 和 LF 摘要清单并提交检查。补充的 Codex 父层工具调用单列原样扫描，报告生成及之后的本机提交和摘要复核属于扫描快照之后的人工补项。补充时一次可选源码检索点名了不存在的 entry_runtime.py，保留其工具输出，未用替代文件冒充该来源。完整范围见原扫描和补充扫描，旧稿、原摘要清单与拒收回执保留原字节 [C14][C15][C20][C21]。

[补充 01 Codex 原样扫描](records/cl784_ledger_walk/CODEX_SCOPE_SCAN_SUPPLEMENT_01.txt) · [补充验收记录](records/cl784_ledger_walk/ACCEPTANCE_SUPPLEMENT_01.md) · [#165 原始输出](remote/ssh142_log/0165_10.2.15.142/stdout.txt)。

```claims
C01 | sha | cl784_wayformer_ledger_walk/DISPATCH_CL784_WAYFORMER_LEDGER_READONLY_WALK_r2.md | 968bd994bd83f4690783ed7b8625d0dc9c9ba5898daafe7539da4798c026490f
C02 | output | cl784_wayformer_ledger_walk/CLAIMS_DISPATCH_CL784_WAYFORMER_LEDGER_READONLY_WALK_r2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C04 | sha | cl471_wayformer_training/remote/ssh142_log/0163_10.2.15.142/stdout.txt | 0225fca1c853a1c06a7f710ec44fb4e6a0490e8d5e7777645e0784de2adb0cfa
C05 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "For Wayformer, bind model-specific versions of every frozen program reused by this plan"
C06 | sha | cl471_wayformer_training/remote/ssh142_log/0164_10.2.15.142/stdout.txt | 96bbd8662e8c6b8108b46281074163c8c9fb863d8569c237d2c877624c31a4a1
C07 | sha | cl471_wayformer_training/records/cl784_ledger_walk/EVIDENCE_CORE.txt | 9983049ce81545675e8db6ebc7124d7edcfd4062c56f5a042a87392e2a8d5113
C08 | sha | cl471_wayformer_training/records/cl784_ledger_walk/INVENTORY.txt | be6155ab2a6e316d4086f8f51cdf4a04244b22b786cff569223714641e3b3049
C09 | line | cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 143 | contains "账本把批大小绑定进头部，批次不跨窗口"
C10 | sha | cl471_wayformer_training/records/cl784_ledger_walk/PROGRAM_MATRIX.tsv | c219f79f4362c29feb5b4c1d7fca8fbe481b6df2737f79d2bb57da891a4436ea
C11 | sha | cl471_wayformer_training/records/cl784_ledger_walk/EVIDENCE_SUPPLEMENT.txt | 71f0f01484bf546b7586ba041f1fb1de6b3b54aacee9df82dc35c3e16075ec30
C12 | sha | cl471_wayformer_training/remote/ssh142_log/0162_10.2.15.142/stdout.txt | f7f95e99112b24f0e5fa9157df329699f1556a110aaf5c67f8a1421b94ca6d88
C13 | sha | cl471_wayformer_training/records/cl784_ledger_walk/EVIDENCE_SCORER.txt | 241d9c6e7774408065f055fe0bdc575e162395962dec631770e75d226488ab49
C14 | sha | cl471_wayformer_training/records/cl784_ledger_walk/CODEX_SCOPE_SCAN.txt | f96048c464c0dd4867cf4375c2589b7801dafb15364f7fe42b67bdf20c878fab
C15 | sha | cl784_wayformer_ledger_walk/GATE_AND_SUPPLEMENT_01_CL784.md | cd1564a50c05fb79e31f14582f69a7d336089e2c0275b42a7a34c212673f9039
C16 | sha | cl471_wayformer_training/remote/ssh142_log/0165_10.2.15.142/stdout.txt | 58eef26a14823a1a31630edd532e6a14dd04c4e2faf17a81df606cf6a49fbe4f
C17 | line | cl471_wayformer_training/remote/ssh142_log/0165_10.2.15.142/stdout.txt | 3 | contains "aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f"
C18 | line | cl471_wayformer_training/remote/ssh142_log/0165_10.2.15.142/stdout.txt | 6 | contains "1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f"
C19 | line | cl471_wayformer_training/remote/ssh142_log/0165_10.2.15.142/stdout.txt | 9 | contains "b4fcc441c5ad4c8d6ee9f216722ccf90607b3c58afbda8fb5e3cb4eba7ce0998"
C20 | sha | cl471_wayformer_training/records/cl784_ledger_walk/CODEX_SCOPE_SCAN_SUPPLEMENT_01.txt | 9f4229459c10897aec6ee65a4a3d4738ddb974eaa23bb20b462712ddab2cfdfa
C21 | sha | cl471_wayformer_training/CLAIMS_REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130.txt | 1ddef6931fd5003957fe5382ce14e5759972e489b35a440ac21005499e8bdf89
```
