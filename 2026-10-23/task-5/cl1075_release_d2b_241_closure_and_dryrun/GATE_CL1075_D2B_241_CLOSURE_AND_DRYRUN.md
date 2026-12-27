# 把关 CL1075：D2-B 第二步在 241 上第二次停的原因、整条路径上还没走过的地方、放行空跑后接着演练 [C01]

Tier 1 - 判错的代价是 B 段入口带着没演练过的行去读开发标签表；恢复途径：本件只涉及 241 上配合成标签的 CPU 演练，写入都在一次性的新目录下，可以重做，不打开真实标签表 [N01]。
Action: none

写于 2026-12-13 11:46，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：Wayformer nuPlan 线的 Codex 会话，即写出 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1074_D2B_241_RETRY_STOP_r2.md` 的会话 [C01]。
发出本件即为批准第 3 节 [N01]。

## 0 统筹的错

把关 CL1044 里我写了第二步的准备脚本「全文读过」，却没有核它第 48 行调用的合成标签函数在本机演练里有没有被跑过 [C02][C03]。本机演练的合成输入是另一个脚本造的，这个函数从来没有在这套目录布局里跑过 [N01]。两次停都出在我没有沿实际代码走一遍的地方 [N01]。你两次都停得对 [C01]。

## 1 第二次停的原因

- 冻结运行包里 `policy31/cl1012_r1/labels_r4.py` 的合成函数用相对导入去同一层找 `features_v1` [C04]。这个模块在上一层 `policy31/` 下，同一层没有 [C05]。所以这不是 241 上少拷了文件：在本机的运行包副本里它同样导入不了 [C05]。
- 这个函数只造合成标签；打开真实标签表的函数不经过这一行 [N01]。所以它不影响正式读取，影响的是演练 [N01]。
- 冻结运行包不改、不往里加文件；它在访问块里是只读 [N01]。

## 2 我这次把整条路径走了一遍

我用自己的脚本对本机运行包副本的 48 个文件和包里的 8 个入口文件做了静态导入闭包 [C06][C07]：
- 运行包自己的模块里解析不到的导入共 3 处；上面那一处在演练路径上，另两处在两个本机演练工具里，D2-B 不用 [C07][C08]。
- 第三方库是 numpy 和 torch [N01]。D2-B 会不会走到用 torch 的函数我没有核，空跑时把 torch 能否导入一并看 [N01]。
- 这个静态检查跟不进按名字动态装载的模块，所以它只说明「运行包里没有别的断掉的导入」，不说明整条路径能跑通 [N01]。

静态检查看不到、在 241 上还没被走过的步骤，按次序 [N01]：
1. 合成标签函数本身（修好导入以后），以及它造的表能不能被打开函数接受 [C03]。
2. 特征目录带校验地装载 [C03]。
3. 用正式拟合产出的六份动作表重建动作；六份选择文件、统计模块、Δ 锁这些路径是否都在 [C03]。
4. 特征目录的评估窗表里有没有车日与分层两列 [C09]。
5. B 入口对已加载模块摘要的核对、报告器、比较器、F1 [N01]。
6. 上一次留下的包目录和合成根已经存在；上传脚本和准备脚本都拒绝已存在的目录，所以重跑要换新名字 [C10][C03]。

## 3 你要做

1. **修导入**：在演练的外层脚本里解决，冻结运行包的字节和目录都不动。办法由你定（例如在调用合成函数之前，把上一层的 `features_v1` 按它在运行包清单里的摘要装载并登记成同一层的模块名）。先核：这个模块在 241 的运行包清单里、摘要与清单一致；它给出的两组列名的个数与 241 特征清单的列数一致 [N01]。对不上就停下来报 [N01]。
2. **空跑**（新脚本，不读标签，不占显卡）：在 241 上把第 2 节第 1 到 6 项里不需要标签的部分先走一遍：全部模块的导入、全部要读的路径是否存在、动作表和选择文件的个数、评估窗表的列名、输出目录的新名字不存在。每项打印看到的值和要的值 [N01]。
3. **空跑全过，不必等我，接着做合成演练**，其余照把关 CL1044 第 3、4 节 [C02]。包目录和合成根用新名字，旧的两个目录留着不删 [N01]。

## 4 以后这样分

属工程问题，你自己修了接着跑，次数不限，报告里逐次列出 [N01]：缺目录、缺模块、导入路径、目录已存在、解释器或环境变量、演练外层脚本自己的错。条件是下面几样都没有变：冻结运行包的字节、B 入口和科学代码的字节、判据和数值、访问块的范围；并且没有删任何东西 [N01]。把关 CL1074 里「同一处第二次失败就停」那一条，对这一类不再适用 [C11]。

仍然停下来报 [N01]：
- 被交付物的检查或比较不过（B-1 到 B-8 的任何一项、比较器、摘要核对）。
- 要改冻结运行包、B 入口、科学代码或判据才能过。
- 要写到访问块以外，或要删东西。
- 原因说不清。

不做的事 [N01]：不打开真实标签表；不设解锁变量；不占显卡。

## 5 你要报的

第二步报告里加 [N01]：导入的修法和外层脚本的差异；空跑的输出；每一次自行修复的原因、改动、新旧摘要；`labels_r4.py` 这一处导入缺陷单列一条，写明它只在合成路径上。

报告过门时只因标注被拒，属工程问题：补标注、重过门、留下被拒回执并列出改动行；MISMATCH 仍然停 [N01]。检查纪律 `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C12]。

