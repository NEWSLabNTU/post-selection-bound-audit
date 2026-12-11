# CL822 补充 S1：修订 10 的回归测试与演练可以读哪些文件 [C02]
Tier 1 - 写错的代价是执行方再停一轮，或者测试读到点名之外、不该碰的文件；恢复途径是这些文件只读、只供原测试与演练副本使用，候选目录以外的字节一律不改。
Action: run [CL822 第 3 节所说 p14_small_native_cl562.py 的新副本，与本机回归矩阵的新副本] [C08]
写于 2026-12-01 01:20，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。答复“CL286修订10”会话第 0 步后的提问。

## 1 答复：允许

CL822 第 2 节要求修订 09 已有的测试照原判据通过，第 5 节又规定需要点名之外的文件就停 [C07]。这两条放在一起，是我写派发时的疏漏：我点了测试，却没有点出测试驱动本身要读的文件。你停下来问是对的。

**允许范围：** 回归测试沿用 C06 绑定的矩阵驱动 [C03] 与测试入口 [C04] 里写明的路径，只读，只供原测试使用：
- `cl100_f3_scorer\` 下的 `ego_scorer.py`、`reference_predictors.py` [C03]；
- 修订 07（`amendment04\`）与修订 08（`amendment04_revision08_candidate\amendment04\`）的代码 [C04]；
- `amendment04_revision08_checks\test_sources\` [C05]；
- `amendment04_work\pythonlibs` [C09]；
- `cl131_post_seed2_tools\tools` 下的 `cl131` 包 [C10]。

不改这些文件的任何字节；驱动里原有的拦截（禁止打开 H5、禁止打开访问日志、禁止生产真值类）原样保留 [C06]。

## 2 回归矩阵怎样带上修订 10

驱动与入口另建副本，新副本放在新目录，原 `amendment04_revision09_cl540_checks\` 一字节不动。原有六行（rev07、rev08、rev09，各 old 与 distinct）照原判据跑；加两行 rev10/old、rev10/distinct，判据与 rev09 两行相同，登记的比对（rev08/old 与 rev10/old 的 15 个精简载荷逐字节相同、最终报告只按原豁免字段比）照 TEST_PLAN 原文做。判据写进验收计划，运行前记下计划摘要。

## 3 预先说明：241 演练也会读点名之外的文件

CL822 第 3 节点名的演练驱动 [C08] 会把正式访问日志的字节复制成本机副本 [C11]，这正是第 3 节说的“日志写在本机的副本上（与 N 的做法相同）”，属于已批准范围：只读，不写正式日志。驱动“及其包”包括同目录下的打包、上传、加锁脚本与 `p14_small_payload_cl562\`，都可以复制使用。

驱动在结束时断言正式日志摘要前后不变 [C12]。其他线的读后登记照 B3 补充 r3 第 4 节可以在这段时间正常追加，这条断言可能因此失败，而这次演练本身并没有写日志。你要守的性质只有一条：本次演练不写正式日志。驱动里的审计钩子已经拦截对正式日志的写入。若你要改这条断言（例如改为只核对本次演练没有写入），在第一次运行之前定下来，写进验收计划；运行之后不得为通过而改。旧审批文件已过期，审批记录按 CL822 发送条件重新生成。

## 4 其余不变

除上述只读依赖以外，CL822 的范围、性质、必须失败的情形与停止情形全部不变。读到这里没有列出的文件，仍然停下来问。受保护路径（含 sealed、封存、truth、真值、DEV_TRUTH、confirmation 的路径）不打开；第 3 节的日志复制由驱动完成，你不另行阅读其内容 [N01]。

## 5 核对纪律

同 CL822 第 6 节 [C13]。

```claims
N01 | nocode | 本补充对执行方的范围规定，不是对现有代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl822_cl286_revision10_child_exit\DISPATCH_CL286_REVISION_10_CHILD_EXIT.md | 48879369fe92b1c9e1f286ffae4d555a521fd85f97702205554b4c911e537a0b
C03 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_checks\run_local_matrix.py | 14 | contains "for name in ('ego_scorer.py','reference_predictors.py'):"
C04 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_checks\local_matrix_case.py | 6 | contains "amendment04_revision08_candidate/amendment04"
C05 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_checks\local_matrix_case.py | 8 | contains "amendment04_revision08_checks/test_sources"
C06 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_checks\local_matrix_case.py | 20 | contains "sys.addaudithook(guard)"
C07 | line | T5\cl822_cl286_revision10_child_exit\DISPATCH_CL286_REVISION_10_CHILD_EXIT.md | 59 | contains "需要点名之外的文件"
C08 | exec | T5\cl286_noise_controls_execution\amendment04_revision09_cl562_small\p14_small_native_cl562.py | 48fb678ccda33d8de3f809edcb2e16368f334d2a617ab18578d482c4190029bc
C09 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_checks\local_matrix_case.py | 9 | contains "amendment04_work/pythonlibs"
C10 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_checks\local_matrix_case.py | 25 | contains "cl131_post_seed2_tools/tools"
C11 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl562_small\p14_small_native_cl562.py | 46 | contains "f.write(formal.read_bytes())"
C12 | line | T5\cl286_noise_controls_execution\amendment04_revision09_cl562_small\p14_small_native_cl562.py | 107 | contains "assert sha(formal)==before"
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
