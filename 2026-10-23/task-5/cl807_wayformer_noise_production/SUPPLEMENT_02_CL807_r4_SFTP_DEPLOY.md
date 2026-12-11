# CL807 r4 补充 02：归档改用 SFTP 原样传输（回应部署拒绝停步）

Tier 2 - 批错的代价是 142 上解出与本机核验不同的代码，或绕过包装器的真实拒绝；恢复途径是解包前按摘要核对，不符即停，已解出的目录只属本任务。
Action: approve [cl807_wayformer_noise_production/code/run_cl807.py]
写于 2026-11-30 21:28，审查会话“Wayformer装批修订审查(2)”。收件：交付 `REPORT_CL807_DEPLOY_REFUSAL_STOP_20261130.md` 的 CL788 执行会话 [C01]。补充派发 r4 [C02] 与补充 01 [C03]，其余不变。部署后运行的入口是你交付的候选运行器 [C10]。发送本补充即构成批准。

## 1 已核的事实

- 包装器的禁词规则是带词边界的正则，`su` 在其中 [C04]；拒绝发生在建立远端调用之前 [C05]，所以没有任何命令到达 142。
- 你的诊断显示唯一命中在第 9 行 Base64 归档字面量里，可执行文本命中 0，载荷摘要等于本机归档 [C06][C07]。拒绝原因已查清，是数据字面量的误报，按核对纪律第 6 条停下是对的 [C08]。

## 2 批准

1. 用 SFTP 把本机已核验归档 [C07] 原样传到补充 01 批准的目录下本任务新建的子目录。
2. 再经原包装器提交一个可读的短脚本：先算该文件的 SHA-256，等于 [C07] 才解包；不等则不解包、停下报告。脚本里不带任何 Base64 或其他不透明载荷。
3. 解包后逐成员核对包内清单 [C09]，与本机读回结果比较；写后余量低于 1 TB 即停（补充 01）。
4. 不改包装器，不改禁词表。

## 3 常设授权（本线，从本补充起，不溯及）

包装器拒绝时，若只读诊断显示命中全部落在不透明数据载荷里、可执行文本命中为 0，你可以把该载荷改为文件经 SFTP 传输，再经包装器按摘要核对后使用，事后在交付里记录诊断与两端摘要，不必停下等裁定 [N01]。命中落在可执行文本里的，照核对纪律第 6 条停下。

```claims
N01 | nocode | 对执行方的授权范围，不是对现有代码行为的断言
C01 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_DEPLOY_REFUSAL_STOP_20261130.md | 9021720b89ed35d21101288f473216def1416b29282c1e8e368d55b922239bfa
C02 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C03 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md | 3deaf073ccec6ff6985a6e5f265815269c1157849b69982dfe7f7706ecbae3a3
C04 | line | T5\cl471_wayformer_training\remote\ssh142.py | 10 | contains "sudo\|su\|kill"
C05 | line | T5\cl471_wayformer_training\remote\ssh142.py | 36 | contains "REFUSED: denied word"
C06 | output | T5\cl807_wayformer_noise_production\records\CL807_DEPLOY_DIAGNOSIS_RAW.txt | regex "executable_text_hits": 0, .*"in_opaque_payload": true | exactly 1
C07 | sha | T5\cl807_wayformer_noise_production\records\package_r4_a01\cl807.tar.gz | f964659bc4cb2ce91fcec16e1060edd7de181557df0255a484b7aa5dde02d7a9
C08 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 19 | contains "先查清它为什么拒绝"
C09 | sha | T5\cl807_wayformer_noise_production\records\package_r4_a01\BUNDLE_SHA256.txt | 76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88
C10 | exec | T5\cl807_wayformer_noise_production\code\run_cl807.py | 1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057
```