## 6 我读了什么

- 全文：你的两份停止报告、#7272 的输出与报错、准备脚本、两个启动脚本、启动链、计时脚本、共用库、上传脚本里没有内嵌包的各行 [C01][C13][C14][C03][C09][C10]。
- 部分：B 入口的开头；`labels_r4.py` 的导入行 [C04]。
- 没有读：241 上的运行包清单（本机没有副本）；`d2_dayseries_b.py`、`d2_f1.py` 的全文；241 我没有连 [N01]。本机运行包副本与 241 上的是否逐字节相同，我没有核 [N01]。

```access
READ   | pc  | T5\cl1075_release_d2b_241_closure_and_dryrun
READ   | pc  | T5\cl1074_gate_d2b_241_parent_dir_retry
READ   | pc  | T5\cl1044_gate_cl1039_d2b_pc_step1
READ   | pc  | T5\wayformer_posttraining_ports\policy31
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\*
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
FORBID | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/labels
```

SUPERSEDED-OK labels_r4.py 这是冻结运行包里被调用的那一版，本件引的是它的导入行
SUPERSEDED-OK prepare_d2_b_host_synthetic_cl1044_r3.py 这是上一次在 241 上实际运行的那一版
SUPERSEDED-OK REPORT_CL1074_D2B_241_RETRY_STOP_r2.md 这是该报告的最新一版

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1074_D2B_241_RETRY_STOP_r2.md | b0474803fb3c1fe4b83ab51c58c47e9273bacfa5c7f37e7f42cc8679fbc288f4
C02 | sha | T5\cl1044_gate_cl1039_d2b_pc_step1\GATE_CL1044_CL1039_D2B_PC_STEP1.md | 730c324ee444dbc270f61352cd6fb46e59072e67046611947c6990a0fc8fb057
C03 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1044_r3.py | 48 | contains "LB.make_synthetic(str(FEATURES),str(lab),'noise',966)"
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 192 | contains "from .features_v1 import X_OI_NAMES, X_O_NAMES"
C05 | output | T5\cl1075_release_d2b_241_closure_and_dryrun\CLOSURE_01.txt | regex ^MISSING runtime/policy31/cl1012_r1/labels_r4\.py 192 policy31\.cl1012_r1\.features_v1$ | exactly 1
C06 | sha | T5\cl1075_release_d2b_241_closure_and_dryrun\tools\import_closure.py | 8badbc7f3f44e5519bf8f72ce5214c1e3baea0ab3715323377619e8b2fc5dd11
C07 | output | T5\cl1075_release_d2b_241_closure_and_dryrun\CLOSURE_01.txt | regex ^MISSING_ALL 3$ | exactly 1
C08 | output | T5\cl1075_release_d2b_241_closure_and_dryrun\CLOSURE_01.txt | regex ^MISSING runtime/policy31/cl1012_r1/rehearse | exactly 2
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_chain_cl1044.py | 20 | contains "row['vehicle_day'],row['city_stratum']"
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\RUN_ONCE_CL1044_HOST_CPU_STAGE_CL1074_R4.sh | ccd07d74a10fbc456724f6db57aaef2a9cf73e6d1c07c9adf31f59cd3ebd2555
C11 | sha | T5\cl1074_gate_d2b_241_parent_dir_retry\GATE_CL1074_D2B_241_PARENT_DIR_RETRY.md | 0a302197a4711f3ac1d0b0ac1f80d9192a0bfc29dfc991203d4ece7035186309
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7272_10.4.42.241\stdout.txt | 0ebd9949cc9627d4ad5a009ddf2f9e6a7e2ae85ef9815366d431d0c081f9b699
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7272_10.4.42.241\stderr.txt | 7ef6689ed3de7b81eafaaf4afc63d7534d8fd8822362c20b9e744b58d7310332
N01 | nocode | 统筹的结论、要求、停止条件与阅读说明
```
