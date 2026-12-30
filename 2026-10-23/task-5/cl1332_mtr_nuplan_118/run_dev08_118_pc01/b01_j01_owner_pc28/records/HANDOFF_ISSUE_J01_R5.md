# MTR nuPlan 开发 08　118 原近邻合判 J01 交接 [C4301][C4308][C4309]

Tier 1 - 若错读四判会误报查因状态，可据本次原口与本机核收记录纠正。只交接已退一笔 [C4301][C4308][C4309]。
Action: none
台北 2026-12-28 10:22。沿第 07 版 research-core 和 research-analysis 及核对纪律 v4。本人第 1 项限定用原结果做一次 CPU 合判。本件仅交原统筹核读，不产生新的执行、读取或放行权限 [C11][C27][C1800][C4301][C4302]。

## 0　第零步与原件 [C4301][C4302][C4304][C4305]
核对 r5 旁证末行与填时后正文摘要，核 59 件摘要、6 件执行绑定、一条行引及三个验收标识。逐项观察值与预期在第 0 步底单第 1–116 行。原请求 47321 字节，入口、三件绑定和原登记判定函数一致。发前原口记录与本机收件路径均未占，本岗未见同笔在途、另发、撤回或冲突。复核未见与本次授权理由相反的凭据 [C11][C61][C91][C4301][C4302][C4303][C4304][C4305]。
D01 原审结退 3，原 D1、D4 真，D2、D3 假。G01 原外退 1 留存，仅沿独立核对绑定。F01 原审结退 0，引用同一几何绑定 [C3308][C3529][C3580][C3587][C4301][C4305][C4309]。

## 1　验收计划与实收范围 [C4303][C4308][C4309]
原合成计划与换行补表及其输出只作已验依据。此次沿 S08.KEY、S08.FREE 和 S08.EXIT 的原验收及单处反例，不再跑合成。新增的实收表列明预算边界，现场只查实际值 [C67][C76][C87][C4301][C4303][C4305]。
资源帧见原口第 6–7 行、收件第 19、23、45–47 行。零 GPU 增量，未计承诺均为 0。主存实余 122114273280 字节，卷余量依次为 160735285248、15022567895040 字节，覆盖原预算 [C61][C64][C4303][C4308][C4309]。
合判请求第 358–398 行先核原次序、三份同源同键表、干预的几何来源及正反控制，再将核过的同一缓冲交给原 CPU 子步。审结核对三份输入绑定。依据为已绑代码和本次实经的行政帧，无另取逐项数据、前向、标签或研究量 [C61][C62][C63][C64][C91][C4301][C4305][C4307][C4308][C4309]。

## 2　运行回执 [C4308][C4309]
台北 10:20:17 至 10:20:20，按原记录整秒列示。子进程开始与退出均在 10:20:20。完整时刻见收件第 15、27、31、35、39 行。原口第 8–11、14–15 行及收件第 50–53 行对应，N1、N2、N3、N4 均为真，审结状态 checked。进程、审结、总步、SSH、包装器和本机核收均退 0。原口一次，本机验收一次，完整命令和实际退出见命令底单第 106–111 行 [C61][C64][C2042][C2043][C4307][C4308][C4309]。

## 3　处置、前提与命令扫描 [C1800][C4301][C4306][C4307][C4309]
四项结果仅适用于原近邻查因，不能据此推定唯一原因。D01 仍未过，B01、P01 保留停点，本次时段交还 [C11][C4301][C4308][C4309]。
本会话扫描从本令首次标记第 17814 行至第 17989 行，覆盖已落下的 27 次工具调用。两处 SSH 字样在第 17871、17977 行的本机计划和底单说明中。实际原口为第 17917 行的已绑包装器，第 17928 行为本机收件。原始扫描、前提及工具逐项标记、动态读取补记与截点后本机文证范围附在同一底单。未见删除、打断或重发命令 [C1800][C2042][C4306][C4307][C4308][C4309]。

SUPERSEDED-OK run118.py 仅本单原口实际使用版本 [C2042][C4301][C4307]。
SUPERSEDED-OK transport.py 只沿已绑原包装器内部调用 [C2042][C2043][C4301]。
SUPERSEDED-OK dev08_cause28_r2_D01.txt 原精度退出取此件，另收的四判取单独凭证，均保留 [C3529][C3580][C4301]。

```claims
C4301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RUN_J01_118_OWNER_N14_AM28_r5.md | 9b83f34c3984a776f808404dbe13fd303bedb9ef129ade11d0cd2944c428df4a
C4302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RUN_J01_118_OWNER_N14_AM28_r5.txt | 674de0cb55a45c60a7debef837c4be29f65584f2f2140f291680cdd49d38ab5d
C4303 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\records\PLAN_ISSUE_R5.txt | 5cca3cb3cf9a1df2dbb3b083549b7bdb433d41794764c2274baeb603749d737e
C4304 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\records\step0_issue_r5.py | 0e5e9cd00695d96a3fae9bdcdc27de53e068330342a0ba4d4cbecfba24ab529f
C4305 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\records\step0_issue_r5.txt | 9606ab25632f994643d280b5ba3d8c2c5b211272394e49fc508a76c00da18071
C4306 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\records\scan_issue_r5.py | f08f99e6b94f3c0288bfeba306d2792648a44393abf3c72a4118c8f1ca3f90f5
C4307 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\records\scan_issue_r5.txt | 2ba64852855675ab4acfde15c1afdf575eb1c40b163caaf5996237b5e46567d7
C4308 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_J01.txt | c4d7e406f79ff19fc2734bf4d8f175489256fdcaa274e37d27262f8e37433768
C4309 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\records\receive_J01.txt | 9b059afee2da27e4d0ceaaf45a91edd3cbe0ae110a090fb14d7e9e3e005c5392
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_28am_mtr.json | fd57ab7c2108fd512ee76f57571348e2241465caa80485487199a51f2202123f
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C61 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\PENDING_J01.sh | b20d5c19212efd829848833de90dfac772c51b45fdc2743b42dca890d1539c80
C62 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\bridge28.py | e0016572f7b39ca71ec70e09b195ace3dbf436fdbc2e94a003f1669dfe6c21af
C63 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\join28.py | 3862b48e403aa29e0d217ca038edc557f34e3beaa9a3fa8460a7bf4f4f9641d6
C64 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\receive28.py | 6dcc33a71c09d37ca998a5c9ba52d9131de0e059a2a882688fa9831b8361c9cc
C67 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\PLAN_J01_PC28.txt | a9e85d4f80485856f568c523fdf852a6c6e04212f63459fecbccf2977ce5971f
C76 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\records\test28_posix.txt | 99089e662b974c68650facbb4ddb2b1199a95ec8c5fdb3f1a1d1d3052ae10149
C87 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_j01_owner_pc28\PLAN_POSIX28.txt | 2be144202e81b923dfd600bcc3033676323ff43dd31cc79e0b6615a563ada4ba
C91 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_J01_owner_candidate_am28.txt | b2234fb09474f83edce118a6b22db70c080dd77b7f8ed6b899b6ccf9420f8b2f
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2042 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C2043 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C3308 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_G01_reconcile01.txt | e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2
C3529 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_D01.txt | 902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a
C3580 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_D01_flags01.txt | 707a0fe982e210c32310c42a9ae1e41eaa0bfbf712504cd4fa877a1724e354ea
C3587 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_F01.txt | df7dd2a026721d9ac695ad6bf37e4f89dd8177a6c34d4c12d464b811ebaea021
```
