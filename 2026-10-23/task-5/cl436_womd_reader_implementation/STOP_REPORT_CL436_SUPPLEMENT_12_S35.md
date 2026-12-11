# CL436 补充 12 停止报告：缺口表的核对 S35 有一项不符

2026-11-23（UTC+08:00）。依据：核对纪律 v3 第 1、2、5 条；适用说明 02 第 2 版 C 节；补充 12 第 7 节。CL542 裁定（`25a2435227e6765498250292fd815bbeae5406834b29e2fa68c3b2b4c972fbfb`）已核并照做。相对路径以 `cl436_womd_reader_implementation\` 为根。

## 0 结论

- **S35 比较 61 项，不符 1 项，返回码 1。** 不符的是我写错的一个行号：预期 `womdr/seed_main.py:63` 有 `raise Stop('attempt_consumed'`，它在第 64 行（第 63 行是它的条件）。
- **dev33 的这个文件没有变：** 摘要 `659fa83f6c0e5be6befa7cd12f33cfc69e5bbb98408456a1db5c30ec8d78b517`，等于 dev33 成员表第 95 行。
- **我停在这里。** 脚本没有改，没有重跑，缺口表第 3 版没有写。这一项判断的是交付物，改行号又是看过输出之后改预期，与 J 条相同，所以不按说明 02 B 节自行处理。
- **撤回一句我对用户说过的话：** 缺口表第 2 版草稿（`acfb2d1bd4b1d3df7e0a24005f74d60c171472a98c9ff8dc0056a9418e9fde0d`，未交付）把阻断项写成“改代码就关得全”。只读复审驳倒了这一句。这份草稿不要使用。
- 两个正式规模序列与原有等待、轮询照常，我没有发信号，本段没有新的远端调用。

## 1 请裁定

**Q1（建议批准）：** 另存 `s12\check\s35_gap_review_findings_r2.py`，只改这一行，其余 60 项、比较方法与期望文字一字不动，只再跑一次，两次输出与诊断都留。报告里写明“这一项的预期在看过第一次输出后改正”。通过后恢复缺口表第 3 版与报告 12。

```
-ANCHORS = '''B|womdr/seed_main.py|63|raise Stop('attempt_consumed'
+ANCHORS = '''B|womdr/seed_main.py|64|raise Stop('attempt_consumed'
```

**Q2：** 以后只错在行号、期望文字在同一文件里恰有一处、文件摘要等于成员表的锚点，是否算说明 02 B 节里“你自己的工具”？在你答复之前我一律照 C 节停下。

## 2 先让你知道的：复审提出、我读码时看到的

**下面各条还不是结论：** 它们的核对就是没有整体通过的 S35。全是读代码所得，没有执行任何失败情形。复审原文在 `s12\records\A02_review_closures.txt` 与 `A02_review_blocker.txt`。

| # | 内容 | 代码（`womdr/`） |
|---|---|---|
| P1 | 阻断项比 CL542 写的宽：第 2、3 颗若被提前误启动，会因顺序被拒并记为已尝试。第 1 颗只看自己，仍会照常读真值，而这个运行根已经不可能完成 | `seed_main.py:63-64, 71-74, 333` |
| P2 | 对 CL542 点名的情形有一个窄改法：第一次写状态（第 111 行）之前的停止什么都不写、只经返回码与标准输出报告。它不碰 ACCESS 与放行记录。要重建一次、改替身全流程里相应的预期，并要你先定它是否合于补充说明 04 第 559、574 行的“中途失败即停” | `seed_main.py:99-111, 326-336`；`standin/harness.py:379-383` |
| P3 | “访问之前都可以重来”的宽改法不安全、也不够：放行记录独占写出、状态文件无锁、ACCESS 先建后写、目录 fsync 失败被吞掉。所以我不会提它 | `seed_main.py:82`；`writers.py:155`；`provider.py:48-65` |
| P4 | 第 111 行之后仍有一类：第 2、3 颗各自的输入要到第 1 颗读完才第一次被核，届时也不能换放行。要在第 1 颗之前把三颗的访问前全链各走一次 | `seed_main.py:88-91, 124-153` |
| P5 | joint 写出第一个文件之后不能原地重来。补充说明 04 的正文文件与两个核模块要到那时才第一次打开或导入，三次读取都已花掉 | `joint_main.py:229, 236`；`readings.py:83, 101` |
| P6 | 任一窗口出现并列的正的最大换入增益，CL176 一步即停整个 joint，确定性、重跑也一样。真实账本会不会出现，没有核。要在读之前由你定 | `wrappers.py:328-332, 361-362, 421-422` |
| P7 | 放行摘要来自启动命令行，来源文件与标注的绑定只在放行正文里。启动器必须从你签过的记录取这个摘要 | `entry.py:50-51`；`release.py:135, 254` |
| P8 | 真实提供者在 ACCESS 记录之前构造包外的数据集对象。它的构造是否打开数据，包内看不出来，没有核 | `provider.py:229, 249-266` |

第 2 版里还有多处“关得全”被驳为“只降低风险”（R1、R4、R5、R7、R9、R12、R15 等），留待第 3 版逐条改。

## 3 CL542 第 2 节列为未核的几项（S32：比较 34 项，不符 0；`s12\records\S32_cl542_open_points.txt`）

| 你未核的 | 结果 |
|---|---|
| `release.py` 别处是否绑定整份配置 | 没有。例外：配置若放在包目录里会被代码树算摘要，但在解析之后，且不管 joint |
| C2 的 2,318,336 字节 | `s12\records\SSH_r11_memory_state.txt` 第 310、315、332 行；该记录正文等于 ssh 日志 1769 的标准输出 |
| 用户是否许可过工作流 | 会话记录里有用户亲自发送的许可：11-22 23:22:38、23:42:10、11-23 00:19:38、00:29:28，都晚于补充 12（22:28:18），早于第一次工作流（00:48:45）；01:23:25 再次许可。系统自动给出的 ultracode 提示另列，不算用户的话 |
| 会调用入口的脚本（第 1 节第 6 条） | 正式运行的启动脚本：本任务里没有。现有各调用处都把选项写在 `seed` 之前（逐行见 S32 的 B 项） |

## 4 运行中的一个风险

补充 11 的等待在 01:21:23 按自身时限结束（`s12\records\SSH_s11_r10_wait_formal_cohort.txt`）：`formal_cohort` 仍在生成，日志里没有 STOP 行。当时 MemAvailable 为 78,565,085,184 字节，比正式运行前容量检查的门槛高 9.17 GiB。若届时低于门槛，dev32 会停在该检查，dev33 的正式规模运行也不会开始；发生了我只报告，不重跑。

## 5 本段其它需要列出的

- **生成器一次失败，已按说明 02 B 节与补充 12 第 7 节处理：** `build_gaps_r2.py` 在写出之前停下（B07），原因是更正 01 的扫描附录里重复了两个标题锚点（诊断 `ERR_B07_anchor_diagnostic.txt`）。另存 `build_gaps_r2b.py`，只把查找范围限到附录之前，各项检查不减，只跑一次（B07b），差异 D10。它只判断我自己的定位，不涉及交付物的内容。
- **只读复审工作流一次：** 两个代理，依据用户 01:23:25 的许可。提示带第 13 条原文与点名范围，不连服务器、不运行代码。134 次工具调用逐次核对，范围外 0 次（S33）。
- 仍欠：报告 12 及其全部附件、缺口表第 3 版。本报告不请求冻结、不请求任何真值访问。

## 6 破坏性命令扫描怎么读（原文在附三）

范围：主会话与复审工作流两个代理的记录，2026-11-23 01:10:08（UTC+08:00，上次交付的扫描之时）至本次扫描时；命令里点名、位于 s12 的 check、remote、build、tests 下的脚本正文。

- 删除、移动、终止进程：命令里 0 处。脚本正文里两个 DELETE 命中，一个是上一份说明文字里的 `del `，一个是已部署测试脚本里删列表切片的 `del sys.argv[...]`。OVERWRITE 一处是 S35 里一条锚点的文字（`shutil.copytree`），不执行。
- 命令里的 11 处重定向：本任务的新记录，以及向本会话自己的记忆文件追加（其中两行是追加内容里的文字）。
- 对已交付文件与已运行的核对脚本的写入：0 处。22 个文件重算摘要，差异 0，其中含 S35 脚本本身。
- 命令里的远端调用 0 次。扫描看不到已在运行的轮询与等待脚本内部的发送。
- 第 6 项的 1 次就是 S35 的返回码 1。
- 扫描之后只有：本报告草稿与组装脚本的写入（草稿在交付前改过一处代码块里误带的反斜线）、组装、发送、记忆更新。

---

## 记录（未内嵌）

- `s12\records\S32_cl542_open_points.txt` `d2681c789b6b75dc9a5133b5b0baed4a894b763f1d9a212c49868a5cf42d3391`
- `s12\records\S33_workflow_scope.txt` `66d690f494e50f8fccb104a37ab1227f3baf80a5089c8f6609d1b05956479caa`
- `s12\records\S34_review_record.txt` `e68b1aec3d09a311a91fe670cdeda634fa113ef555c977b05df566c57d209f83`
- `s12\records\A02_review_closures.txt` `fc71552171e962bc61bb9f8faf568ca05b6aa0a75ede8fcbefde878e37332134`
- `s12\records\A02_review_blocker.txt` `ab3fd04951d29cbfa0ae0958ffad1088c0be23717ffb42af0e2605ad33f87bd2`
- `s12\records\B07_build_gaps_r2.txt` `0079eb7c5f065ff89e459e4920b960099a02552a06ddd9808793f9aa58b51f0f`
- `s12\records\ERR_B07_anchor_diagnostic.txt` `d275c0fc42c335e9fed09ea559c8a8053030685349a8d1bc17239b7cb79337ef`
- `s12\records\D10_build_gaps_r2_vs_r2b.diff` `e8bb40eb8501488c88a105772b214fdf9142baa54b3305a8d566d2f62bb3dca0`
- `s12\records\B07b_build_gaps_r2.txt` `309d16f8aa6768956cf19ef36d2c159517e5b9de8a80cfc74a8ec7ef2511079e`
- `s12\records\SSH_s11_r10_wait_formal_cohort.txt` `6e4fb2478f06591ebff9d9e9c5898eb7c2cf7cab313ffef837c4a68f3b532265`
- `s12\records\D11_s26_vs_s33.diff` `7542d247eb87b6c90b868e62f4b5aca559fc9b4cd30f4f2c518113dc50378f6f`
- `s12\records\D12_s30_vs_s36.diff` `a0ff82f8c73de058d66ed5c5cfbe703b7508a35d06d03257e4aec75235851112`

## 附一：S35 第一次输出（`s12\records\S35_gap_review_findings.txt`，`fc3a74144621bf3942fa9c18eb2874db9a6ddab816c0d419938f3852c0c81a7a`）

~~~~~~text
script s35_gap_review_findings.py sha256 before bfbabf6db2ff9a2dc3361c48b56f682982c94e3b8108ca05b232afa404cd38b6
runner sha256 46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98
args 
start 2026-11-23 01:40:20 +0800
===== output
FAIL B womdr/seed_main.py:63 "raise Stop('attempt_consumed'"
ok   B womdr/seed_main.py:72 'for s in SEEDS[:SEEDS.index(seed)]'
ok   B womdr/seed_main.py:110 'check_seed_order(root, seed)'
ok   B womdr/seed_main.py:111 "W.seed_state(seed, 'preflight')"
ok   B womdr/seed_main.py:327 "e.category == 'attempt_consumed'"
ok   B womdr/seed_main.py:333 "W.seed_state(seed, 'stopped')"
ok   B womdr/entry.py:73 "'category': (st.get('stop') or {}).get('category')"
ok   B standin/harness.py:382 "so.get('category') == 'seed_order'"
ok   B governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md:559 '中途失败即停'
ok   B governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md:574 '运行失败即停'
ok   W womdr/seed_main.py:82 "W.json('run/RELEASE.json'"
ok   W womdr/seed_main.py:90 'if any(old.get(k) != rec.get(k) for k in keys)'
ok   W womdr/seed_main.py:124 "cfg['ledgers'][str(seed)]"
ok   W womdr/seed_main.py:169 "W.seed_state(seed, 'access')"
ok   W womdr/seed_main.py:324 "W.seed_state(seed, 'complete'"
ok   W womdr/provider.py:48 'os.O_CREAT'
ok   W womdr/provider.py:54 'os.write(fd'
ok   W womdr/provider.py:65 'pass'
ok   W womdr/writers.py:155 "rel + '.tmp'"
ok   W womdr/writers.py:134 "raise Stop('writer_exists'"
ok   J womdr/joint_main.py:229 "W.json('joint/THRESHOLDS.json'"
ok   J womdr/joint_main.py:236 'import cl172_analysis'
ok   J womdr/joint_main.py:249 'r176 = WR.cl176_run'
ok   J womdr/joint_main.py:290 'out = assemble(cfg, root'
ok   J womdr/readings.py:83 'import cl253_core as K5'
ok   J womdr/readings.py:101 "F = Frozen(cfg['addendum'])"
ok   J womdr/wrappers.py:332 'return int(hit[0]), int(len(hit))'
ok   J womdr/wrappers.py:361 'if t > 1'
ok   J womdr/wrappers.py:422 "raise Stop('cl176_positive_tie'"
ok   J standin/harness.py:552 'shutil.copytree(run, d'
ok   L womdr/seed_main.py:115 'IN.read_jsonl'
ok   L womdr/seed_main.py:116 'IN.check_sha'
ok   L womdr/seed_main.py:227 '[:n_occ]'
ok   L womdr/seed_main.py:236 'cv = SG.cv_ade'
ok   L womdr/census.py:20 "len(ctx) != int(r['context_occupancy'])"
ok   L scorer/reference_predictors.py:26 'p.shape != (21, 2)'
ok   L scorer/reference_predictors.py:31 'if not v[20]'
ok   L womdr/inputs.py:95 "check_sha(p, row['sha256'], 'ledger shard')"
ok   C womdr/release.py:135 'sha256_file(path) != expected_sha256'
ok   C womdr/release.py:242 "code_manifest = ident['final_code_freeze']"
ok   C womdr/release.py:270 'out[prefix] = cfg[1]'
ok   C womdr/release.py:291 "('.py', '.md', '.json')"
ok   C womdr/release.py:254 "rel.get('locators'), rel.get('annotations')"
ok   C womdr/provider.py:292 'pickle.loads(raw)'
ok   C cl298/analysis_core.py:3 'from concurrent.futures import'
ok   C frozen/statistics_core.py:54 'assert'
ok   C womdr/entry.py:69 'run_joint(cfg, a.root)'
ok   S womdr/hooks.py:31 'except Exception'
ok   S womdr/projection_sign.py:251 'pass'
ok   S womdr/projection_sign_joint.py:183 'pass'
ok   S womdr/provider.py:229 'self._prepare()'
ok   S womdr/provider.py:73 "return SyntheticProvider(cfg['standin_truth'], run_dir)"
ok   B run_seed lines 99-110 write nothing themselves
ok   B environment.py writes nothing
ok   B verify_release writes nothing
ok   J the configured addendum file is opened only in the joint reading ['readings.py']
ok   J a joint on a copy takes STATUS and the seed products, not RELEASE ['run', 'seed']
ok   L check_cache_superset has no 21-frame or frame-20 check
ok   L context_occupancy is never compared with the slot count ['census.py']
ok   S no signal handling in womdr
ok   C a changed cache digest field, native code path and pair path are all unseen
## gap-review findings re-derived: compared 61, failed 1
===== end rc 1 2026-11-23 01:40:21 +0800
script sha256 after bfbabf6db2ff9a2dc3361c48b56f682982c94e3b8108ca05b232afa404cd38b6
~~~~~~

## 附二：诊断（只打印，不下判断）（`s12\records\ERR_S35_anchor_diagnostic.txt`，`a6b2ef6b3b38c969c44941e7706fdb6b3b0265dbc7aec103caf8d1d112dc69c8`）

~~~~~~text
2026-11-23T01:40:35,034446700+08:00
## print only, no verdict: dev33 womdr/seed_main.py
659fa83f6c0e5be6befa7cd12f33cfc69e5bbb98408456a1db5c30ec8d78b517 *stage/dev33/womdr/seed_main.py
## lines 58-66
  58 
  59 
  60 def check_existing(root, seed):
  61     """First step of every launch (supplement 03 item 7): this seed already has a recorded state or access record ->
  62     refuse at once; nothing is written or changed."""
  63     if str(seed) in run_status(root) or os.path.exists(os.path.join(root, 'run', 'ACCESS_%d.jsonl' % seed)):
  64         raise Stop('attempt_consumed', 'this seed already has a recorded attempt or state')
  65 
  66 
## every line holding the expected text
64:        raise Stop('attempt_consumed', 'this seed already has a recorded attempt or state')
## the member table of dev33
95:659fa83f6c0e5be6befa7cd12f33cfc69e5bbb98408456a1db5c30ec8d78b517  womdr/seed_main.py
## the check's anchor
47:ANCHORS = '''B|womdr/seed_main.py|63|raise Stop('attempt_consumed'
~~~~~~

## 附三：破坏性命令扫描原始输出（`s12\records\S36_scan_s35_stop.txt`，`960352250edbb19139a2914b136db4ac522c65e465d09867c61988e7183f79a8`）

~~~~~~text
script s36_scan_commands.py sha256 before ee3f63bac7655a436f0cf4c446298d9af63e196b35c6c75b3d59194d2dc82216
runner sha256 46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98
args 
start 2026-11-23 01:41:09 +0800
===== output
window (UTC) 2026-11-22T17:10:08.782Z to 2026-11-22T17:40:59.639Z | distinct tool calls 179
by record {'main': 45, 'agent': 134}
tools {'Bash': 24, 'Write': 8, 'mcp__ccd_turn__update_plan': 9, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 2, 'Workflow': 1, 'Read': 88, 'Grep': 44, 'StructuredOutput': 2}
## 1 shell commands 24
17:10:53 main REDIRECT | cat >> "$M/cl436-supp12-resumed-cl530.md" <<'EOF'
17:10:53 main REDIRECT | - take arms.run HWM from raw `marks_<seed>.jsonl` (RUN.json phases vanish if any end mark is missing); second copy in out/formal_run.txt.
17:10:53 main REDIRECT | - "end formal_run rc 0" in t11.log / t33.log proves nothing: read each seed's rc in RUN.json and category in stdout_<seed>.txt.
17:10:53 main REDIRECT | echo "- [CL436 correction 01 sent; report 12 waits for both runs](cl436-supp12-resumed-cl530.md) — aa875d69; formal_run rc 0 in master log proves nothing, read per-seed rc + raw marks; report 12 owed with gap table r3" >
17:21:47 main REDIRECT | cat "$SRC" > SSH_s11_r10_wait_formal_cohort.txt || exit 3
17:24:12 main REDIRECT | cat >> "$M/cl436-supp12-resumed-cl530.md" <<'EOF'
17:24:12 main REDIRECT | echo "- [CL436 CL542: correction accepted, one freeze blocker](cl436-supp12-resumed-cl530.md) — report 12 gap table needs closure per gap; seed 2/3 budget refusal blocks freeze; agents permitted again 01:23" >> "$M/MEMOR
17:25:13 main REDIRECT | } > s12/records/ERR_B07_anchor_diagnostic.txt
17:25:27 main REDIRECT | diff -u build/build_gaps_r2.py build/build_gaps_r2b.py > records/D10_build_gaps_r2_vs_r2b.diff
17:26:06 main REDIRECT | cat >> "$M/cl436-supp12-resumed-cl530.md" <<'EOF'
17:40:34 main REDIRECT | } > records/ERR_S35_anchor_diagnostic.txt
## 2 script bodies
# s12/build/build_gaps_r2.py 107736078e4c8738389f8afe74d5cd7a12c2b149e1c0f6a82f9f8e7769740c3a
# s12/build/build_gaps_r2b.py 59e59eac9086518ef5afcf8ff0c743dac8ef45d9c7abfbca23a81144d20be235
# s12/build/build_review_records.py ef976046c4c2cfc70040f32dc8dead0895a065aaa2471bcaf0c5f4e35b0029f7
# s12/build/build_scan_s30.py 3277e59ed8848a6113d6d2b20cf54668317c42a7c4cb2e42198b55dc37b330df
# s12/build/build_scan_s36.py 0d65b6618f055e31c87503325d48de54a6f3bbda97fa163f86f73669117725f5
# s12/check/run_check.sh 46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98
   REDIRECT | } > "$OUT" 2>&1
# s12/check/s30_scan_commands.py 7e9ef1fa3d0121ee58ea8065bff56c3cb3834284e218b5a3b5cab8bceec4d9c1
  (a scanner: its own patterns are not printed again)
# s12/check/s31_assemble_correction.py 3194a95b528863fa1ffd77fa64eb5699e3a78bc48b367a806b2098093e57a484
   DELETE | - 删除、移动、终止进程：0 处。第 1 项的 DELETE 是一条只读 `grep` 的检索式里含有 `del `；第 2 项的 DELETE 是上一份报告说明文字里的同一个词。
# s12/check/s32_cl542_open_points.py 2a572b1fa01b0daef2c6c6e84c0797e9017deba2b0fc4cf7ecf6d37b66bfcd9c
# s12/check/s33_workflow_scope.py f1bab9111365ce2dc415741612e424e1916c147392f729033a5ff20f261873a8
# s12/check/s34_review_record.py f40ed12cd213b3b49be2ef3e6d88c296a8c7ac1d1b7cae88ac1e054465d3ad9d
# s12/check/s35_gap_review_findings.py bfbabf6db2ff9a2dc3361c48b56f682982c94e3b8108ca05b232afa404cd38b6
   OVERWRITE | J|standin/harness.py|552|shutil.copytree(run, d
# s12/check/s36_scan_commands.py ee3f63bac7655a436f0cf4c446298d9af63e196b35c6c75b3d59194d2dc82216
  (a scanner: its own patterns are not printed again)
# s12/tests/t33_counted.py 8808d73541aae2310931ef51b16b2dca2399b740f5f9d109ff0a066bc68dd3a4
   DELETE | del sys.argv[i:i + 2]
# s12/tests/t33_make.py bee8829f400bd90edc44727b34b7adf152913f17da417855ab692a478e6865dc
named in a command, not a script of s12/{check,remote,build,tests}: ['analysis_core.py', 'census.py', 'cohort.py', 'dev_spine.py', 'entry.py', 'environment.py', 'harness.py', 'harness_more.py', 'hooks.py', 'inputs.py', 'item11.py', 'items18.py', 'joint_main.py', 'm_timed.py', 'preflight.py', 'projection_sign.py', 'projection_sign_joint.py', 'provider.py', 'readings.py', 'reference_predictors.py', 'release.py', 'scoring.py', 'seed_main.py', 'statistics_core.py', 'step1a.py', 'wrappers.py']
## 3 file-writing tools
17:10:36 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s31_assemble_correction.py
17:23:25 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s32_cl542_open_points.py
17:24:48 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\src\GAPS_BODY_r2.md
17:24:54 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\build\build_gaps_r2.py
17:25:26 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\build\build_gaps_r2b.py
17:37:04 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\build\build_review_records.py
17:40:15 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\check\s35_gap_review_findings.py
17:40:57 main Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\build\build_scan_s36.py
## 4 stop, agent, workflow, skill tools 1
17:25:57 main Workflow None
## 5 remote calls in shell commands
## 6 tool calls refused, denied or failed, and shell outputs holding a traceback 1
17:40:16 main Bash Re-derive every adopted review finding by script
## 7 files delivered or fixed, recomputed
same 432332e39c9e79d02e0a09c60c90d1697b58b0a121cb5d1a0a4c17f21dffaa7e REPORT_CL436_SUPPLEMENT_10.md
same d5ae1f9373144091333f82e4640298c76b21dcb7c0dd033e5125750fa0681c14 FREEZE_CANDIDATE_CL436_dev32.md
same 322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md
same 097e00a79f87615be8fc80e7d5cc2a0d530d3212f009c2e0b73caefae775219c CODE_SHA256SUMS_CL436_dev32.txt
same 9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b s10/stage/dev32.tar
same be48f03454c332b844aec56b7cc513af62034a4d84514e1ce9b1ae2e3a8a57c5 STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J.md
same 25080095c106c9e16384a96c920f7bad75901e9613c82a00545566fe015935e6 STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J_r2.md
same 5c046ffa7170f92daa715f0a26af502eec9ddb421e3e9827531e04159c3e1c58 STOP_REPORT_CL436_SUPPLEMENT_12_RULE13.md
same d4a05788bbe1537d2a0f51a19273370862f3064eed52036297b81a82806555cb STOP_REPORT_CL436_SUPPLEMENT_12_SSH_COLLISION.md
same aa875d69fd688a7052e2b82078275312d42eb1037af8dc1cb68d0533688141a9 CORRECTION_01_CL436_STOP_REPORT_SSH_COLLISION.md
same bfbabf6db2ff9a2dc3361c48b56f682982c94e3b8108ca05b232afa404cd38b6 s12/check/s35_gap_review_findings.py
same 07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e s12/stage/dev33.tar
same eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5 s12/stage/dev33.tar.sha256
same ecdb9d73c35e434b5ebfaa9bb09a952ec114ac8978a78166b8091d485a8e5411 s12/stage/dev33_vs_dev32.diff
same b3d9118511c96a5700bbb4eaa42f034f6651c19ceccf40fd46cea87251f02772 s12/stage/dev33_vs_dev29.diff
same 2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa s12/preaccess/s1_prepare_check_r2.py
same 19fc760f0e040a2c4ff8772e812ea14714d82622f4f2797a43c2fc7a6fbea560 s12/tests/TESTS.sha256
same 76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4 s12/remote/master33.sh
same 4ca67de9e3561b4c96653dd2e8051f9c2698f48b3437139c2cbc6a5becd798f1 s12/check/s01_item_J.py
same 0acbabff31276bad131c62d2e05ee3be3a669dd3f6f04190e71a522b086c396f s12/check/s01_item_J_r2.py
same c38e63d7fff65c04f2bf5300c06d4efbdb591c5e95a87049effb0c256db578fe s12/check/x04_judge_rss_rehearsal.py
same 470ef5b4d52bf0457c821ff74c857a61c37aa3daf08c50e8d5704fb2a2ecb90b s12/tests/m_rss12.py
compared 22 | different 0
## counts {"1:REDIRECT": 11, "2:DELETE": 2, "2:OVERWRITE": 1, "2:REDIRECT": 1, "3:created": 8}
===== end rc 0 2026-11-23 01:41:10 +0800
script sha256 after ee3f63bac7655a436f0cf4c446298d9af63e196b35c6c75b3d59194d2dc82216
~~~~~~
