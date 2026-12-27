# CL1229 r2 and CL1229A r3 | Wayformer nuPlan B synthetic rehearsal and 241 inventory [C01][C03]
Tier 1 - Incorrect attribution could authorize an unverified entry. Preserve the two attempts and withhold production admission.
Action: read-only

2026-12-15 Taipei. Executor to 科研（9）. Research-core and research-analysis. **Two synthetic successes. Production remains blocked.** This is evidence for section 3 of B. It establishes repeatability of the revised synthetic path on this host and input. It does not validate a real reader, owner credentials, scientific performance, the application or 7b [C01][C02][C03][C04][C05][C07][C70][C71][N01].

## 1. What matched

Both 241 CPU trials used synthetic system 20261229 and the same invented 77-window input, control, code manifest and binding. The driver compared all 236,889 bytes of the two HANDOFF.bin files in memory and independently compared SHA256. Each parsed to 70 arrays and serialized back to its original bytes. Shared digest prefix ba7e759eb0b3a025. Full digest in both receipts and both ACCEPT lines. The binary files stayed under /home/thsxw/cl788/cl1229_synth_r2/runs/{trial_A,trial_B}/sealed/s20261229 on 241 [C15][C43][C66][C70][C71][C72][C74].

| Trial | Taipei publication slot on Dec 15 | Exit and channels | Receipt / envelope SHA256 prefixes |
|---|---|---|---|
| trial_A | 00:07:26 | 0, stdout and stderr empty | e0609bfc / 16d08897 [C70][C71][C72][C73] |
| trial_B | 00:07:34 | 0, stdout and stderr empty | faacb253 / e7add77c [C70][C71][C74][C75] |

The public receipts differ in launch_id and receipt_utc. The seal envelopes differ in launch_id and sealed_utc. The names were assigned in advance to separate the attempts. The slot depends on launch and worker readiness. Mock approval digests bind their respective attempt names and also differ. These fields are outside the deterministic handoff. The PC verifier reconstructed the raw result, audit and both pairs of receipt and envelope bytes from the logged output and matched their reported hashes. No private binary was copied to the PC [C15][C18][C42][C43][C66][C68][C69][C70][C71][C72][C73][C74][C75][N01].

| Acceptance row | Observed evidence and boundary |
|---|---|
| Wrapper and authority | Both isolated shells passed simulated control, scope, policy, permit, binding, code and per-attempt identities. Each created its own SIMULATED record. In-memory bad binding and altered scopes were rejected. No real signature or custodian claim [C15][C16][C17][C70][C71] |
| Supervisor and worker | Each fresh root passed lock, snapshot, code and six synthetic input identities, worker execution and receipt verification. The measured fold sizes 17, 16, 14, 16 and 14 sum to 77. No extra launch for negative cases [C15][C18][C19][C71][C72][C74] |
| CPU | Worker acceptance required isolated Python, bytecode disabled, nice 19, CPU, hidden CUDA and four-thread settings. Device mutation rejected. Package metadata and binary identity were checked separately [C15][C19][C25][C48][C58][C61][C71] |
| Publication | Each success passed the fixed receipt encoding, zero nonfinite flag, null H5 field, slot checks and single public receipt check. The mutated status was rejected. No claim about interrupted publication or 900-second timing [C15][C18][C42][C71][C72][C74] |
| Synthetic artifact | The driver checked the zero permission modes and briefly enabled owner access for the synthetic verification, restoring mode 000 in finally blocks. It checked the envelope, identity, input digests, payload digest and serialization. Wrong system rejected [C15][C19][C43][C70][C71] |
| Repetition | Direct bytes and hashes matched. One-byte negative examples rejected. The second launch followed the first successful verification. No disagreement or repeat attempt [C15][C66][C70][C71] |

## 2. Per-host deployment evidence

Production and synthetic targets are separate. C25 is the production preplacement inventory for /home/thsxw/cl788/wf1206 and the permitted interpreter environment. C69 is the placement record for /home/thsxw/cl788/cl1229_synth_r2. Both name source, target, identity, actual evidence and observation times. No production file was placed [C03][C06][C22][C25][C26][C31][C32][C69][N01].

| Production inventory at 00:00:40–41 Taipei | Count | Disposition |
|---|---:|---|
| Interpreter and package RECORDs | 167 | Interpreter executable hash and full version match. All 166 ordered package name, version and RECORD tuples agree. This comparison does not measure installed payload bytes [C09][C10][C25][C29][C30][C31][C32] |
| Additional metadata files | 166 | Observed individual metadata hashes have no separate reference file digest in sign.json [C09][C25][C30][C32]. Marked UNPINNED, excluded from match count [C09][C25][C30][C32] |
| Project files | 49 | All individually MISSING. These are the 43 ordered code files including shell, supervisor, worker, scorer and frozen dependencies, plus launcher, sign table, plan and three seed bindings. Host code-manifest digest unavailable. PC ordered digest starts 920f77ad [C09][C10][C25][C26][C27][C32][C39][C44][C45][C46][C47][C52] |
| Deferred references | 33 | Includes 27 restricted paths, three unresolved ledger-member sets and three checkpoint identities. No probing or hashing of the referenced inputs. Checkpoints are identity references in this fit [C25][C26][C27][C45][C46][C47] |

