# DenseTNT WOMD 机制读取走查

2027 年 1 月 1 日 · 单格读前稿 · CL993 原保管岗

本稿供负责人和主线总表（二）审阅，不构成真实读取许可。采用主件第五版和补充 01、02 第九版、03 第十六版及其优先适用的附页、04 第五版。保留三颗的正式 F0-29、原折、原判据及已验收的六工人计算。只使用本格目标。首轮 T1 的权限不沿用。

## 实际入口和命令

在 241 原域，[原持件端](<../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/issue_f029/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py#L892>) 以当次受理中的原解释器和程序绝对路径执行。按原配置禁止进程转储。只传原持件端继承的只读句柄，顺序是当次授权、原定位、三颗各自的首读种子记录和动作记录。

```sh
"$PYTHON" -IB -X utf8 "$PROGRAM" --retained-owner \
  "$AUTH_FD" "$LOCATOR_FD" \
  "$SEED06_FD" "$ROWS06_FD" \
  "$SEED07_FD" "$ROWS07_FD" \
  "$SEED08_FD" "$ROWS08_FD"
```

[整包清单](../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/issue_f029/SOFTWARE.tsv) 以本格 70 件为准。入口为 `29n/next_n/launch_dense.py`。父端用 `accept_parent` 受理，子进程用 `run_accepted` 执行。涉及目标的读取只发生在这一个子进程中。数值工人只接分块。

## 读入和核回

1. [计算入口](<../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/issue_f029/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py#L192>) 先按旧核准程序建立无标签轴、三颗菜单及候选。由 [acquire](<../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/issue_f029/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py#L820>) 将原定位绑定到相同轴、自车和锚点。三颗按 20261006、07、08 原序使用各自的 seed.json 和 actions.jsonl。先核原折、场景、资格、有序菜单、原抽号及三个独立容差。
2. [首读对照](<../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/issue_f029/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py#L782>) 用同窗的 W1 和 W4 分别对回 S 和 N6。CG(F0) 和 C 分别从其原总量扣 C_eval。S 用原动作与弃权位，缺失的门位不能由增益反推。原增益判门，保留几何独立核对。
3. 通过原 `provider24.read_world` 按原序只扫一趟，三颗共用 5,858 个窗。每窗只取一次原 30 帧目标及有效位，须全部有效。先减原点，再按原航向旋转，换算为局部毫米。目标仅驻内存。原 2,000 抽取同一抽样序列的前缀，三颗按场景配对，沿原规则汇总。
4. [正式写回](<../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/issue_f029/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py#L665>) 只在原 `once/` 下进行。保护投影 `windows.json` 按颗留有符号增益、动作和门、折号、实际位移长度和距离以及补充 04 两问的既定字段。回读相符后才交 `summary.json`，访问记录为 `access.jsonl`。无目标坐标、逐帧误差或逐窗外发。

保留原失败记录。摘要不符即停，开读后异常即报告，禁止重新读取。结果的成立以原实际退出和写回为准。具体核收项见[本次清单](EVIDENCE_DENSETNT_WOMD_P12_20270101.md)。
