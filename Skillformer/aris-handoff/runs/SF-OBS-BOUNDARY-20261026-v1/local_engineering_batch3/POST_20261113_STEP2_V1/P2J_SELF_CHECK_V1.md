# Package 2j self-check V1 (2026-11-19): amendment v6.4 cap, chain s2ej

中文摘要：
- **做了什么：** 按设计 V3（CODEX_REVIEW_ATTEMPT64 PASS）从已冻结的链 s2ei 和 prepare v2c 派生出链 s2ej 和 prepare v2d。
  - 功能改动只有上限规则：38,400 步的非 E-det 批次每次运行必须正好 64,800 秒，并引用确认过的 v6.4 文本（e4c19638…）；E-det 和其他批次仍是最多 21,600 秒、不带引用。
  - 旧格式（v2c，带 v63 键）的配置会被格式和键集合检查拒绝。
  - 其余文件只换名字；supervisor v17i 和 remote v18i 原名原字节复制。
- **测试：** 6 个 241 套件全部通过（上限与格式、固定时钟截止时间、2i 的三个回归套件、执行器探针对比）。
  - 第一次运行 t241p2j1 中截止时间套件有一项因测试代码自身的错误（读错了异常里记录的位置）报错，被测代码没有问题；
  - 改正后单独重跑 t241p2j2，6/6 通过。
- **本地 walk（j2w2）通过：**
  - 测试专用的 E-det 历史和报告经真实代码达到 COMPLETE_VALID；
  - 8 行 Q2a 批次在 64,800 秒下生成，动作窗口 538,080 秒，执行器启动后注入的拒绝回复让它停在 RELEASED_NEVER_STARTED；
  - 收尾工具路径正确；没有 E-det 历史时生成被拒。
- **需要知道的限制：** 8 行批次的本地硬超时为 538,655 秒（约 149.6 小时），加上批准最长 7 天，配置的到期时间只能落在一个约 18 小时的区间里（第 6 节）。

## 1. Files (SHA-256)
| file | SHA-256 | kind |
|---|---|---|
| P2J_BUILD_PARTS/derive_chain_s2ej.py | 7b3c3914… | deriver |
| P2J_BUILD_PARTS/derive_tests_p2j.py | 2f291660… | test deriver |
| P2J/prepare_step2_v2d.py | 1ad90ae2… | functional (from v2c c8f59fa1) |
| CHAIN_S2EJ/a4_action_common_v26j.py | 131c629a… | functional (from v26i e7b1d27d) |
| CHAIN_S2EJ/bindings_s2_v2j.py | 72106e71… | import swap (from v2i f4afa672) |
| CHAIN_S2EJ/a4_action_gate_v26j.py | 717036cc… | name swap |
| CHAIN_S2EJ/a4_action_runner_v26j.py | 5648f8b5… | name swap |
| CHAIN_S2EJ/a4_detached_accept_v17j.py | c8f814fd… | name swap |
| CHAIN_S2EJ/accept_evidence_v2j.py | cc8602b4… | name swap |
| CHAIN_S2EJ/execute_delegated_action_v16j.py | fc5d2303… | name swap (from v16i) |
| P2J/finish_proven_withdraw_v1j.py | d91e2dc3… | name swap (from v1i) |
| CHAIN_S2EJ/a4_detached_supervisor_v17i.py | c0840cc8… | byte copy |
| CHAIN_S2EJ/a4_detached_remote_v18i.py | 43823bb3… | byte copy |
| CHAIN_S2EJ/walk_s2ej_v1.py | 3f8ac461… | local walk (test only) |
| P2J/test_p2j_cap_v1.py | 86ac5302… | suite p2jcap |
| P2J/test_p2j_deadline_v1.py | 203f5cbc… | suite p2jdeadline (after the harness fix, section 4) |
| P2J/test_p2j_probe_v1.py | d17c93c4… | suite p2jprobe |
| P2J/p2j_fixture_v1.py | 0c16c652… | derived fixture |
| P2J/test_p2j_remote_v1.py | 93c14806… | suite p2jrem (derived) |
| P2J/test_p2j_gate_v1.py | 9fe7c608… | suite p2jgate (derived) |
| P2J/test_p2j_receipt_v1.py | 412db5be… | suite p2jreceipt (derived) |
| FIXTURES_P2J/AMENDMENT_V64_E_RUNCAP_DRAFT_V2.md | e4c19638… | byte copy of the confirmed v6.4 V2 text |
| ../POST_20261110_FORMAL_CHAIN_V1/run_server_tests_241p2j_v1.py | bcf7e984… | 241 runner layer |
| P2J_REVIEW_DIFF_V1.txt | b58e8c46… | every derived file against its frozen source |

