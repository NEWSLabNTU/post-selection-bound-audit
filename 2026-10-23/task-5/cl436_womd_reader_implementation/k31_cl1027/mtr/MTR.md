# CL1027 甲段技术附表 · MTR WOMD

本表随总报告交付。每个引用的字母或种子编号对应 [证据原文](records/outputs.txt) 中同名分组，组首给出相对 T5 的完整文件名、SHA-256，冒号后为源文件行号。检查程序 [inspect_mtr.py](inspect_mtr.py) 首跑前后摘要均为 f781525ba3bee1faa488a3c94e2f0635af170b7e1b5acb87cbe50a23df73b9c2。原始输出 e05f912ea931531e58dc368bc4d22ece324e2520974a0173de2e59817e48459a。第 0 步与权限按总报告。未发现推翻 CL1027 中 MTR 待查前提的矛盾。

## M1 管辖与缺件

- 设计 [D](../../../cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md) 的 SHA-256 为 e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a。签字 S:9,13–15,19 绑定该设计，排除 §8.6。D:18,155,209 明确目标加 31 个周围槽，候选非空时 31L，规划总体 5,858 窗、3,247 个可换窗。
- D:149,279,302 把逐项复现计划与 WOMD 承接条款留待登记，§10 的直接适用范围是 nuPlan 开发集。在指定的 CL788、CL783、CL829 exec 范围按登记、复现、附录等文件名检索，清单见原始输出末尾，未定位独立 MTR 复现登记及 WOMD 附录。需统筹给出这两件的路径、签字及生效版本，或确认尚待制定。保留未定项。
 
## M2 生产程序与 dev35 对照

06:8–11,18–33,46–47,83–109；07:108–129；08:106–121,217–225（08 为模板）。06 生产程序要求 5,858 窗、3,150,786 动作，formal 窗内连续批量 128，certificate 单样本。这里核的是程序契约，未核服务器实际产物。06 调 T:42,49–51 所引入口。P:14,74–76 与可读范围内 E、K、A 三份副本的 SHA-256 逐份相等，见原始记录。生产环境实际加载版本待各颗 RUN_IDENTITY 复核。

| dev35 输入 I:14,36–50,74–113 | MTR 生产字段与适配 |
|---|---|
| HEADER.json 的 seed、store、cache_index_sha256 | HEADER.json 版本 mtr-query-ledger-1，另含 packing、batch_size、cache_header_sha256（INPUT.json 的摘要）、model、frame、window_order、code、input_producer、scientific_ledger。种子核 side_json.seed 与模型身份。生产写出处也写 scientific_ledger=false，须由各颗运行身份、正式授权与验收记录确认用途。 |
| INDEX.json 的 scenario_id、superset_index、file、sha256、actions | LEDGER.jsonl 每窗 window_id、file、sha256、n_actions；按 ID 联 SELECTION.json 取全集序号，核 HEADER.window_order、INPUT 和分片摘要。 |
| ACTION_IDENTITIES.jsonl 及 a_type、o_slot、i_index | w/*.npz 含 side_json（UTF-8 JSON 的 uint8 字节）、三个向量分别 int8、int16、int32。K:31–40 顺序为 S0、占用非目标槽的删除、按槽再按候选的替换。有候选时满槽，槽 1–31，候选从 0 起。B:135–164、E:100–135 可由 slot_ids、cand_ids、target_id、post_ids 复核身份。side 还含批大小序列、逐行动作后身份摘要与张量摘要、固定窗字段摘要、输入与检查点摘要、packing。 |
| traj、probs、top1，Q:27–30 的六模态 | A:69–88 保存 N×64×30×2 的 traj 和 N×64 的 probs，top1 是原查询序 argmax 的 int16，另存 N×6 的 kept_ids 与 N×6×30×2 的 kept_traj。前三个浮点数组 traj、probs、kept_traj 和 kept_ids 经 CPU 转 NumPy 保留原 dtype。T:254–256 限制模型参数 float32，写出处未强转上述数组，实际 dtype 待一份正式 NPZ 字段头确认。 |
| order_traj、order_probs、order_top1、full_s0 | 同窗分片没有这四键。证书比较只改变装批，不能代替动作换序对照。S0 从原始动作行取，无法核 full_s0 的完整输出。E:23–27,132–135 另带 w_center_objects_world、w_map_center、w_track_index_to_predict，精度随输入，坐标为目标局部米制、历史 21 帧、打分 30 帧。 |

## M3 评估源

B:44–45,91–99,135–164,180–191,216–222,243–251 与 C:1 的缓存窗口名单摘要均为 cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f。构建器按原全集序号保留映射，以历史字段逐位唯一匹配找回 MTR 槽身份，核目标一致。noise_window_index 是 ID 按 UTF-8 字节排序的秩，不能代替全集序号。V:81–112 的场景、SDC、路径摘要与轨迹 ID 计数核对逻辑可沿用；相同窗口名单不足以确认转换文件逐字节相同。仍需核各颗 BUILD_RECEIPT、SELECTION、输入历史源身份与获准的全量转换文件定位表及注释绑定，按正式部署重验身份。这里没有接触任何场景文件或真值。

## M4 行差及次序

D:162,293–298 的拟承接差异为以原 64 查询判 Top-1 和切换，最高分并列取最小查询下标，概率加权 ADE 取全部 64 路，minADE@6 取实际 NMS 六路，切换份额并列 Top-1 终点位移。正式、证书两套装批的身份与比较需保留。Q:66–81 的六模态共用路径与换序对照不能直接套用。J:233–242,279–306 的噪声依赖移到另一次访问；W4、W2 是派发目标，其他读法包括投影符号、端点附表、证书范围、门槛和降级均须以 MTR WOMD 正文确认，暂不能逐行断言适用或排除。可先演练 64 路与六路故意不同的合成例，真实签发还缺 M1、M2、M3 所列材料，无法从现有资料估算等待时间。

前提索引为 M1 → D/S，M2 → 06/07/08/T/P/E/K/A/I/Q/B，M3 → B/C/V，M4 → D/Q/J 与 CL1027 §1、§5。工具及背景见 [命令记录](records/commands.txt)，仅本机。
