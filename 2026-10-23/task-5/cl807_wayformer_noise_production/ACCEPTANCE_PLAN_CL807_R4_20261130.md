# CL807 r4 验收计划

Tier 2 - 判断错误会把错配的输入或不能失败的门带到正式前向，演练前保留全部输出后可重算。
Action: none
写于 2026-11-30 21:18（台北时间）。派发 r4、补充 01 与锁定的 Wayformer 修订 04。[C01][C02][C03][C04]

| 关联条款 | 检查脚本及摘要绑定 | 期待与来源 | 通过例 | 改一个字段的拒绝例 |
| --- | --- | --- | --- | --- |
| 2.1.1 P | `cl807_gates.py`、`cl807_forward.py`。[C05][C06] | 两搜索方法两版零幅四字段保留 S0 字节，含有符号零。[C07] | 跨 128 行切分的 31 槽窗。 | 把首行的一处 −0 改 +0。[C08] |
| 2.1.2 T | `cl807_gates.py`、`cl807_reference.py`。[C05][C09][C06] | 独立 ID 参照核两版实际 adapter 入参、稳定排序、其它字段及窗首尾 S0 摘要。[C01][C04] | 31 槽跨批后按 ID 对轨迹和地图字段。 | 改末位置一位、R 的地图一位或掩码一位。另例将重排后的一个字段留在旧位置。[C08] |
| 2.1.3 U | `cl807_gates.py`、`cl807_reference.py`。[C05][C09] | 实际身份、实验号、幅度序号与 UTF-8 窗号向量逐一相等，N2 每个对象取一次。[C07][C10] | 相同窗号和不同方法的生产向量都与各自独立流相符。 | 把窗号加一。[C08] |
| 2.1.4 K | `cl807_gates.py`、`cl807_artifacts.py`。[C05][C11] | 独立行键、版本、32 个位置标记和真实装批存取相符，含尾批。[C01] | 31 槽、L=6 的 N2 两版及完整搜索行。 | 让 S 的一个字段位置标记停留原位，或把 R 份额作为 S 打开。[C08] |
| 2.1.5 前缀 | `cl807_selector.py`、`cl807_gates.py`。[C12][C05] | 固定候选数对齐 N1 每槽 32 次，N1b 先取 992 次。[C01] | L=40，内侧峰被选且外侧峰未选。 | 将 N1b 的停止序号改为 448。[C08] |
| 2.1.6 伪真值 | `cl807_gates.py`。[C05] | 正式 S0 Top-1 前 30 帧全有效，每窗 J0=0，Top-1 收益非正。[C01][C13] | 逐窗取该颗原生输出作为构造参照。 | 将一窗报告的 S0 误差改为正值。[C05] |
| 2.1.7 构造 | `cl807_gates.py`、`cl807_fixtures.py`。[C05][C08] | 实际最低索引 Top-1，假掩码窗不可评分，+3000/−1000 mm，30 帧后不影响。[C01] | 用模型入口替身和构造窗经过原打分。 | 替换成全零收益评分，或将假掩码返回为完整投影。[C08] |
| 2.1.8 R | `cl807_gpu.py`、`run_cl807.py`、`cl807_forward.py`。[C14][C15][C06] | 两搜索方法及两版共用零幅后的调用、行映射、裁剪和内存编解码，查每行 6×60 xy，1e−4 m 以上调查，1e−3 m 或 Top-1 改变失败。[C07][C01] | 同一输入复现正式 S0，零幅两版逐位一致。 | 把一坐标偏移 0.002 m。[C08] |
| 2.1.9 零幅相等 | `cl807_gates.py`。[C05] | 两版四字段和批边界相同，包含整套 N2。[C04] | 原生、删除和换入的未扰动排序。 | 改零幅 S 一个字段一个位。[C05] |
| 2.1.10 对账 | `cl807_gates.py`、`run_cl807.py`。[C05][C15] | 直接对 2,915 个窗号，正幅 29,150 组按组比较实际 S/R 差异数。[C10][C01] | 同序窗列表与正确重排。 | 交换两个窗号。另例把一个非零对账计数改为零。[C08] |
| 2.1.11 V | `cl807_gpu.py`、`cl807_artifacts.py`。[C14][C11] | 全动作键、输入摘要、批偏移、轨迹、概率、Top-1 与正式账本逐位相同。[C01][C13] | 同窗原动作全批经 V 存取。 | 第一批偏移改一项，或覆盖一个输入摘要。[C08] |
| 2.1.12 B10 | `cl807_gpu.py`。[C14] | 正式测速名单，原生和有至少两个非目标位置的删除。按位见证真实入口和隔离位置参数，最大 xy 欧氏差 ≤1e−3 m，Top-1 不变。[C04] | 固定置换及同步位置参数。 | 向同步臂送原始张量，或把副本参数替换成原生排列。[C08] |
| 2.1.13 全账本名次 | `cl807_gpu.py`。[C14] | 每个本应出现的动作重建摘要相等，距离升序，锚帧无效随后，空槽最后。[C04][C16] | 逐动作原生、删除和换入。 | 让前一有效对象更远。另核无效与空槽前移。[C08] |
| 未列的性质 1 | `run_cl807.py`、`cl807_artifacts.py`。[C15][C11] | 父进程核回执与 R/S 份额，清单工作者按真实文件集验收。防止错版前向与演练回执放行全量。[C01] | 当前六份演练、另有同一模型的全窗门回执。 | 去掉一份门或去掉 N2 的 S 版。[C08] |
| 未列的性质 2 | `cl807_gpu_admission.py`、`cl807_artifacts.py`。[C17][C11] | 经 `/tmp3` 的 1 TB 写后预留、GPU 与证书分时，以及第三颗 10% 中位步时门。防止共享资源受挤。[C02][C01] | 空闲演练卡加新训练基线，有足够写后余量。 | 改一次可用空间为低于写后停止线。[C11] |

