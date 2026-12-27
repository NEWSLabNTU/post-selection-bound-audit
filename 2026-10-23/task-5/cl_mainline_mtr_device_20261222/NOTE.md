# MTR WOMD 跨机数值复核与接续条件

Tier 1 - 不同设备、数值精度和分批对论文读数的影响需要分别识别。
Action: none

2026-12-22，台北。依据本机已交付清单、汇总和本轮约 00:47 的两份现场记录。**保留 139 的 08 C 和两个顺序对照原进程。** 241 已经完成 06 的同精度顺序对照，仍缺新配置下 07、08 在两机 GPU0 同例同布局的实测。把后半段移往 241 会把设备、驱动与场景顺序混在一起。只移顺序臂也会混入机器差异。本文不签发任务、不读取真值或逐窗件。〔[C01][C02][C20][C33][C34][C35][C40][C41]〕

## 可比性分三层核对

**设备与资源，现场采样。** 两卡都是 RTX 5090。139 GPU0 空余 824 MiB，利用率 93%，241 GPU0 空余 21,956 MiB，利用率 3%。两机驱动分别绑定 `580.105.08` 和 `610.57.04`。241 同期约三秒内平均仅空出 0.76 个逻辑核，DenseTNT T1 与 NDPNet 三路均增加了 CPU 时间。采样时刻略有差异，不能把一次显存差换算成提速倍数。〔[C01][C02][C03][C43] 1–4 [C44]〕

**静态清单，逐项复算。** 用 241 的训练校正清单与 139 的固定环境核对，按相对路径匹配，再比较 SHA-256。两颗第 40 轮权重均相同。Python 二进制相符。351 项中 319 个运行库及两个模型扩展相同，含 cuBLAS、cuDNN、Torch、注意力和近邻扩展。余下 30 个系统项在另一清单中找不到同名项，实际差异数未知。每颗另核 117 个模型与配置文件，全部相同，两项扩展重复出现，去重共 436 项。此处只能确认列出的文件。〔[C04][C05][C06][C07][C08][C09][C10][C11][C12] 18–19 [C13] 3 [C42][C43] 5–9〕

**实际执行。** 新路径要求 Torch 2.11.0+cu128、CUDA 12.8、`highest`，矩阵乘和 cuDNN 均关闭 TF32，启用确定性算法，关闭自动试选算法。241 训练校正走训练输入，不能充当开发集复放。139 的 08 预核对到 336/336 项同字节，07 的历史 `libnss_sss` 与现件不同。07 单库例外限定了路径、源摘要及加载时的映射检查。旧停机原因仍有不确定性，不推定数值等价。〔[C14] 96–136 [C15] 64–107 [C16] 81–97 [C17] 81–98 [C18][C19][C20][C43] 10–11〕

## 三个可区分的数值问题

1. **跨机、旧设置、相同分批。** 旧 08 在 139 的正式输出与 241 GPU1 零幅重建按原窗顺序、动作键和分批比较，两个区段 [4500,5250)、[5250,5858) 共 1,358 窗，697,732 个动作，正式分片逐位一致。限定 `medium`、允许 TF32、原批上限 128。另一个零幅对照比较 N1 与原生行，730 窗中 119 窗未过。两项比较对象不同。另一次追核 64 窗仅 12 窗有完整动作键顺序证据。旧 08 单行跨机核验涉及 139 与 133，不能传递到 241。〔[C21][C22][C23][C24] 187–210 [C25] 40–42 [C26] 19、32–35 [C27] 19–22 [C43] 12–15〕
2. **同机、精度或分批改变。** 139 的 07、08 诊断共 4 个指定窗和 64 个抽样窗，合计 38,550 个动作。每个动作取 64 路前 30 帧最大的单坐标绝对差。下表按原统计列复算，“六路改变”含顺序改变。各列是动作数，末列单位 mm。这里没有测出跨机误差或 W2 的变化。〔[C28] 158–166、173–194 [C29][C43] 16–19〕

| 比较 | 超过 1 mm | 首选编号变化 | 六路改变 | 最大坐标差约 |
|---|---:|---:|---:|---:|
| FC，最高精度原批与单行 | 25 | 0 | 0 | 237.511 |
| FF，原批最高精度与旧精度 | 38,550 | 389 | 1,464 | 2,529.369 |
| CC，单行最高精度与旧精度 | 38,550 | 398 | 1,479 | 2,524.115 |