The 415 rows above include references and contextual metadata. Zero conflicts among observed comparisons. Missing files and deferred evidence preclude admission. System utilities were checked for presence in the simulation preflight, with no claim of a reference binary digest outside the approved access block [C06][C25][C30][C58][C69][N01].

Synthetic placement ran at 00:06:57–00:07:00. After the exclusive account-owned root, capacity, anonymous link, fsync, lock and mode checks, all 48 target files were confirmed absent then individually created and verified. All 48 matched again before the sole tmux dispatch at 00:07:16. Zero missing after placement and zero conflicts. Source and target hashes are paired in C69. The synthetic ordered 43-file digest starts b7f842bd. The first collection at 00:07:25–26 was pending. The 00:07:42 collection returned SYNTHETIC_PASS [C12][C13][C14][C22][C23][C48][C57][C58][C59][C60][C61][C62][C63][C64][C65][C66][C67][C69][C70].

## 3. Differences and limits

- The production shell path was redirected to simulate.py in a private tmux session. The launcher retains -IBS, host, Python, ordered packages and code checks. It uses a synthetic seed, extra attempt argument, isolated paths, mock schema, administrative digests and distinct local intent and end records. There is no real journal, custodian, signature verification, release, unlock, production reservation or live attempt [C08][C10][C15][C16][C17][C24][C44][N01].
- The production realbind table was replaced by unconditional refusal. Supervisor and worker restrict mode and system, with added root and CPU checks. The worker omits the production full-recordings digest. The shell, realbind, supervisor and worker account for the four changed entries in the 43-file manifest. The other 39 retain production source hashes. C24 also compares the launcher and fixture. Additional simulation driver, platform and file table are enumerated in C22–23 [C15][C16][C17][C18][C19][C20][C21][C22][C23][C24][C39][C40][C41][C51][C69].
- The CL1025 generator uses seed 42 and family A with label seed 1. Its H5 writer was removed. Generated history, features, folds, ledger and in-process stand-ins replace the real 2,915-window reader path. Two repeats of one invented system do not exercise each of the three production systems. Delay, period and cap were 2, 1 and 1,800 seconds versus 900, 900 and 28,800. Synthetic readback and driver audit go beyond formal visibility. No new proof for actual H5 access, real authority, unknown exits, crash recovery, subsequent action application or label join [C01][C05][C07][C08][C15][C19][C21][C24][C37][C38][C70][N01].

## 4. Audit and remaining decisions

The PC WSL directory lacked anonymous file support and isolated PyTorch. The initial read-only SSH connection was denied by the sandbox. The logged authorized inventory succeeded on 9044. An early local guard stopped on a mistyped wrapper digest before connecting. The packaging tool initially failed to decode UTF-8 under the PC default. It retained and validated the two identical partial files, then finished with explicit decoding. The first plan failed on five citation and expectation flags. The corrected r2 plan passed before host placement, with the same execution bytes. No trial was used to repair a mismatch [C03][C11][C27][C29][C31][C32][C34][C49][C50][C53][C54][C55][C56][C57][C71][N01].

Logged request bytes for 9044, 9049, 9050, 9051 and 9052 are paired with metadata and outputs. Request files may contain Windows newline conversion. The verifier compares the request digest from the wrapper metadata with the actual input script bytes. All retained evidence stays local or within the authorized host root. No Drive transfer, original journal access, protected input access, production write, cleanup or registration change [C11][C29][C31][C32][C33][C57][C60][C63][C65][C68][C69][C76][C77][C78][C79][C80][C81][N01].

The first report was retained with one citation-placement refusal. Revision 2 attaches the metadata source directly to the affected sentence. No execution or result changed [C82][C83][N01].

Return to 科研（9） for section 3 review. Remaining work needs separate authority for production placement and post-placement verification, signed source and per-attempt documents, journal and CL286 coordination, walkthrough, independent review and final release. No formal B attempt or 7b action follows this report [C01][C03][C05][C06][C07][C08][C25][N01].

