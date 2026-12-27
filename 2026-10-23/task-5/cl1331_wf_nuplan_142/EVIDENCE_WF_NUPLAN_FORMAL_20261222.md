# Wayformer nuPlan 留出三颗正式账：证据表

Tier 2 - 若漏记一件，要重跑一颗前向才补得回来 [N01]。
Action: none
写于 2026-12-22 20:53，统筹（Claude 会话）。

|谁要用|要什么|由哪里写下|过了什么时候就没有了|谁来核|状态|
|---|---|---|---|---|---|
|三颗同窗、同动作|每窗的动作键和次序|账内 `INDEX.json`，前向结束前与投影逐窗比 [C01]|不会消失|W4|会留|
|数值环境与开发账相同|卡号、驱动、精度、版本、权重摘要|前向的设备读数与固定值逐项比 [C01]；账头|进程退出|W2 用 100 个开发窗逐位比 [C02]|会留|
|套用时要的输入|六路轨迹、六路概率、首选|每窗一个文件，前向末尾整份读回 [C01]|不会消失|W4|会留|
|证明没碰标签|每个进程打开过的路径|`service/ex/*.opens.json` [C03]|进程退出|W5 [C02]|会留。只看得到 Python 层面的打开|
|一次性登记|access、done、stop、退出码|各阶段自己写 [C04]|不会消失|W3|会留|
|套用和封存|三份账在 241 的摘要与 142 相同|两端各自重算 [C02]|142 清理以后|W1|会留。清理要负责人另批|

没有“取不到”的行。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C02 | sha | T5\cl1331_wf_nuplan_142\exec\checks\accept.py | b94de833ae248a4159df511c8d3fc16bd0be4151e7a20229f03dbf558ec8bc64
C03 | sha | T5\cl1331_wf_nuplan_142\exec\prog\svc.py | c0c986a5a79076fd10e8a49f5ce664aea55c9a95fc7261bcfed83ea4f4dea5b1
C04 | sha | T5\cl1331_wf_nuplan_142\exec\prog\phase142.py | c0535e75a3cff7f2b66f14fb9fd391798ffe13842a80e1d17a4c4280073e427b
N01 | nocode | 分级说明
```
