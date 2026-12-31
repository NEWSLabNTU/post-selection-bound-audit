# AutoBot 原域全窗计数 · 本号单次 [C7300][C7360]
Tier 1 - 仅 CL436 原岗使用同账户独享审计，科研十一独核 [C7300][C7364]。
Action: run
台北 2026-12-31 17:00:14，A04_AB_31I01 自统筹交口后一小时内单次受理，按第七版两技能、纪律 v4、原件与相邻回执。双岗看同一原命令，只有 CL436 原保管岗实发，核时限、无在途、无撤回及原账户独享 [C7300][C7012][C7013][C7014][C7360][C7361][C7364]。
本人指定主线总表（二）决定，按其委托决定接续原 30J 的全窗计数，沿原 F0 及场景顺序，含不可替换窗；当前无现成已准独立投影才适用本件 [C7300][C7360][C7361][C7362][C7364]。
1. 限原同批 20261006 名单的 FINAL_IDS.json 和 MAPPING.jsonl 各一次，原序只投影必需场景键和超集索引，已有折按原定义核对 [C7300][C7107][C7360][C7364]。原 stage0 窗表同次只核锚点及以前的完整池与剔除自车，原 history 与 folds 同次各一次。六项独核实际成立才计数，legal_basis=false。不取标签、预测、动作账本、其他颗、逐窗收益或可换量，不导出身份、名单、资格或指纹 [C7300][C7360][C7364][C7107]。
2. 仅以下单次命令，原账户同字节独立审计程序，帮助弃流后禁卡 [C7300][C7106]。不在本机执行计算，原站软件新位置限本次 [C7300][C7106][C7107][C7363][C7189][C7351]。
```powershell
$private = (Resolve-Path -LiteralPath 'cl_mainline_coord_resume_20261226\takeover\A04_AB_31I01').Path
$auth = (Get-FileHash -LiteralPath (Join-Path $private 'A04_AB_31I01.authority.json')).Hash.ToLower()
python -IB 'D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/A04_AB_31I01/send_A04_AB_31I01.py' --private-audit $private --authority-sha256 $auth
```
3. 原岗留守，双退零、空错与六组全窗计数逐项核回才接收。本批汇总只留同账户原保护域，只回行政状态与缺项；异常保留原证，不重发 [C7300][C7107][C7364][C7360]。
SUPERSEDED-OK ssh_log.py 原版同字节独享实例，常量不执行 [C7300][C7189]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
RUN | pc | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\A04_AB_31I01\send_A04_AB_31I01.py
READ | pc | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\A04_AB_31I01\A04_AB_31I01_payload.py
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\A04_AB_31I01\A04_AB_31I01.authority.json
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl_mainline_coord_resume_20261226\takeover\A04_AB_31I01\A04_AB_31I01
RUN | 241 | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\A04_AB_31I01\A04_AB_31I01_payload.py
WRITE | 241 | /dev/null  # help only [C7300][C7106]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # original [C7300][C7107]
READ | pc | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | pc | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # literal embeds server interpreter only [C7300][C7106]
READ | 241 | /home/thsxw/cl436_womd_reader
WRITE | 241 | /home/thsxw/cl436_womd_reader  # mkdir A04_AB_31I01 only [C7300][C7107]
WRITE | 241 | /home/thsxw/cl436_womd_reader/A04_AB_31I01  # one new software directory [C7300][C7107]
NOWRITE | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20  # authorised metadata only [C7300][C7107]
```

```claims
C7300 | plan | A04_AB_31I01.P1-P3
C7301 | plan | LOG.P1-local-only
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7351 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_native_31h.json | a6e68c83e6060ef7cd0d421f7d66019d75fea2ff45d37e7a52119f05093364ca
C7189 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7106 | exec | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\A04_AB_31I01\send_A04_AB_31I01.py | 33aaddebc413217bbab5baa3bf907440df91afac8ea3fddcad20551008aa0da2
C7107 | exec | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\A04_AB_31I01\A04_AB_31I01_payload.py | 5b26bca0298d75ef1ab3782d827e571e08e62ef4cad8186495a6eebe42d8d83f
C7360 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_delegated_A04_A24_31I.json | 33513c90fb36f589b2c2414b2b2fb1cfdbef2f5753a1a348c7a83587d1610566
C7361 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SOURCE_DUTY_30J.md | a950685b98fda44b12f6eef6aa21142e1f5f363fe80179ab92120f2956e82820
C7362 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\step_30g\step_30j\REQUEST_AB_A04_SOURCE_30J_r4.md | d0c0224988f0d5be60a1a3ed6f3419e62ba1e709505bc4e58c2dbca1529e62a4
C7363 | sha | T5\cl_mainline_coord_resume_20261226\takeover\A04_AB_31I01\A04_AB_31I01.authority.json | 2d3ee6685ab4bd52a6925c34925c7b0aeadbbad5b9f4cc2fcbe8f7c321d3ac78
C7364 | sha | T5\cl_mainline_coord_resume_20261226\takeover\A04_AB_31I01\independent_31i.json | 6984c23eb4142e71031d4c9e2cc7580c2b3aabbf6bafbc0b9bc6488e8c14b5ee
```