## 2. Design V3 to implementation
| design item | implementation | evidence |
|---|---|---|
| 3: prepare v2d: CONFIG_SCHEMA bump, `v64` replaces `v63`, V64 constants, cap_rule "V64", the `v64` shape check | PREPARE_EDITS (8 asserted replacements); deriver asserts no `v63`/`V63` token remains in code | diff; p2jcap 1 and 2 |
| 3: common v26j: V64 constants, v64_cap_rule replaces v63_cap_rule and its call, prepared() imports v2d, P2J on the path, CHAIN_FILES names v2d and v1j in P2J | COMMON_EDITS (6) + whole-function replacement (asserted 11 `v63` and 3 `V63` in the old block); post-derivation import asserts | diff; deriver output; p2jcap |
| 3: bindings v2j imports v2d (V2 NB2) | token swap (asserted count 1) | diff; walk J1 |
| 3: name swaps (gate, runner, accept, evidence, executor v16j, finisher v1j) | asserted token counts per file body | diff; p2jprobe; p2jgate; walk J2 |
| 3: supervisor v17i and remote v18i byte copies (V2 NB3) | COPIES with frozen SHAs; same names | cmp in the diff file |
| 3: sweep | no CHAIN_FILES member outside CHAIN_S2EJ names an s2ei module or prepare v2c in code | deriver run |
| 4.1 helpers: 64,800 with v64 accepted; 64,799 / 64,801 / 36,000 with v64 / no pin / v63 pin / other bytes refused; E-det 21,600 no pin accepted, 64,800 or a pin refused | p2jcap Helpers (each case through both helpers; Q2a and Q1 rows) | 241 run |
| 4.1 entry points (V2 B3): v2c schema, added v63, v2c config, missing v64 refused through prepare.build and common.task_config; valid config reproduced byte for byte | p2jcap EntryPoints | 241 run |
| 4.2 run_one with a fixed clock; recorder at supervise_and_accept; fixed startup GPU observation (V3 NB1) | p2jdeadline | 241 run |
| 4.2 per-clock entry boundary 65,400 / 65,399 (V3 B1) | p2jdeadline test_2 | 241 run |
| 4.2 admission 65,460 PASS / 65,459 DEADLINE | p2jdeadline test_4 (evaluate_guard) | 241 run |
| 4.2 old cap 36,000 → soft 35,400 | p2jdeadline test_5 | 241 run |
| 4.3 derived suites, fixture with v2d schema, 64,800 s, `v64` and the amendment file (V2 NB2) | derive_tests_p2j (asserted counts; no `v63`/`V63_FILE`/`36000` token left) | 241 run |
| 4.4 walk: test-only E-det COMPLETE_VALID; b96N eight main rows, W = 14,400; launch with injected refusal; finisher path; PENDING refusal | walk_s2ej_v1 J1, J2, J3 | j2w2 PASS |