3. **数值放大位置。** 06、07 各取三例，保持上游不动，只让单行在第一次出现差异的动态地图候选层用原批候选，最大坐标差由约 24–539 mm 收到每例均小于 0.065 mm。支持这六例中离散地图选择放大了前段微小差异。不能推及未查样本、08 或驱动变化。即使首选编号不变，选中轨迹的坐标仍可能改变。〔[C30] 1–10 [C31] 5–15 [C43] 20〕

## 决定与可推翻条件

**保持现有顺序。** 08 O 可在 08 C 运行时按现场条件启动，08 O_CERT 需 C 交还。07 提前并行仍须 08 O 已核收、08 O_CERT 未启且 C 在运行。原程序从 2,250 窗起到 3,000 窗前按段尾扣至 1,676,084 个动作，保守余量为 3,150,786 − 1,676,084 = 1,474,702。仍达到原批臂的 540,000 门槛，低于单行臂的 1,800,000 门槛。此时尚未入场的 07 单行臂要等原 C 和 08 两臂成功交还。段界是排程条件，不代表任务完成。07 C 旧退出 1、末态未知保留，07B 只核既存内容。〔[C20][C33][C34][C36] 15–38 [C37] 79–93、108–152 [C38] 115–139、164–203 [C39] 108–151 [C45][C46]〕

**若以后重议分机。** 先排除原令与新令同时生效。按当前颗、同一权重、同输入张量、同动作顺序、相同批长及真实尾批分开做 F 对 F、C 对 C。沿用每颗每臂 32 窗、11,603 动作、存储字段逐位核对、两个负对照、核验与生产同进程同卡及末槽同输入检查。对齐轨迹坐标后还可检查两台机器的单行减原批差是否一致。小样本通过仅支持该范围。缺少原域许可和实测时不发起新前向。〔[C20][C32] 20–22 [C33][C34][C35]〕

**论文边界，推导。** 同一个已选动作，换机前后 ADE 的绝对变化至多是两条输出轨迹的逐帧距离均值，由反三角不等式逐帧求和即得。若两臂选择也改变，必须比较各自最终实际输出或另界定改选效应。只看共同动作的坐标差，无法保证重新拟合、过门和选取动作后的 W2 稳定。上面的校验不解锁科学读取。

