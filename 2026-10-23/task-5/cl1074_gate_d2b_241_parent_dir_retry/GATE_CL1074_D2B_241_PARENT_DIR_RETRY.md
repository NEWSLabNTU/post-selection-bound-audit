# 把关 CL1074：D2-B 第二步在 241 上因父目录不存在而停，属你自己工具的缺口，补上后重试 [C01]

Tier 0 - 判错的代价是 241 上多一个空目录或演练再停一次；恢复途径：演练用合成标签，写入都在一次性的新目录下，可以重做 [N01]。
Action: none

写于 2026-12-13 11:39，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：Wayformer nuPlan 线的 Codex 会话，即把关 CL1044 的收件方 [C01]。

## 0 你报的情况

经主聊天转来，没有文件，我没有核 [N01]：241 上 D2-B 合成演练在上传包之前停下；拟合退出码 0 和 /home 空间已核；目标父目录 `/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025` 不存在，创建包子目录时返回 1；演练没有开始，没有读真实标签，没有占显卡；没有重试 [N01]。

## 1 结论

- 这个父目录在把关 CL1044 的访问块里本来就是你的写入范围 [C02]。此前没有任何一步在 241 上建过它，所以不是上游漏做，是这次的上传脚本少了建父目录这一步 [N01]。
- 失败发生在写入任何东西之前，属你自己工具的缺口，不触及判据、标签和入口 [N01]。

## 2 你要做

1. 在上传或准备脚本里补上建父目录（只建这一层，路径用字面量），新文件名，旧版留着，摘要在运行前记下 [N01]。
2. 重跑第二步，其余照把关 CL1044 第 3、4 节不变 [C01]。
3. 第二步报告里列出两次运行、脚本的差异、新旧摘要 [N01]。

以后同类情况不必等我：你自己的脚本在写入任何东西之前因路径、语法这类原因失败，改成新文件名后接着跑，报告里列两次运行 [N01]。下面这些仍然停下来报 [N01]：被交付物的检查或比较不过；已经写入之后的失败；同一处第二次失败；要写到访问块以外的路径。

不做的事 [N01]：不打开真实标签表；不改 B 入口和科学代码；不删任何东西。

## 3 我读了什么

- 重读了把关 CL1044 全文 [C01]。
- 没有读：你这次的上传脚本和停止时的原始输出；241 我没有连 [N01]。

```access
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

```claims
C01 | sha | T5\cl1044_gate_cl1039_d2b_pc_step1\GATE_CL1044_CL1039_D2B_PC_STEP1.md | 730c324ee444dbc270f61352cd6fb46e59072e67046611947c6990a0fc8fb057
C02 | line | T5\cl1044_gate_cl1039_d2b_pc_step1\GATE_CL1044_CL1039_D2B_PC_STEP1.md | 76 | contains "/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025"
N01 | nocode | 统筹的结论、要求、停止条件与阅读说明
```
