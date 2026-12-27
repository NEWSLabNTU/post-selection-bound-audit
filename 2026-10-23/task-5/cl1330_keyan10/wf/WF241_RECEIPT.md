# Wayformer · nuPlan 开发集盲拟合完成

Tier 3 - 误认首份成功会破坏开发集使用记录。按原始凭据复核，保留旧锁，禁止重跑。[C02][C03][C04][C05][C06]
Action: none
Kind: supplement

**三颗均在 241 GPU0 完成盲拟合，首次成功已锁定，退出码均为 0。** 按各自预记顺序串行执行，后两颗在前序成功锁定并完成两端对账后才放行。仅 P_diff 使用 CUDA，沿用原数值环境。[C02][C03][C06][C09][C13][C14][C18][C19][C23]

## 2026 年 12 月 20 日，台北时间

| 拟合号 | 启动 | 退出 | 用时 | 首份成功 | 两端对账 | 依据 |
| --- | --- | --- | ---: | --- | --- | --- |
| wf20261006_a01 | 20:36:06 | 20:51:07 | 901 秒 | [已锁](../records/wf_adm02_first_6_10266.txt) | [完成](../records/wf_adm02_close_6_10267.txt) | [C09][C10][C11][C12][C13] |
| wf20261007_a01 | 20:52:46 | 21:07:47 | 901 秒 | [已锁](../records/wf_adm02_first_7_10272.txt) | [完成](../records/wf_adm02_close_7_10273.txt) | [C14][C15][C16][C17][C18] |
| wf20261008_a01 | 21:09:13 | 21:24:14 | 901 秒 | [已锁](../records/wf_adm02_first_8_10277.txt) | [完成](../records/wf_adm02_close_8_10278.txt) | [C19][C20][C21][C22][C23] |

**读取计数。** 每颗启动拟合一次、确认开发集访问一次，按同一份名单各取 2,915 窗。合计 3 次拟合、3 次开发集访问、8,745 次取窗，覆盖 2,915 个不同的开发窗。拟合重启 0 次，未知访问 0 次。[C02][C06][C07][C08][C11][C12][C13][C16][C17][C18][C21][C22][C23]

**06 的原中断照实保留。** 首次管理发令时，主存在预检后下降，外层在调用前终止。原记录为 NOT_INVOKED，拟合启动 0、开发集访问 0，已按失败结账。[原失败凭据](../records/wf_original_account06.txt)与原锁保留。依[接续范围](RESUME_WF241.md)和[独审](../../cl_mainline_wf241_final_20261220/INDEPENDENT_ADM02_r4.md)另记 adm02，仅接续一次。[C04][C05][C06][C07][C08][C09][C10]

**证据边界。** 归档已核对原端声明、实际退出与桌面记录，三颗状态均为 `ACCOUNTED_DECLARATION_ONLY`。封存策略保持未开封，本次无法据此判断留出集收益。未执行留出评估、第 13 项或 142 前向。[C02][C03][C06][C12][C13][C17][C18][C22][C23]

<details>
<summary>核对索引 · CL1330 科研（10） · v6 [C01]</summary>

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C03 | sha | T5\cl1330_keyan10\wf\OWNER_WF241.md | a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22
C04 | sha | T5\cl1330_keyan10\wf\RESUME_WF241.md | 34c499fbf3bfa5336becf6a6bb314983358f5d191534ac3e64d5924424998a20
C05 | sha | T5\cl1330_keyan10\wf\OWNER_ADM02.md | cb709cd1652b91cc2aba48bfb129b5ae11c1a084ee91499f8b4d9113858f4d17
C06 | sha | T5\cl_mainline_wf241_final_20261220\INDEPENDENT_ADM02_r4.md | 12883380557d5c17831222ab6ed6cc128c66e0c8a26034a07914f1373cc7232e
C07 | sha | T5\cl1330_keyan10\records\wf_original_account06.txt | 2f1344e761a3f8535ea4ca6f06a0977aa124766230021915ca32403b9908611f
C08 | sha | T5\cl_mainline_wf241_final_20261220\STATUS_WF241_06.md | 3d582f8c74a8262f5e4cce3620e81323647e8ecc64a8c324dae7368b4daec144
C09 | sha | T5\cl1330_keyan10\records\wf_adm02_pre_6_10263.txt | ddc464448df24b81dc30f5a75d0c107aae27e7c315a55e667fba720ef685b378
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10265_10.4.42.241\stdout.txt | 2efc5e7b4092e4b87ab86ac95f78eaf604f9e9771db9d7427be68053f1b898a0
C11 | sha | T5\cl1330_keyan10\records\wf_adm02_first_6_10266.txt | 24b095e79a8c80096857a08bbde4d8087a19b6df755caa9ada4761b11ba24694
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10267_10.4.42.241\stdout.txt | fba4a7ac9b02d0b8f8073a63d547d24416a3e1fdc56fdec941fdd412934d92e2
C13 | sha | T5\cl1330_keyan10\records\wf_adm02_close_6_10267.txt | 754facd8e7545fa7208a511d60b6751e53652198f1fd9ceb233eddfe37a9da91
C14 | sha | T5\cl1330_keyan10\records\wf_adm02_pre_7_10268.txt | 44c72b03de5c9430cde0a341dd3385ea891db8a8bfa72990dec78be6d8585bfd
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10270_10.4.42.241\stdout.txt | b949aa9ba90e0ead79aa85133e54ff31d9eeef5266fc2f5797b7b4711f445bc8
C16 | sha | T5\cl1330_keyan10\records\wf_adm02_first_7_10272.txt | daefb1f76d6efb06ffcdc0d8ea27d7154a0dfd2cf2603bcd77436daee7e16684
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10273_10.4.42.241\stdout.txt | 202bbe4c7823752f92c48173e44452b4d3d0abd6d906284a6082a8a1861023dd
C18 | sha | T5\cl1330_keyan10\records\wf_adm02_close_7_10273.txt | c9e54f123eae0c90270a3c1ccd13e9dc7f7ccbc1fa70a0a50145d86dd852593f
C19 | sha | T5\cl1330_keyan10\records\wf_adm02_pre_8_10274.txt | 07ea270596ae10e5f56198d546ed6621d7756aa444832feaf9e46e8e5db1ad61
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10276_10.4.42.241\stdout.txt | 8370d971b6556c3b3a8d0308d5d2e0f0a4c3561ce54c8c41c923f860f4230d94
C21 | sha | T5\cl1330_keyan10\records\wf_adm02_first_8_10277.txt | 1199d60fa02f81aa2050e94f7f68e3f7c45211a2371c66335342d224a44589fc
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10278_10.4.42.241\stdout.txt | 23893315cd16203b997daba4b4ed4bcb1374998445efdc28b5b66610b03278ad
C23 | sha | T5\cl1330_keyan10\records\wf_adm02_close_8_10278.txt | eaaa47e60271dde27ad14fa2080bc50ae21bd7cb93a8689ae49bd9c6e4addf62
```

</details>
