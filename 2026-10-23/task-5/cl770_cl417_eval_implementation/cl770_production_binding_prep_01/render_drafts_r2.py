# coding: utf-8
"""Carry forward the complete accepted drafts and add the production binding walk."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREV = ROOT.parent / "cl770_real_entry_integration_01"
SU = "cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/"
SCOPE = "cl770_cl417_eval_implementation/cl770_production_binding_prep_01/"
LOCK = "3a365f4908d1edf8ad7fbbff472f7ec65542770e96d7bf7201c9ddd0079de172"

DESIGN = """
## 8. 生产绑定对本设计的实施

旧完整设计的科学规则、两处正对照让步和 S3 确认维持原来源。本轮把未来绑定拆成模型/GPU、纯历史字段自检、同臂联合 F3、独立 scoring、离线核对和终局。模型阶段使用已批准 AutoBot 原权重与生成历史输入。P4 验收需要原登记 cache、CL133 来源、真实历史字段的 T1 投影，以及 CL135、CL143 本来的比较输入。真实 dev 场景反序列化发生在联合 F3 内，独立 scoring 消费仅在两臂 F3 合法通过后进行。等待追加保留暂定，基线两处用途分别限一次，旧 CPU 合成接收与本轮生产草稿分开呈报。[C90][C91][C92][N01]

现场资源检查列 GPU 计算资源、当前显存、队列及绑定 UUID/BDF。正式读前逐臂明确原件、删表、配方、实际平台和训练暴露范围。缺的证据保留待核。具体文件、消费最晚时点和现场检查方法见同交付的 WALK、EVIDENCE 与计划。[C90][C91][C92][N01]
"""
WALK = """
## 5. 生产入口的阶段表

下面是本轮草稿的交接顺序。部署者给出每次只限一项操作的独立批准及 SHA，使用互不包含的专用控制根、读入投影、私有输出根、固定登记。控制记录来自独立审查通过的只读投影，入口的受信发起方提供实件摘要。草稿空值没有现场效力。[C90][C91][C92][N01]

| 顺序 | 实际草稿与进程 | 精确范围、写域与停止点 | 目前证据 |
|---|---|---|---|
| 0 只读探针与预留 | 原日志包装器配 `probe_241_DRAFT.sh`；现场环境与 P6 各自经既有审批采证。 | 先集合同一正式清单的三地证据与 241 保护元数据。探针只采设备汇总，不列其它用户进程。预留输出根和固定登记在首写者前依 P6 独占，核源、解释器、库、设备、空闲算力、显存、预算和挂载。 | 计划与脚本已准备。本轮最新资源待现场。 |
| 1 模型 smoke，每臂 | 冻结 shell 草稿 → `production_entry.py` 父进程 → 受限 worker → `formal_model.smoke` → 原 CL131 模型适配器。 | 读确切模型代码/YAML、候选元数据与已批准权重、生成历史 NPZ。实际 CUDA ordinal 0 由宿主 UUID/BDF 绑定。查严格 load、run、末轮、step、配置、前向重复。用已签期限前台退出，stderr 和原 GPU 记录私有。此相位无 dev 场景、dev cache 或 H5。 | 已静态核源码调用，真实加载和 CUDA 待现场。 |
| 2 P4 身份，每臂 | `identity` 使用单独获批历史字段投影。现场采用原 CL135 check/cmp403，CL131 invariants，CL143 A/B 与原 ledger B128。 | T1 用独立 native 历史字段投影，403 新旧组只取原白名单字段。CL143 保存 A423、B1400、R0/R0'、扰动/跳过及幅度，重复不符停报。扰动变化按原 B10 披露。输出每臂原 native HEADER、包装身份、散列、阶段 stdout 与身份回执。 | 源与数值调用链静态核，历史 403/T1 投影和实证待授权与现场。 |
| 3 B3 和首次读前演练 | 原三 seed 审计或独立获批的同口径盲比较，生成受审 `cl417-production-b3-proof-v1`。在目标机按真实无标签输入与隔离生成真值复核全部消费后路径。 | 先绑定两臂身份、输入、用途、挂载、末阶段依赖及 B3，留独立同摘要回执。合成矩阵仅覆盖旧接受范围。 | B3 的真实历史输入和新的隔离生产路线尚待批准与验证。 |
| 4 联合 F3，每臂 | `f3` 经单臂实件批准，`coordinator` 先验 B3、身份和固定登记，再调用原 A1/A2。 | A1 读 matched 40 条录制的完整场景 pickle，含未来位置。交给资格模块的是 sdc_id、ego 类型、51 帧有效位和锚定时间。A1/身份绑定未过则 A2 无消费。A2 的登记、已花标记与目录 fsync 先于唯一真值句柄。H5 的权威容器摘要来自已批准只读快照，打开前后核文件对象身份。 | 生成场景的原链已有旧接受。本轮真实 A1/A2 准入和正式挂载待核。 |
| 5 独立 scoring，每臂 | 两臂 F3 合法通过后，另一个单用途操作带同臂登记、原身份、B3、真值范围。 | 只开获批 H5 的两个 ego 字段。真实登记先落盘，原 CL131/T6 评分落盘后由 CL169 复用同次缓冲。转换失败保留已花、原评分和 store，独立 `offline_reconcile` 走新局部根，结果交复审。 | 旧目标合成演练已证实基本链，新的实际登记根和生产句柄待验证。 |
| 6 首对与第二对 | `decision` 以原固定支持产生一位决定，独立 `terminal` 验原绑定。 | 追加只启用已事前绑定身份，实际第二候选和先前计划、触发实件绑定后才准。同臂评分/对账与首对同序。等待报告落独立暂定文件，合法不可用与损坏分别按现有规则处理。 | 科学判读继承已确认和旧验收。新生产入口的独立验收待现场。 |
| 7 最后写者与正式封存 | 每步父进程保留子进程退出、关闭原流和 P6 本地保护复核。终局之后 `p6_final` 逐件比对先前所有操作退出和末写者之后的原 P6 对照。 | 已花、部分完成或不清楚的操作都留原证据。任一耗尽、失败或通信不明，不补发已花的读取。正式资料的外发上另走原有复审。 | 最后写者路径静态定位，需实际退出证据与三地凭证。 |