[复算程序](check.py)与[输出](CHECKS.txt)只用已交付文件。下列 T5 指本机项目根。〔[C42][C43]〕

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\split139_0047.out | d490ade871dba4c90367a21b489519823041ebc5a1404fdda40387c052dfac55
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10407_10.4.42.241\stdout.txt | 53944abd275c10bb9231628144f425ad19a29ebb84b79c08c072612d942a4ac7
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s08\supervisor.py | b6eb18d2737e4740d807b4aec73bc5cfaf4b8eb4d057ea59a280d1011dd267b1
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\env.sha256 | a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\training\libraries.json | 281ce751432e04e624db21d6c22a4deb477618770af5faca59c2de240375f209
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\training\p07.grant.json | 823ba9a82713c38d488862f57eec0d0a9c46802e1f652050811e076b82e0bd74
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\training\p08.grant.json | 9c2af1817137e833457f22f9eedb5ae345717b9466e029ccc2c64fbdebf9fa3b
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\training\candidate07.json | bc07af18999194f9357605f4bc925b7642d93201de9cfa178e9dd4c292aeef94
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\training\candidate08.json | 918e7bea87762c3908f4d1a02262c9c0346c5ba8c8dc57e008172f394434d81d
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_08_s0708_files.txt | 939dcc9c80d1ebd78709f2752f7942422eb4ef7271d7cb755cbbe1cff87f7c32
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9630_10.4.42.241\stdout.txt | 85cc2245d442a12012950f87be8bbf2dc5c7c7ffa702d90887664cb1b2a49f9f
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\pair139.py | 893cebef79735e4ac42b1b523a80800e4f83040c0ae02323acdf7b1501db25a9
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s08\highest_order.py | adaebb598c173997a1c0908be6d862936bd73f9344f7a3056078305973970ad7
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review7\code\model241.py | bd91c108859defbb716818ef7ee70eae2b91f7168656ce690351d4f0ac5590cb
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139_family07.out | 0676337169df84bf91a71c911ab109c01f0513c2de9eb34ca9a1f8ddc3c53f49
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139_env08proj.out | 482f5d8b0b8d7cff9bd8e37a2db2680bf1ffcb01eadf89016f5b289f7fcc27ba
C20 | sha | T5\cl1330_keyan10\mt\primary30\DELEGATED_139_07.txt | dc28ebd88e3679069a7650e3253ee435fbfde376ea799193b639ddcffb218802
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__HEADER.json | d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8
C22 | sha | T5\cl1234_mtr08_r_diagnostics\SEG_VERIFIED_s08_4500_5250.json | f03ce24f550e395818f1f9453b4b8680a7b7ef15d0727fa7d31d86062f5dbe1e
C23 | sha | T5\cl1234_mtr08_r_diagnostics\SEG_VERIFIED_s08_5250_5858.json | 9b30dd5de7e735f2bb8d2b468e2483f4f57d790a125ccf80f6b0b80e925e17f3
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12
C25 | sha | T5\cl1239_mtr_position_length_241\REPORT_CL1239_POSITION_LENGTH.md | ac5db3ad6c49aa1c133460cfdd436bddd3334619f81651f893d9ec66ee103c7c
C26 | sha | T5\cl1242_mtr_womd08_step1_binding\REPORT_CL1242_CL1239_NOTE_CL1240_HOLD_r2.md | ba55fd804612256664c37f420feed6a402dc86381ed3ac9d83c504c44a138f32
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\RECEIPTS_CL1259A_r2.md | 41ae7c4a0e901d363dafbd0092e7ec552bf04af006c8565baa97374c74cb8b1b
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\highest.py | 2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summary.tsv | e63e3d0cafebd589f996f61fe9004c05f2152611f1892cfcbb57540a361b35da
C30 | sha | T5\cl1330_keyan10\records\primary30_evidence.txt | 85e69ff81f3fc0e66829ef9cbfaa3b566fbb29ab9dafbb8969f61a5aed52e7d9
C31 | sha | T5\cl1330_keyan10\mt\primary30\BEFORE_08.md | 832e388747e44b6cc834a604246ef59acd49468e37a1cc31be379703fafa17b4
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1132_ordercert\ACCEPTANCE_PLAN_Z_O_Q_H_20261214.md | 6ba2bab51d51fd6439ed1e8591842d2a0b88458ea627cfd5b4ecf4df2d5913a9
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s08\ORDER_HIGH.md | e3216f88cb7dfcb873d9c3f1eceb885f61eb1e10dc7e80fb789e5b7882ea2d1e
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s08\OWNER_ORDER_HIGH.md | cbb2d4af1b3b9fc1ffedebf3adc8f334366c72a0b473f23607e683e6d9bfd06b
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s07\peer07.py | ff8efdbc9daec4f5991353c95f7f3310753c81e4d556248213fb85d35cdbcbce
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s07\concurrent139.py | 3d186748a47a47f571eaf1bba89d5c74c5dccd19033832a47b9c19c7e266a5af
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s07\supervisor.py | a623a25be0da23bdf8989391c748430e5a1439112bfca6108032ec9eac13fc83
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s08\concurrent139.py | 1b4a8f6094788a9303a6fc50f210087c16d252a06e4fb7988f66e45b99eb828e
C40 | sha | T5\cl1330_keyan10\mt\primary30\high_order_index.py | 544b4d786b0fe66f6effa829f27d58c6f4210c8e164442b0688da0a0ab3e7628
C41 | sha | T5\cl1330_keyan10\records\primary30_high06.json | 0ce8f9c054010a1bd930ce7c625985f1c409ac127b57dae03251544241fae0ec
C42 | sha | T5\cl_mainline_mtr_device_20261222\check.py | 67d43bc870efedb583b7ebadd57637d30f3979dc4e63072b9f141a03ed4cd8fa
C43 | sha | T5\cl_mainline_mtr_device_20261222\CHECKS.txt | c0f8957609d67be1e3002a2a95b9a2161c4be3d0f6ed244bfae59c6004b9789e
C44 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10407_10.4.42.241\meta.json | ee7e86df4a5b8a680fc4cabfa5230c5e549727668b711e13460d586a53ad875e
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s07\FILES | a870969ad2033aa715b7e4b8d2035ffbc340bd6c072553270508158f01f73079
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s08\FILES | 706acea7bb8b78dfe5e88e65be14470fce2a6d13d3127281bfd794832e4a9f55
```
