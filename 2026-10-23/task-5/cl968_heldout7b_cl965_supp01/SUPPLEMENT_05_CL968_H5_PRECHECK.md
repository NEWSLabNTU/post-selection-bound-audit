# 补充 05（CL968 前提）：用压缩包重转一小批 dev 场景，与现存 dev 场景逐字节对比，演练留出转换的整条链

Tier 1 - 只在 243 的新建临时目录里写，可重做；写错的代价是留出转换在 7b 之后第一次跑才暴露来源或参数问题；恢复途径是删除临时目录后重做（删除由负责人另定，本件不删）。本件不放行任何留出输入的读取或构建。
Action: run
写于 2026-12-05 18:38，会话「留出线7b」。收件方：交付了 `T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP04.md` 的会话「留出H5前提」[C01]。本件补充派发 [C02] 与补充 01 至 04 [C03][C04][C05][C06]，其余各节不变。[N01]

## 0 为什么做

压缩包装着 dev 转换用过的全部 1273 个数据库文件、146 段录制 [C01]，但 10-23 启动转换时传入的 `--dbroot` 与其余参数没有留下记录 [C07]。留出集的场景转换要在 243 上用同一入口、同一环境、同一批压缩包做。7b 之前先用 dev 的一小批把“解开指定成员 → 转换 → 产物”整条链走一遍，与现存 dev 场景对比，就知道这条链能否重现 dev，而不必等到 7b 之后在留出集上第一次试。[N01]

## 1 要做的

1. 选 dev 子集：从 dev 清单里选 3 段录制，至少跨 2 个分片，优先选数据库文件少的；按录制序号记下选择，不打印录制名。[N02]
2. 只解开这 3 段录制在 dev 清单里列出的成员（按清单的确切相对路径，从对应压缩包里逐个取出），放到新建目录 `/mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/dbroot/` 下，保持 `data/cache/<分片>/` 结构。解开的成员数必须等于清单里这 3 段录制的文件数；不解开任何别的成员，不列包内其他条目。[N02]
3. 地图：冒烟报错里缺的是 `data/raw/nuplan/maps/extracted` 下的 `nuplan-maps-v1.0.json` [C08]。在 `data/raw/nuplan/maps` 下只读找到地图来源；若要解开，同样解到 `cl968_rehearsal/` 之下。[N02]
4. 转换：用转换入口 `production_entry.py`（摘要以补充 01 交付记录的为准 [C09]）与 `convert_nuplan` 环境，`--dbroot` 指向第 2 条的目录，其余参数从入口的参数定义与冒烟记录重建，锚点只取这 3 段录制在 dev 锚点清单里的行，输出写到 `cl968_rehearsal/out/`。运行前把完整命令行与重建每个参数的依据写进记录；`nice -n 19`，只用 CPU，脱离终端，留开始、结束与返回码文件。[N02]
5. 对比：把产物与 243 上现存 dev 场景（`data/scenarionet/task_D_dev_anchors_2026-10-23_v1`）[C10] 里同一批锚点的场景文件逐个比摘要。不一致时，解码后逐字段比较，报出不同的字段与个数；不改参数重跑去凑相同，停下报告。[N02]
6. 记录：转换耗时、这批锚点数、运行时的 Python 与 numpy 版本。[N02]

## 2 验收性质（写进你的验收计划，摘要在第一次运行前记下）

- P1 只解开 dev 子集的成员：解开数等于计划数，目录下没有别的数据库文件。应失败的情形：多解一个同分片的非子集成员。[C12]
- P2 转换用的是记录在案的入口与环境：运行时入口文件摘要等于补充 01 交付所记，解释器路径属于 `convert_nuplan`。应失败的情形：换成另一份入口副本。[C13]
- P3 对比能分出不同：同一比较脚本对“同一锚点”的一对给出相同，对“错配锚点”的一对给出不同。应失败的情形：比较脚本对错配的一对也判相同。[C14]

## 3 约束

1. 写入只在 `/mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal/`；不动现存 dev 场景、不动压缩包、不删除任何东西（临时目录留着，删不删由负责人另定）。[N04]
2. 不打开切分清单，不按录制列名；输出继续带录制名过滤与服务器端自检，过滤规则发送前写进脚本并记摘要 [C03]。[N04]
3. 只解开 dev 清单里这 3 段录制的成员；留出集或其他任何录制的成员一律不解开、不打印。[N04]
4. SSH 经包装器 [C11]，先执行 `nvidia-smi` 与 `free -g`；转换期间不占卡。[N04]

交付：报告带声明块并过提交检查，放 `exec_h5pre\`，交付后停下。工程问题在第 3 节约束内自行解决并记入报告；对比不一致属于结果，不是工程问题，照实报告。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900、CL949 与 CL966 派发
```access
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\*
READ   | pc  | T5\cl133_dev_to_241_and_783\*
READ   | pc  | T5\cl82_dev_v1_evidence\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\*
READ   | 243 | /mnt/disk1/thsxw
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal
FORBID | 241 | *
FORBID | 142 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP04.md | 68cd9c7db1335c85b24e16e7dd874902092ca46f5d94b481976fcd778004b5cc
C02 | sha | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 6f94ee19e6f82723218d7af9681f61e89433f55242a25c899a0b17ed09d2b25a
C03 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | eeca5674399e4ea62673f2c488cdad15b843d573044db61884bf293e56466b0a
C04 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL968_H5_PRECHECK.md | 29ede38987f246e3e078fca59f2a76eac734c354fbc3a76465ad2294f811c4d0
C05 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_03_CL968_H5_PRECHECK.md | 07cb1ab9317c980397a95008b763e528ac7b7c2ee48a13c08ebe233f94a5b780
C06 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_04_CL968_H5_PRECHECK.md | 43a35a02a8eaf34adc68138d136dc117498d87785a1e597c3420d262dcb9c0ef
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 44 | contains "--dbroot"
C08 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP01.md | 4911acc3848eba4a7e40389168fe14752767651e1f9c24f489194a5fe3c20db0
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 27 | contains "build_converted_anchor(row, args.dbroot, args.map_root)"
C10 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 101 | contains "data/scenarionet/task_D_dev_anchors_2026-10-23_v1"
C11 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C12 | plan | CL968.P1
C13 | plan | CL968.P2
C14 | plan | CL968.P3
N01 | nocode | 本会话的安排、理由与交付要求；不是对代码行为的断言
N02 | nocode | 要做的步骤，由执行方写脚本
N03 | nocode | 验收性质，由执行方的验收计划落实
N04 | nocode | 约束
```