验收计划与脚本字节先登记。先执行认证的构造分支，再执行真实数据门。第七闸的其余分析子项记为待完成。[C01][C18]

```claims
C01 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C02 | sha | cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md | 3deaf073ccec6ff6985a6e5f265815269c1157849b69982dfe7f7706ecbae3a3
C03 | sha | cl807_wayformer_noise_production/CLAIMS_SUPPLEMENT_01_CL807_r4_DATA_VOLUME.txt | 01cce742b09b457449e43bd56b10c47fae40149fca864117c29240d91e95aa5e
C04 | sha | cl805_wayformer_amendment_04/AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C05 | exec | cl807_wayformer_noise_production/code/cl807_gates.py | 0ae12f788d8f9d0d5065a931a978a11fa32466948808d36ddf09bc1e761db0e4
C06 | exec | cl807_wayformer_noise_production/code/cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C07 | sha | cl286_noise_controls_execution/SPEC_CL286_v0_3.md | 4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7
C08 | exec | cl807_wayformer_noise_production/code/cl807_fixtures.py | 015209389f0097c333ca114e3b2304e275de20d5e930ecde1fdfc38301b35f57
C09 | exec | cl807_wayformer_noise_production/code/cl807_reference.py | e3bc5b58c3c0bb99ce42671d7865f7152803dc81fcae709babc5d51a4e8d4368
C10 | sha | cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C11 | exec | cl807_wayformer_noise_production/code/cl807_artifacts.py | c73aaa4f75ba9afbee505a574c73f73cf2da162a734e8d1dfddf7e3719f9000e
C12 | exec | cl807_wayformer_noise_production/code/cl807_selector.py | 1e62b5511a3a83316c0495e4b63b37f1e36542f7c365a054d5f98aa85005e779
C13 | sha | cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/formal_complete.json | 8897c29c25f65c56a68738b93ce7ed019e4a31204dc30271bf2cc2613033267a
C14 | exec | cl807_wayformer_noise_production/code/cl807_gpu.py | 95040b976ce95334e4af002abbb6440702356816bb4bcb5a4a8dfd5a8e0923e1
C15 | exec | cl807_wayformer_noise_production/code/run_cl807.py | 1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057
C16 | sha | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
C17 | exec | cl807_wayformer_noise_production/code/cl807_gpu_admission.py | 2c11185d75f614c75baf27c9677149b8be6102068d242529fb684442b6b19a7b
C18 | sha | cl807_wayformer_noise_production/RULING_CL807_STAGE_ORDER_20261130_ADDENDUM_01.md | a476bd8068ccb0124e7098b32934c12369c9076c42ca35463ee7410f97affce4
```
