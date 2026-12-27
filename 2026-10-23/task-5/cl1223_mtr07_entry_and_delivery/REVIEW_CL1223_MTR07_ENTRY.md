# CL1223 | MTR nuPlan 07 · 初启、常规续训和本次排程暂停 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 23:09 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 已核　哪份代码会被加载

**初启 a0001**　C10 第 11、17–20、68 行指定 142 的 /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/entry_launcher.py 和 train 模式。C09 的 SHA 对上启动器常量。初始目录的 17 个 Python 文件逐一对上 C09 的 entry_code_sha256，本机副本 entry_bound_142 对应的 mtr_runtime.py 为 C01，30db530f… [C01][C03][C05][C07][C09][C10][C11][C19]。

**现有自动恢复包的 resume 路径**　固定目标为 /tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1/entry_resume/mtr_runtime.py，即 C02，79049d72… [C02][C12][C13][C14][C15][C16]。

- 部署记录 SUMS_OK 25，启动记录 C18 第 15 行中的监控进程摘要、FACTS_S07 摘要与本机文件相符。两份目录各 17 件分别匹配初启配置和恢复清单，其中 16 件跨目录相同。签字单点名的 entry_checkpoint.py、train_entry.py、entry_samples.py 三件全部相同 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C11][C12][C15][C16][C17][C18]。
- C12 第 82–85 行换成 C15 的 launch_entry 和 resume 模式。C13 第 85–106 行更新代码绑定，核文件，优先从 entry_resume 导入。训练子进程由 C14 第 119–126、139 行核同目录后启动，C06 第 54–67 行导入 mtr_runtime，第 844 行调用 check_options [C06][C12][C13][C14][C15]。

**此次一次性排程暂停**　尚无已运行的子进程，无法报告实际导入回执。C13 第 14、57–61 行只为已登记中断填原因，C02 第 99–104 行仍核准许的原因。不得沿用该入口把本次暂停伪记成中断。C20 是对恢复版的离线差异草案，批准摘要为空，不能视作已部署的第三版 [C02][C13][C20][C21][C22]。

## 唯一逐行差异　初始版到常规恢复版

C01 第 83 行之后插入以下十行，对应 C02 第 84–93 行，无删除、无其余替换。新增 829 字节。C11 按原绑定和锚点生成此块 [C01][C02][C11]。

```diff
--- entry_bound_142/mtr_runtime.py
+++ entry_resume/mtr_runtime.py
@@ -83,0 +84,10 @@
+    if flow == 'resume':
+        restart_record = json.loads(bound(options['restart']).read_bytes())
+        continuation = json.loads(bound(restart_record['evidence']['attempt_registration']).read_bytes())
+        if ({key: value for key, value in continuation.items() if key != 'attempt_ids'}
+                != {key: value for key, value in registration.items() if key != 'attempt_ids'}
+                or continuation['attempt_ids'][:len(registration['attempt_ids'])] != registration['attempt_ids']
+                or continuation['attempt_ids'][-1] != values['run_identity']
+                or len(continuation['attempt_ids']) != len(set(continuation['attempt_ids']))):
+            raise ValueError('Resume registration must append this attempt to the unchanged scientific registration')
+        registration = continuation
```

84–86 取本次续跑的追加登记。87–88 核对除 attempt_ids 之外所有字段。89 保留原前缀。90–91 要求末项为本次身份且全表无重复。92 失败即拒绝。93 只在当前进程换用通过核对的登记对象。此块本身不保证恰好多一个，追加单个编号由 C13 第 59 行生成。它没有改模型、优化器、采样、随机数或损失逻辑 [C01][C02][C13]。

## 工程放行前的处理

按负责人决定，不部署、不打断现有安排。Wayformer 7b 第 13 项与工程准入前，排程暂停程序继续搁置。真正放行之前，执行方须交付单次入口及绑定清单，协调方核父子只追加 a0002、真实原因和逐机依赖摘要。训练进程启动时记录实际导入文件路径、摘要，对上已签的子配置。沿用 r5 首步前两项精确核对，损失仅作事后报告。未先起跑则本次暂停签字作废。没有将未来运行的预期写成实测 [C02][C06][C13][C20][C21][C22][C26][N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_07_a0001.py | 28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\build_entry_resume_r2.py | e07875c4da1d145d1fa3cc29bf5d8ceb8e6e54321ef023273aaf28e8f69a278f
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_launcher.py | f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\facts\FACTS_S07.json | 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\records\SUMS_package_r1.txt | b523108f228637a1f17b124ec816e8014a619d4f4bd733e5d4ba1f5c241e28eb
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\records\deploy_package_r1_out.txt | 06e8bda00ebd1464457329fe2e56b983c9df455e97a2e837ce80591a6bb09b99
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\records\arm_real_03_read.txt | 7c1bdbc633d22a5cace94a8273fc62f207f43d19d4d17ecb36f03386dfe9ab2e
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\DELIVERY_CL1017_21_RESUME_0708_20261212.md | b9069cc7d5c44f7bcd5d7c1fabb0994a0d1ab1c8dcbe83211795af84d005e4f9
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\exception.diff | eec839ae34421898d501fc469a6d12f67419c06f11c792d917ceb82e17d52654
C21 | sha | T5\cl1212_mtr07_exact_restore\GATE_CL1212_AND_SIGN_CL1207_MTR07_r5.md | f70c9e8473f499f272a2601899f779d262b61efff5a940cad484e736a1f24160
C22 | sha | T5\cl1217_mtr07_owner_screen\RECORD_CL1217_JOINT_SIGNATURE.md | 117599a909cbb7497ac464deeba0c7ebebfa7e328769a9207ec4d127a1ac5aa9
C23 | sha | T5\cl1222_dense07_gate\GATE_CL1222_DENSE07.md | dc3077554e3a54919e5d89ec1f888e8b8221bc2904cee55dd31955d06b1725a8
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | 659983f6f193d0ee16ad0c84fc944753670ae2960d53ef280a6ed439bb1dc0e1
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_07.txt | fff5d186d30771637b365f66ce56ca5c6fded456cfc72913746e0d1b983f8ae1
C26 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