每次的批准、范围清单、资源期限和退出条件须匹配该次具体脚本。显存与计算调度作为各自观察，不用历史样本代替新现场。CL135 403 若须从旧/新真实 H5 生产白名单历史投影，需在本入口外明确授权生产者；新入口读取经批准的仅历史投影。正式权重导入依赖中，AutoBot/基类/公共工具/YAML 与动态加载的 UniTraj 依赖都须固定全摘要。脚本执行草稿本轮只在本机做静态核对。[C90][C91][C92][N01]
"""
EVIDENCE = """
## 4. 新生产绑定的采证交接

以下各行补回原 1–14 号中属于真实入口的部分。固定路径和 SHA 按未来独立签认填入，已证据的旧范围依原摘要继承。[C90][C91][C92][N01]

| 对象 | 采集责任、来源、消费者 | 最晚时点与状态 |
|---|---|---|
| 两臂真实端点、删表与配方 | 单独获批的只读核验读取点名 terminal/run record/lineage 末轮以及登记配置与删表。训练证明绑定身份、初始接受、平台、末轮、步数、全程暴露审核摘要。模型 loader 相比实际 checkpoint 元数据，原生账本标明同臂。 | 模型 load 前材料齐备，真正 loader 出生时记录包和最终权重信息。当前首对角色及原 M_Y 元数据摘要已见前表，实际 checkpoint 路径、哈希和平台对照待授权。 |
| M_Y 完整暴露对账 | 训练审计执行方用范围获批的正式暴露记录和登记保留名单比全部轮次与原顺序，记录每轮计数、异常和对应源码。phase 的输入是审计证明和原件 SHA。 | 评估候选签前，当前仅有旧前 73 行和终态原件的历史范围。 |
| 目标机与 GPU | 原日志包装器留 GPU UUID/BDF/索引、计算利用率、空闲显存。批准的算力范围与期限另证。worker 记录实际解释器包、GPU 绑定、Torch 版本、CUDA/cuDNN、实际模型来源及 forward。 | 加载前现场读，模型进程内保留实际内核环境。上轮 CPU 环境结果是历史。 |
| CL135/CL143 与原生账本 | 原 CL135 从获批公开输入字段投影做 403 比较，CL143 生成原 A/B 组的 R0/R0'、P1/2/3、批位和幅度。原 CL131 产生 T1–T5 与 B128 原生台账。 `Producer` 绑定原记录。 | F3 前。脚本及实现 SHA 现已静态定位。正式 cache、CL133 与 native T1 回退，CL135/403 成员和 CL143 吞吐名单完整 SHA 待现场绑定。 |
| B3、联合审批和真值范围 | B3 独立原表/盲对照审计写三种结果，配对批准与本用途登记由独立签认方发放。A1 原始结果、A2 同批身份、挂载与文件对象证明在阶段内记录。 | 两臂均通过读前 rehearsal 后、第一次实际消费前。真值容器的完整 SHA 沿独立只读证据，生产 reader 用同一只读描述符和当前 file stat 证明；实际两字段的开闭和读次数由阶段保留。 |
| 消费与同臂结果 | 固定登记根记录 claim/started，事后 scope 以私有退出、HDF5 close、原 score/store、T6、对账以及单独的离线恢复材料核对。 | 一次用途在开前持久化，操作结束前保全。若回执与消费状态不明，保留证据待裁定。真实初次执行尚未产生。 |
| 保护与最终可审阅结果 | 各次父进程在工作前读 P6 证据，子/流关闭后验 241 元数据。最后独立的 P6 对照提供同一个三地清单、回执、所有操作关闭及实际终局 SHA。 | 所有科学写者退出后，正式披露批准之前。新包当前实际生成此类正式凭证为零。 |