## 3. Adversarial self-check (cases I tried to break it with)
| # | attack | expected | result |
|---|---|---|---|
| 1 | a live v2c config (b3's config.json) offered to prepare v2d | refused: key set and schema | p2jcap `v2c_config` |
| 2 | v2d schema with both `v63` and `v64` keys | refused: key set | p2jcap `v2d_with_added_v63` |
| 3 | v2c schema string with a valid `v64` pin | refused: schema | p2jcap `v2c_schema_with_v64` |
| 4 | a valid pin to the v6.3 text under the `v64` key | refused: digest differs | p2jcap helpers `64800_v63_pin` |
| 5 | the v6.4 text plus one byte | refused: digest differs | p2jcap helpers `64800_other_bytes` |
| 6 | 36,000 s with the v64 pin (an old batch re-pinned) | refused | p2jcap helpers `36000_v64` |
| 7 | E-det at 64,800 s, or E-det with the pin | refused | p2jcap helpers Edet_Qa |
| 8 | a launch plan whose pinned config is swapped for a v2c config (common path) | refused by task_config before any control comparison | p2jcap EntryPoints, common column |
| 9 | an s2ei finisher (v1i) on an s2ej plan | refused (chain SHA differs) | walk J2 |
| 10 | a Q2a batch without the E-det history | refused "E-det is PENDING" | walk J3 |
| 11 | entry with 65,399 s remaining on any one clock | SpawnLate naming that clock; worker never reached | p2jdeadline test_2 |
| 12 | request seconds 64,800 while the scheduler passes 64,799 | refused before handoff (not SpawnLate) | p2jdeadline test_6 |
| 13 | floating-point drift at the exact boundary | M0 is an integer, so m0 + n and (m0 + n) − m0 are exact; the boundary is the code's, not rounding | p2jdeadline setUp |

Checked by reading, not by a new test:
- common v26j still puts P2E on sys.path (unchanged line from v26i). Nothing in the chain imports from P2E any more: CHAIN_FILES no longer names prepare v2c, and the sweep found no `prepare_step2_v2c` in code. A v2c module could only be imported by its explicit name.
- v64_cap_rule reads `config.get("v64")`; a config carrying `v63` never reaches it, because task_config calls prepared() (prepare v2d's check_config) first. p2jcap case 8 exercises exactly this order.

## 4. Test results (241)
- **t241p2j1** (probe j2t1_p CLEAR, 2026-11-19 15:13 台北时间; log ../POST_20261110_FORMAL_CHAIN_V1/SERVER_TESTS_t241p2j1.log):
  - p2jprobe 3/3 OK: v16j equals v16i on 36 fixture inputs and 4 adversarial edits (corrected from 34 after CODEX_REVIEW_ATTEMPT65 NB2).
  - p2jcap 4/4 OK: every helper case as in section 3. The valid Q1 v2d batch passes task_config, and prepare.build reproduces 25 files byte for byte. All four schema/key cases are refused by both entry points with "config keys or schema differ". 64,799 is refused by build.
  - p2jreceipt 4/4 OK.
  - p2jrem 3/3 OK.
  - p2jgate 7/7 OK.
  - p2jdeadline 5/6: test_2 errored in MY harness. drive() read `exc.args[0]`, but stage v20's SpawnLate keeps its record in `exc.record` (args[0] is the status string), so the indexing raised TypeError after SpawnLate had been raised as expected. One-line fix: `exc.record`. The code under test is unchanged.
- **t241p2j2** (probe j2t2_p CLEAR; log SERVER_TESTS_t241p2j2.log): p2jdeadline 6/6 OK.
  - Each clock hands off at exactly 65,400 s with hard M0 + 64,800 and soft M0 + 64,200.
  - At 65,399 s each raises SpawnLate with failed_checks naming exactly that clock, and the recorder is never reached.
  - Admission: PASS at 65,460 s; DEADLINE at 65,459 s (supervised_mono and supervised_utc together, or auth).
  - The old cap gives hard M0 + 36,000 and soft M0 + 35,400.
  - A request/scheduler seconds mismatch is refused before handoff.
- **Note on "mixed update counts" at the common helper:** rows of one Q segment all train the same updates, so a mixed batch reaches common's helper only with a row of another segment. It is then refused earlier, by the e_row segment cross-check ("not a row of the configured segment"). prepare's helper refuses it as "mixes update counts". Both refuse.

## 5. Walk j2w2 (local, test only; policy and ledger copies)
- J1: Edet_Qa pair b961 and solo b962 generated by prepare v2d at 21,600 s without a pin. The three rows were settled in the copied ledger (TEST). The synthetic evidence gave report reproducibility bitwise, release 2. Q2a b963 then generated:
  - rows: q2a_o/r_em_1e3_1001-1003 and q2a_o/r_eo_1e3_1001 (four head pairs);
  - every request at 64,800 s; max_parallel 1;
  - plan action_seconds 538,080 (= 8 × 65,460 + 14,400); local hard 538,655;
  - triple COMPLETE_VALID; Q1c gate five ACCEPTED_PASS plus q1c_r_f_1e4_1003 OTHER_STOP_REPORT bound to the proceed record 681e0aa9.
  
  The executor v16j launch got the injected LAUNCH_REFUSED reply: occupancy RELEASED_NEVER_STARTED, all eight rows launch_withdrawn.
- J2: b964 with a TEST row lock on row 3. record-result stopped with 5 rows pending. The s2ei finisher refused ("step-2 chain SHA differs"). finish_proven_withdraw_v1j withdrew 5; a second run withdrew 0.
- J3: without the E-det history, generation was refused (TripleStateError): "E-det is PENDING: no Q2 batch at any lane count".
- Run w1 stopped on my own wrong assertion (I compared c.action_seconds, the local hard limit, instead of the plan's action_seconds). Its evidence was deleted; w2 is the complete run.

## 6. Notes for the live Q2a batches (not in this package)
- **Expiry band for 8 rows:**
  - Corrected after CODEX_REVIEW_ATTEMPT65 NB4: the expiry gate uses the local hard timeout c.action_seconds(plan) = 538,655 s, not the plan window 538,080 s (a4_action_common_v26j.py 544-545, 951-963; execute_delegated_action_v16j.py 758-765).
  - At each gate check, the run authorization expiry (the config expires_at) must be strictly later than the server-clock equivalent of the check time + 538,655 s (about 149.6 h).
  - The approval expiry is the authorization expiry + margin, and it must be at most 7 days after the user's reply.
  - So the config expires_at must fall between the last gate check time + 149.6 h (server clock) and the reply time + 168 h − margin (the converted approval expiry is the authorization expiry + margin, and must be within 7 days of the reply), a band of about 18 h measured from the reply. The walk used now + 160 h.
- **Batch 2** (4 main rows + 3 joint rows): 7 × 65,460 + 14,400 = 472,620 s, about 131 h.
- **E-det release:** release 2 in the walk comes from synthetic timings. The real Edet_Qa evidence decides the real release. Q2 stays at one lane by the user's 2026-11-14 decision either way.
- **Edet_Qa runs first, on frozen s2ei.** That needs its own per-action review and delegated approval.
