# CL417 S1 首轮累计比较回执

Tier 1 - 本回执只对已比较的发布轮次记账。
Action: none

## 首轮结果

1. 首轮原包装器编号为 #3020，台北时间 2026-11-25 15:59:55 发送，16:00:37 收到回执。比较器自报用时 40.3 秒，远端返回 0，stderr 为空。本机以原判定器读取未修改的 stdout，返回 0 和 `ALL_HOLD`。[C07][C08][C09][C10][C11][C15][C18][C19][C20]
2. 15:52:48 的 #3019 样本记录 v3 第 1–21 轮已发布且文件在场。本次实际发布、配对和比较集合均为 1–21，连续验收游标到 21，当前发布集合无跳过或未核项。正式 v3 与 v2 的原生 run ID 来自比较器的配对行。[C08][C10][C12][C14][C16]
3. E1 和 E2 的各四个字段全部相等。E3 的 89,064 行和 E4 的 89,071 行逐行相等，均无首个不等行。第 21 轮检查点记录的 86,877 步已覆盖。E5 有 42 条摘要校验，21 轮各自双侧匹配。每轮均记录 1 个深比较差异，路径为 `$.cl89_meta.binding_config_sha256`。逐轮明细见 C12。[C08][C10][C12]
4. 已核 C03 §2 的前提。与正式启动绑定相符的 P1 列表中有 73 个名称或路径差异、3 个生成文件摘要差异和 1 个预审入口摘要差异。C06 所引交付的 §3.2 记录未增加配置字段，入口摘要也在绑定摘要排除项中。无其他实质差异。[C03][C04][C05][C06][C12]

## 接续和证据范围

第 22 轮以现有两次步数快照估算，计划比较时间为台北时间 16:17:21 左右。估算不用作发布证明。仍按原样发送 C18，由 C19 判定，并以新的独立回执更新游标。此文只交付首轮，后续覆盖须等实际回执。[C01][C12][C13][C16][C17][C18][C19]

第 0 步核对了派发与相邻 PASS。验收计划先于发送冻结，沿用原替身案例。发送前查看本会话及同主机同摘要索引，未找到未决或已完成的同一请求。前提文件为 C01–C05、C07–C12 和 C14，计划、取证和执行工具为 C06、C13、C15–C20。受保护资料及训练结果不在本轮读取范围。[C01][C02][C05][C06][C12][C14][C15][C17]

操作范围由实际发送保留记录和原包装器编号绑定。首轮执行一次前台只读比较与本地核验，未变动训练、远端进程、评分或 M_Y。[C01][C07][C15][C17][C18][C20]

```claims
C01 | sha | DISPATCH_CL417_S1_CATCHUP_AND_CONTINUATION.md | 6525fba8a04e68d9187fd84f8ef0135e4cfa42d11e5001d17b793f82089f9ac5
C02 | sha | CLAIMS_DISPATCH_CL417_S1_CATCHUP_AND_CONTINUATION.txt | a011c365b4170328a7c94c0d34651ef85e64df89508a0d96ff8e5da1335e6f5d
C03 | sha | cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C04 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/packages_02/CONFIG_DIFF_LISTS_CL612_r2.json | d7532c18f540d9919bd85fd5b146eaf49cb9002690925ccf5c054e3c800f4e1b
C05 | sha | cl417_exposure_retraining/REPORT_CL417_CL612_MEASURED_INIT_REFIT.md | 1286c40b07e7ef804e6390aa605226512eff8ffe7e19cc55cc9604c5ceee989f
C06 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/ACCEPTANCE_PLAN.md | b92930a0204a8112b7ed1e715aac0efbe9587243e407d9a8b54474f22f4f9095
C07 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0001/meta.json | ad24368ac8f588bf86960f8f1d99287f2fec8b92f25f7bbd38eb54c97de05fa2
C08 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0001/stdout.txt | 665ea0150de4c1c007d04764863888d2e13e6bfb1db03ec9583cf77a5a44aa1e
C09 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0001/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C10 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0001/judge_stdout.txt | cae044ceee3446b1684de2596143db7e9c6dc58d4fc19bf7dfcfe972581ff2f4
C11 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0001/judge_receipt.json | 0679a02ce81b0517b39acb062571661d878d386da3de1573293458fc3e1ce216
C12 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0001/coverage.json | b666d945bc30fef4ffb56f49b29719a135ced3c70ecd177cb01287293c89e9f8
C13 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0001/next_observation.json | f210d77a85f37991b04d5e1e13a1584a66b51916d123d3a5894c0f5722a11639
C14 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3019_10.4.42.241/stdout.txt | 7ab4f0d7174ca554c09ec98b906d31b8d72265503a7746ed5cc1c71d7750f6e2
C15 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/records/invocation_0001/reserved_before_wrapper.json | e1462450a2f143baa2afce4f991eec7b43bad4c4b61a0c3b4bf925c05b64dd13
C16 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/reconcile_s1.py | bf9868bfc68c957c4ef4dda5dd6afc98ef4791ed6ce8491fbbe66c6c21b00af4
C17 | sha | cl417_exposure_retraining/checks/s1_v3v2_live/send_s1_once.ps1 | 639934a32eb88db06d9c56db50d269fe3a52e37b8a12624c050d67077c1e727f
C18 | sha | cl417_exposure_retraining/checks/20261123_cl612/script/cmp_v3v2_cl612_241.sh | b90a447ee9423950f56d1559e846156ca139d208bafcb87b54e38ebd71667393
C19 | sha | cl417_exposure_retraining/checks/20261123_cl612/compare/judge_v3v2_cl612_r2.py | f7f0c372f88d63c74b432bfdaec25d38f17852ad1bdbc0c5e481318a7d747196
C20 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