```claims
C01 | sha | T5\cl1229_wf_b_rehearsal\DISPATCH_CL1229_WF_B_r2.md | 22417e959da7b524b6fa70412d052a2f4358cdfba947157a1a826ce688834a65
C02 | sha | T5\cl1229_wf_b_rehearsal\CLAIMS_DISPATCH_CL1229_WF_B_r2.txt | 949467e384ce23b17b1311d096af735e001d18133346a8f4c47a919840137f62
C03 | sha | T5\cl1229_wf_b_rehearsal\SUPPLEMENT_CL1229A_SYNTH241_r3.md | 3b2877f1fe9cdccd30401082aecada2292609f256e421504f91b8fe8938eb61c
C04 | sha | T5\cl1229_wf_b_rehearsal\CLAIMS_SUPPLEMENT_CL1229A_SYNTH241_r3.txt | c6fc2b12953b667fc5e0587524ec6109a8792db7248da98dca37c52d11da0998
C05 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C06 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_GATE_SUPPLEMENT_r2.md | ef5e392410df17f9585aff64016b1b3f82ae7d1c08963584e3965722e30ff6b1
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\sign.json | 9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\place.sh | 13e40dc84182c7640570ac4768872ca5914028468b9853f2baf65aa00a756987
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\run.sh | a51042fba3bb90133220f4175c5c1810ddb198a219c2b3af538335f27048b8ea
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\collect.sh | 2b4192b63fe44f22ce593d690717bc94087af4507c40bc1281c5fe9fb4de43d8
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\exercise.py | 4d8396ddc59e177036116785e563ebc6ebada7697566dee33b7e9713c265ca52
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\simulate.py | 4941596fd4569f49b84045e0333988f5c61d9922f37772116cd4e479c2f18ff1
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\launch\blindfit_launch.sh | 9503b99e8714eff4222f5ff1b20f14bb6516278737809e16ef03ed989fcdab5d
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\supervisor.py | 92371c050251ed5b8852d35ac46ba22aa906ea7d7835c95c271a6d9681f90c6f
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\worker.py | 0cd5cbd856aef7750e27d5077b9a4a8afb275ede27758d7d9777f66022c92c38
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\realbind.py | b0deecdf6f9b16fe6586eab18d1e6e52bab659fe53ea30e418d3559f4f53b09d
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\tests\standin_data.py | 9d0f0d6f4c1bc85105da455c2ba52b25777577f27d619ec935cf6067956c3aab
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\landing.json | faab7c8fefd72d30a8487dea5ce03906216dafa8e1ee6ad44e6a3a19f1a5c741
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\files.json | 05ba70a7413e4347de35f72fd3ef3aa61600d3db4e49c50bbc40958ab594a4c0
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\changes.diff | 0dc8d1a329f0f66b20455ecdb121b326127e2c2f96aefac819f0b2bec7e17fb3
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\inventory.json | 132856aba600f0a2471411076a5fe86a5496b1b18620cae4bc2b52cc6f93a99a
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\expected.json | 073c89ef8fc05a95ce7e1ccbe6b90fb09e42b99da8346d35072e6c295987ec72
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\prepare.py | 949e229de131f5a3a46b36b87bd02286fd622ed4741f2e0b77f2d120f1beeaff
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\readonly.template | 139abcd48f5a53ac6a716b294ca1111c280bd05f4aa26634eef04b3e9ba34598
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\readonly.sh | 6d0f067de7f21c2e44b2c6cf53fce389523601fd05f1726d8a34a1ecef57be32
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\inventory.py | 9088563e9e6571ec3b99859e302cfc09f11b8e43bdd168ee95b45d837607ca49
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9044_10.4.42.241\meta.json | f645da7db77eab412b831685a1e934892586e28500cf9b08d84d348d686cdfb8
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9044_10.4.42.241\stdout.txt | 343b22c5deeab6391fc178f39ae1c5cfff7e50aa6dae18b4264c00a51445fd9e
C33 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9044_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\make_package.py | 51fc17b691b6b9564907812039e96659fbd004d6bec56025fcce8791ca56d648
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\remote.template | 4950632d6599e85bacac58c0a901fe8100cc7cd806db7640351b1f868e288fd7
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\remote.py.in | e8668f1e7e305ea0db75437ead8b908fb8065b85150df2b6e8b5c40d4a9bbaee
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\blindfit_wf_a01\tests\standin_data.py | 5d2c8f9a626df165fcdd8c9c93d7a8421d4af86418b841a62c79195e33559d93
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\blindfit_wf_a01\check_cl1025_blindfit.py | 8c72d74c3981d688eee6393fd0f610c02d31dc825c8e5e8802f86ce59000974f
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\codefiles.py | b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\supervisor.py | 256a25eec8ae0dc0b7b1a6026f3fe68ee038fcdd06dd0450a29a9ce3cfdc5476
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\seal.py | 2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\platform.json | 4c71644105dbba8f1f20c34ab20c3c57cb3cc3412e4d6dfae7a1662e52cd5f7e
C49 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9043_10.4.42.241\meta.json | 98a5b855faa6630cd73ee41f311cbfe563cdf151fe0dd209286c995874c664d7
C50 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9043_10.4.42.241\stderr.txt | 74d55c98ab6da1cbe2dda305535652925ee1e910995e6ed19f1ec5c3fb22bcfe
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\realbind.py | 6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\PLAN_CL1229A.md | a4badb07ea1f5ea767d53cf299b244f69e3791f4cf58164b3c0742cf96f64fb7
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\CLAIMS_PLAN_CL1229A.txt | ebde6d5b8ba7930469b7ce3b151e840764a18fc2844cc00600a3d8b083a34670
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\PLAN_CL1229A_r2.md | 60e10f4d8c6eb816064aa1be84a2a9d7b78f5bbc9bc723d21457648134715c25
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\CLAIMS_PLAN_CL1229A_r2.txt | 8b72b154520a425ae83520335282c586a836e0cd212bc9d225518651f63b8148
C57 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9049_10.4.42.241\meta.json | 9e743df5c4fd405cde5b06f3eef521bf8cf2f54cc41c77b9850614229eaa079c
C58 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9049_10.4.42.241\stdout.txt | 253f7b672bacc1c574a3a4fd4f7d7146ac213c4b21de2fde9ec367eb88ecdc3b
C59 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9049_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C60 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9050_10.4.42.241\meta.json | bf8773c2d4694882316e9adb745b05e6d273985d90d2e491d59ccf05b917a6d3
C61 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9050_10.4.42.241\stdout.txt | 970e5bb17f7c6cd5d491fa4f05ede73cdbb4aa752d5489dd7447fe136a6ab43b
C62 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9050_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C63 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9051_10.4.42.241\meta.json | f4f0231562dfa0853d8b1f27385d8a6c3ac729bd23d62eed0378162fe6e2f3b3
C64 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9051_10.4.42.241\stdout.txt | 4e513b96875d10b22ee6831c36ddaee6d3a6bcb6eb9678d3b4ab3b3271a92e15
C65 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9052_10.4.42.241\meta.json | 68d6f1e8800f7faa1715491939f46cca001bdd78108486c7e416a29055b632d3
C66 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9052_10.4.42.241\stdout.txt | 795ba3f665cb361e022fc34c282498acc315b72f65b7e5962f623763c3bfff83
C67 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9052_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C68 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\reconcile.py | 41b410a29efe9a7c96fd9a58fb710435241a29fd0a6879a1be8e05612d6815af
C69 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\deployment.json | a4fbed21e52ed8bd47ed22d87138a845031c7359f91f6c727a8c8223b6a7d79c
C70 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\result.json | 02b79f5a76d1ab75d65877568e7dfb21699b5acdb34a1213daa9dcbe5039aa69
C71 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\audit.txt | 74712d53d9fe4e825c14feb5fc0f1cfc01c8508ab56ec4a66c9564bdbff1fa55
C72 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\trial_A_receipt.json | e0609bfc636e0b19afb558611c0a76509cc6a7bdf2318f26b64061408e30577c
C73 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\trial_A_envelope.json | 16d088972224990d8e8e1f7aa73e216f98bcb6d9c42c27f444318750282e2729
C74 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\trial_B_receipt.json | faacb25328691d2c0715f64f0b93b1905731b265332114c1626358fe46637ba4
C75 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\trial_B_envelope.json | e7add77c576e6a3e2969b34caddbb5fa7977c7feb20a9be3d47d0f7838a69edc
C76 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9044_10.4.42.241\request.txt | 4e1c73952686151f34cc102423c59c452da2b393ff396d59bed770212e9e5c2d
C77 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9049_10.4.42.241\request.txt | 5e704b846ec4b0c14e6e5557a43705f58e43069cd93e9f2bf2fb8e7ef9346f19
C78 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9050_10.4.42.241\request.txt | ae954deea53ad89ee9b0c5d4f0e1d30213984af36f6c5d284da468986effae05
C79 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9052_10.4.42.241\request.txt | 78a98b0698c630a30d9ef24a75960058011fb9f301f5feb2a7241e950e1f865f
C80 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9051_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C81 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9051_10.4.42.241\request.txt | 78a98b0698c630a30d9ef24a75960058011fb9f301f5feb2a7241e950e1f865f
C82 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\REPORT_CL1229_B.md | f530c94c182abf58df67a98847fbd461580c44cd85531ca24dab1d3df97e8203
C83 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\CLAIMS_REPORT_CL1229_B.txt | cf151f96fcd9d79cc42bea3bcfa4d33bec308182b2c60c54d6a902da85cfde90
N01 | nocode | Executor declaration, proposed procedure, scope, limitations and pending decisions
```
