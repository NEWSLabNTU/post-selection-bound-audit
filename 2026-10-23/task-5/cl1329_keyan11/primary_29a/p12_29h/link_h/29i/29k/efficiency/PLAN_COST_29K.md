# P12　29K 单块成本测量计划 [C3500][C3501]

Tier 1 - 只在本机量人工平面块。误把小样时间当现场实测会误判排期，可回到分段原输出核对。本件不改变计量入口 [C3500][C3526][C3551]。
Action: none

## 第零步及范围 [C3500][C3501][C3550][C3551]

先核派单相邻文证、绑定、末行与点名程序。原三窗计量覆盖四世界总段，未拆单块求解、回核及分数规模。没有发现本岗已核材料与本次小项理由相抵触。只做新增计时，不再做原验收，不读现场输入，不实现替代内核和定权上端 [C3202][C3519][C3325][C3371][C3526][C3551]。

## 先定输入与核对 [C3552][C3553]

脚本 one_block.py 及监督脚本 cap_cost.py 的路径和摘要见文末。全程只用单线程配置的 CPU。样本由 PCG64 固定种子 291205 生成三十二窗、十字段、三十帧、双轴的标准正态双精度数组，前缀依次二、四、八、十六、三十二窗。十字段独立用于宽列压力，不代表真实拟合关系。复制三颗只为原组装接口，实际只量第一颗低速出手块。每级一次新进程，超过五十八秒由父端结束自己的子进程并保留首输出。前级实退零且整进程不超过十秒才继续，禁止重试 [C3552][C3553][C3233]。

- 入口身份按原程序摘要及实际导入路径核，原 solve 和 consumed 加载的嵌套代码对象须相同。正例为原函数，错换一个代码对象应不符。复用原缓存大小及原始函数全局表，仅在本次子进程内给程序阶段加时钟，不改输入或返回内容 [C3552][C3232][C3233][C3239][C3288][C3286][C3248]。
- 出手块五列与十列均保留，点值及原抽号首行共用同一冻结块，每行总次数等于窗数。改变一个计数将触发总数不符。仅正例计时，使用已有的结构守卫，不额外运行反例 [C3552][C3232][C3233]。
- 冷键实调两次 execute、一次 consume、两次 accept，若首抽重复整行则命中且上述调用均为零。质量和块键与来源相同，缺证为空。少一次回核应不符。超差照实列，测量通过不判科学通过 [C3552][C3239][C3288]。
- 各级保存求解和消费墙钟、逐函数含子调用及扣除子调用时间、进程 RSS 和可用时的峰值工作集、各类分数个数及分子分母最大位宽。时间和位宽仅观察，无阈值放行。每级必须有点值与首抽两条，缺一条不符。全抽号只统计不同次数向量及单块孤立缓存，绝不当全域实际命中 [C3552][C3553][C3232]。

## 原始输出和底单 [C3550][C3551][C3552][C3553]

各档以 records/cost_ 加窗数的文本保存，记录本机进程真实退出、执行前后摘要。新目录独占，前提底单与会话命令扫描随交接。仅作计算成本和接点判断，原配对、点值候选、抽次、读出规则、证书和判据不变 [C3232][C3239][C3319][C3260][C3552][C3553]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3232 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3233 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3239 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C3248 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C3260 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\chain_i.py | 91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949
C3286 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C3288 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C3319 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C3325 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\wait_next.txt | 2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322
C3371 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\HANDOFF_FULL_NEXT.md | a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e
C3500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C3501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_METER_FIRST_29K.txt | 6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362
C3519 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3526 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\HANDOFF_METER_29K_r2.md | 50ca4b371fc85ae4cf8ce9a72a21f8c95896c55fc458df88db5589a28cbddb6c
C3550 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\zero_cost.py | 4ebb926713af891b30840f3f5fd0ead875e1b0b01370e630e7a9a84e3824d175
C3551 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\zero_cost.txt | f753fb0778340eed8cbbed45dd095ff04a794d133a2b8858777adb882ad18f2c
C3552 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\one_block.py | 384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472
C3553 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\cap_cost.py | 12fa1c3b84005c4cf4911ccfd2c7cf22cb77eda536ad5adc41d39f64cc8ac341
```