新增运行参数和用途数据契约见 `FORMAL_BINDINGS_DRAFT.json`。候选历史元数据在 `CANDIDATE_ACCESS_CARRY_FORWARD.json`，其中 null 字段保持待决。材料与证据源锁采用当前包 `PRODUCTION_SOURCE_LOCK_r2.json`。 [C90][C91][C92][N01]
"""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load_file(name, expected):
    content = (PREV / name).read_bytes()
    print(f"{name} observed={digest(content)} expected={expected}")
    if digest(content) != expected:
        raise ValueError(name)
    return content


def write(name, content):
    with (ROOT / name).open("xb") as stream:
        stream.write(content)
    print(f"{name} SHA-256 {digest(content)}")


def main():
    for label, addition, old_sha in (
        ("DESIGN", DESIGN, "6f37a1b055742ef61666e2483ff3719d156919e4af00fb44ffba4e862cd0fad5"),
        ("WALK", WALK, "84d564b91ba800a155157e1668a2e1f066bfe5169d0c94ff21bfc0afeaec84c5"),
        ("EVIDENCE", EVIDENCE, "33d25ebc5d5696b4199e60460aba84b26f24df361c9dbd16d1057fe70183c870"),
    ):
        old = load_file(f"{label}_CL417_EVAL_REAL_ENTRY_DRAFT.md", old_sha).decode("utf-8").replace("\r\n", "\n")
        prefix, base = old.split("```claims", 1)
        if label == "WALK":
            prefix = prefix.replace("演练中的本地模拟登记与当前 runner 没有真实执行入口。",
                          "旧演练的模拟登记仅对应 CPU 合成程序。本轮新增生产入口草稿见 §5。[C90][C92]")
        claims = base.strip().rsplit("```", 1)[0].rstrip()
        news = (f"C90 | sha | {SU}SUPPLEMENT_CL770_PRODUCTION_BINDING_PREP_01.md | 0f5c6e00533ab335f98e24e7b898e3532a145f993890ce36659c1f8e86ad3204\n"
                f"C91 | sha | {SU}GATE_CL770_TARGET_CPU_01.md | 292a38592fa3268f890f72173b9b380e333dfc20661ce7718e5ad4ad263665d7\n"
                f"C92 | sha | {SCOPE}PRODUCTION_SOURCE_LOCK_r2.json | {LOCK}")
        draft = prefix + addition + "\n```claims\n" + claims + "\n" + news + "\n```\n"
        write(f"{label}_CL417_PRODUCTION_BINDING_DRAFT.md", draft.encode())
    write("CANDIDATE_ACCESS_CARRY_FORWARD.json", load_file("DRAFT_CANDIDATES_AND_ACCESS.json",
          "d398b7c6e084274267dce0e2378a1ec03dadefd0c623916f58676ced20fb858a"))


if __name__ == "__main__":
    main()
