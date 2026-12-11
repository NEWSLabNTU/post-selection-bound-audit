# 完成状态

20个motion donors、360条深层选步轨迹、240个校准模型、30个最终risk模型完成。最终隔离、same-K、ordering、veto到native baseline、float32 catastrophic labels等审计全部通过。计算仅在服务器48329CPU；GPU和本机CPU均未用于训练。

SF B/score/risk U分别为+10.684/+10.250/+15.212mm；SF增量85.86%来自一个scene。WF三组均为−5.509mm，主规则五折回退B。本轮未通过双模型标准。

报告和曲线已本地保存。完整450401929-byte结果包已下载并核验172596个成员SHA256，包SHA256为742bf471e274b4de5ffdfa3064af79b567c64ed436b31aa825f25b6ff9af5d45。没有仍在运行的训练任务。
