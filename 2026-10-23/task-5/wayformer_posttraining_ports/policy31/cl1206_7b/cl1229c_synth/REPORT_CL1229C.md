# CL1229C | Revised Wayformer B synthetic acceptance on 241 CPU [C01][C02]
Tier 1 - Overstating this evidence could admit an unverified real path. Keep production closed and retain the complete record.
Action: read-only

2026-12-15 Taipei. Executor to 科研（9）. Research-core and research-analysis. **Three fabricated failure cases met their receipt contracts. Two revised end-to-end simulations succeeded and produced identical handoff bytes.** One tmux dispatch, no retries. This is engineering evidence about the corrected path and revised pair. It grants no production admission [C01][C02][C03][C04][C15][C63][C64][C68][C69][C75][C78][C79][N01].

## 1. Worker record to public receipt

The separate synthetic producer used the inherited pipe, binding snapshot and fixed wire encoding. It returned 3 in all three cases. The harness called the guarded supervisor, observed the decoder and first-slot function without replacing them, and compared each published receipt byte for byte with the fixed encoder. All three published FAILED, exit 3, with null H5, counts, fallback, m and handoff fields [C10][C16][C17][C18][C28][C29][C52][C53][C78][C80][C81][C82].

| Case | Input and decoder | Public nonfinite flag | Taipei slot on Dec 15 | Receipt |
|---|---|---|---|---|
| nf | Valid FAILED carrying 1 | 1 | 00:31:00, k=0 | 5a411a6634f7 [C17][C78][C80] |
| unknown | Valid FAILED carrying null | null | 00:31:03, k=0 | 42f75bc7be32 [C17][C78][C81] |
| bad | Incorrect magic byte, bit 1 still present, decoder rejected | null | 00:31:08, k=1 | 70b5fd706cb0 [C17][C78][C82] |

Delay and period were two seconds. The malformed record was deliberately sent after slot zero. All three receipts used the first eligible slot with publication ctime at or after that slot, mode 0444. The observed launch seconds and slot indices independently reconcile with receipt UTC. The first-eligible comparison to worker end was made inside the synthetic harness. The null case concerns an unknown bit in a known failed exit. It does not resolve an unknown administrative exit [C03][C16][C17][C77][C78][C80][C81][C82].

Each supervisor observed one pending-directory creation event and zero audited removal, directory removal, rename, truncation or tree-disposal events. The code preserves pending after the worker. The producer has no disposal path. This is scoped process evidence, with no filesystem-wide completeness claim. No residue was listed, opened, hashed or removed. The three cases establish forwarding behavior for fabricated records. They did not drive a numerical failure inside an actual fit or exercise a real reader [C01][C10][C16][C17][C18][C54][C78][C87][N01].

## 2. Revised success pair

The success driver used system 20261229 with one invented 77-window fixture, common binding and code table, separate mock controls and two fresh attempt roots. Both wrappers returned zero with empty output channels. The driver checked synthetic identity, six input hashes, CPU and four-thread settings, allowed receipt encoding, handoff serialization and mode 000 restoration after synthetic readback. Each file contained 70 arrays and 236,889 bytes. The host compared the entire byte strings and hashes in memory [C19][C20][C21][C22][C23][C32][C37][C75][C78][C79][C83][C85].

| Run | Taipei slot on Dec 15 | Receipt SHA prefix | Envelope SHA prefix |
|---|---|---|---|
| trial_A | 00:31:17 | 2e62bbc760b4 | f1ad0f503175 [C78][C83][C84] |
| trial_B | 00:31:25 | 45585bf30ffd | a3432f213254 [C78][C85][C86] |

The common handoff digest begins 6a08f2d1410b98c3. Full values are in C79, C83 and C85. The public differences were launch_id and receipt_utc. The outer seal records differ in launch_id and sealed_utc. The mock identities vary by attempt. None of these differences enters the deterministic handoff. The revised manifest and binding enter the handoff identity, so a comparison to the earlier package digest would not establish numerical agreement. The binaries stayed on 241 [C19][C23][C40][C77][C78][C79][C83][C84][C85][C86][N01].

## 3. Exact difference from dispatch C34 and isolation

Dispatch C34 is C10 here. The compact pair of unified diffs is C87. In both copies the mode check at source line 150 restricts the system to stand-in mode with no fixture switch. A guard after line 179 checks the corresponding run and binding paths. In the branch copy it also checks the three case names. All remaining supervisor lines, including the complete _run suffix and failure propagation, match C10. The two receipt and wire modules match the original bytes. Real binding always refuses [C10][C18][C22][C24][C25][C26][C27][C28][C29][C39][C52][C53][C77][C87].

- Branch manifest 37a9b4563876 covers seven files. It binds a fabricated child in place of the fitting worker, system 20261230, and distinct roots under cases. The harness is external to the supervisor. No success-path fixture permission was widened [C15][C16][C17][C18][C30][C38][C87].
- Success manifest 877298ea42d7 covers 43 files. The previous synthetic worker and its guard are unchanged. The exercise driver, simulated launcher and shell were redirected to the new root. No branch case can be selected through the success driver. The root change explains why the earlier CL1229B projection for the old root is not the final synthetic digest [C19][C20][C21][C22][C23][C31][C36][C37][C39][C44][C46][C48][C49][C56][C57][C58][C59].
- The mock approval checks, invented inputs and short slots retain the limitations of CL1229A. Neither synthetic package is an authorized production bundle. No real masks or inputs were used or changed [C01][C05][C06][C19][C32][C40][C41][N01].

## 4. Host evidence and reconciliation

The four supplied digests matched. The initial plan was retained with one missing inline citation. The r2 plan passed before placement with the same execution bytes [C01][C02][C03][C04][C61][C62][C63][C64]. The new 241 root /home/thsxw/cl788/cl1229c_synth was exclusively created under account UID 1000090 with mode 0700 [C12][C65][C66][C88]. The host checked free bytes, inodes, anonymous publication, fsync, lock and mode support. C88 contains per-file source, target, digest, preplacement, landing and immediate pre-run checks. All 57 new targets were absent and then matched twice at 0600. The interpreter and 166 ordered package RECORD digests also matched twice. No missing target after placement and no conflict. The package observation does not cover all installed payload bytes [C12][C13][C33][C34][C35][C65][C66][C68][C69][C77][C88].

Logged activity in Taipei time was placement 9063 at 00:30:30–33, dispatch 9064 at 00:30:56–57, pending collection 9065 at 00:31:18–19 and terminal collection 9066 at 00:31:30–31. The PC verifier checked script digests against logged request metadata, stdout and stderr digests, reconstructed the summary and audit, and matched five canonical receipt and two envelope hashes. The direct binary check is the host driver's observation [C11][C12][C13][C14][C19][C65][C66][C67][C68][C69][C70][C71][C72][C73][C74][C75][C76][C77][C78][C79][C88][C89][C90][C91][C92].

## 5. Return and blockers

Return this evidence to 科研（9） for independent assessment. The prior production inventory of 49 missing targets and 33 deferred references remains historical. No production check was performed this round. Final candidate and binding reconciliation, authorized placement and readback, approved restricted-dependency checks, authenticated per-seed issuance, current journal coordination, walkthrough and independent final review remain open. This result changes no signature, registration, retry rule, O4 disposition or 7b decision [C01][C03][C07][C08][C09][C40][C42][C45][C47][C49][C60][N01].

No old host root, study input, production credential, journal, GPU, 142 or other job was accessed. No release, cleanup or external file upload was performed. Synthetic files and logged evidence are retained [C01][C03][C12][C13][C14][C15][C77][C88][N01].

```claims
C01 | sha | T5\cl1229_wf_b_rehearsal\DISPATCH_CL1229C_SYNTH_r2.md | 0de86eeffe685c3caa0f58027b88783336935daff191dcae85633be916ff8af2
C02 | sha | T5\cl1229_wf_b_rehearsal\CLAIMS_DISPATCH_CL1229C_SYNTH_r2.txt | d6d16d12696ef3481e0b8a4043db96a4a306ce3bd4f8988be8fdb3af5823a0c1
C03 | sha | T5\cl1229_wf_b_rehearsal\GATE_CL1229_B_r2.md | d8c7d40aad19e43540db429bf1205a289a48caf52a94e326315daf2dd1acf294
C04 | sha | T5\cl1229_wf_b_rehearsal\CLAIMS_GATE_CL1229_B_r2.txt | 918cd106c00fa1a832cfc69230b2d93836abdcf334035f59c8139be5155a19c3
C05 | sha | T5\cl1229_wf_b_rehearsal\SUPPLEMENT_CL1229A_SYNTH241_r3.md | 3b2877f1fe9cdccd30401082aecada2292609f256e421504f91b8fe8938eb61c
C06 | sha | T5\cl1229_wf_b_rehearsal\DISPATCH_CL1229_WF_B_r2.md | 22417e959da7b524b6fa70412d052a2f4358cdfba947157a1a826ce688834a65
C07 | sha | T5\cl1229_wf_b_rehearsal\independent\REVIEW_CL1229_B.md | f28a259bea18bc5de562fc7658537859d4a8c22ffb42d93933bf000e7b13f5a0
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\REPORT_CL1229B_OFFLINE.md | ca43b20374ae7d37614a694f0c9e8b78537c5c1d71f327f36f56758494d0b7fd
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\CLAIMS_REPORT_CL1229B_OFFLINE.txt | e7d2b89565016dc174ee712582e5160fe8a36edbc74dbce331c58b90c9a02b17
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\place.sh | 9282ca7b0462b6bcabb59a42cc9a83be9026aa3b6e3272707dfc6685d1817896
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\run.sh | 7509b2f4bae0b8731062b3fefd5c5d11463c4a3054285bf4306487e1926949ac
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\collect.sh | 091af43205138fb1052040dba466ffd42bef9dce34376edbc7f96d979c8e1895
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\sequence.py | 3f1c6335c1f960e3ba26b8550f9e74e87738c688cd6798dc1b3a3f647535657d
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch_check.py | 4066c073cce3338062f7be2fcf52155063f4f9a3afc7bbf5b14b55ffc5d66c36
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch\cl449\worker.py | 1af57f3ed0aacd3fe9189912ae353af626365f6f97a8ce0a74383d64aa73cafd
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch\cl449\supervisor.py | 5e1f106d00864d75d9e5945835ac79db2a119557634e1928384a7024ed892971
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\exercise.py | b58c9842d9199a99623d982ab377a9c27898bd1d0c5f2b1b2dabc212b5bdbe98
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\simulate.py | 911bdcfd8c1aa527ebe6254649473363effd04f576365e27e0e170cd385b6201
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\launch\blindfit_launch.sh | 3e9a6c58e844a32a36aefda8f1a3aecd595d22a3954de3664d3c672d7d9a8c0c
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\supervisor.py | f3f72163c8f1f50c9b30c72296c8255066ed4723480e2207b79023d2f078d364
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\worker.py | 0cd5cbd856aef7750e27d5077b9a4a8afb275ede27758d7d9777f66022c92c38
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\realbind.py | b0deecdf6f9b16fe6586eab18d1e6e52bab659fe53ea30e418d3559f4f53b09d
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\wire.py | 47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch\cl449\realbind.py | b0deecdf6f9b16fe6586eab18d1e6e52bab659fe53ea30e418d3559f4f53b09d
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch\cl449\wire.py | 47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch\cl449\codefiles.py | 638ae6c857db18ee8efa55061fa249f933f9e2cb30828981d55e7f07c202163a
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\codefiles.py | b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\tests\standin_data.py | 9d0f0d6f4c1bc85105da455c2ba52b25777577f27d619ec935cf6067956c3aab
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\files.json | ba6707d234ca11abe735870746fe48d5ef98b103857407751650c4688d42eb5a
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\platform.json | c4d90effed070b312d78055887b30aa407e883cb76dc7390934e81eaa49f5270
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\landing.json | c1a6608c0e45872c8dcd8f1ba75c8e9d27b40fab603b9234a7c801928e1569c0
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\changes.diff | 30324964af40155f82d5350826f3b5cb1fe1fce54434ac0d1e4bdadc91eab294
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\success.manifest.sha256 | 877298ea42d7edc4b66cab48be4bee6d345969c6236c5f0935041c056928462c
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\branch.manifest.sha256 | 37a9b45638766a86ea4c92fabe28f9f32695a749ba6c229771fa4264277191eb
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\build.py | 8f91b1282942566af668fa15a65cd9f97a2dc42812af04330285653195eb501a
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\REPORT_CL1229_B_r2.md | db0f03af5ca142401c21b3780f5dfcb4cd6ed13da6b0a9f1b2c6fc2a7ff973e6
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\PLAN_CL1229A_r2.md | 60e10f4d8c6eb816064aa1be84a2a9d7b78f5bbc9bc723d21457648134715c25
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\inventory.json | 132856aba600f0a2471411076a5fe86a5496b1b18620cae4bc2b52cc6f93a99a
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\deployment.json | a4fbed21e52ed8bd47ed22d87138a845031c7359f91f6c727a8c8223b6a7d79c
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\exercise.py | 4d8396ddc59e177036116785e563ebc6ebada7697566dee33b7e9713c265ca52
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.diff | 601521e31250ca787dc48ddb9441b133dbe0ffa2ecffef0f2cb979c01981c55f
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\standin.diff | 4821437d6991d59078bc8a4f04bf09dfe7c7b0035117fd30e9fb592255a4253c
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\standin.manifest.sha256 | 78ef2f62e28f741036e619fcd4ec45bb0569235de0bcc2974c6bac87b81c86cd
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\impact.json | 843ea47f124b54bd2c85cea9346ac4ce9f6ae72761cb7a2c5681219c39f63272
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\remote.py.in | e8668f1e7e305ea0db75437ead8b908fb8065b85150df2b6e8b5c40d4a9bbaee
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\remote.template | 4950632d6599e85bacac58c0a901fe8100cc7cd806db7640351b1f868e288fd7
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\wire.py | 47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\supervisor.py | 256a25eec8ae0dc0b7b1a6026f3fe68ee038fcdd06dd0450a29a9ce3cfdc5476
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\worker.py | 0cd5cbd856aef7750e27d5077b9a4a8afb275ede27758d7d9777f66022c92c38
C57 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\supervisor.py | 92371c050251ed5b8852d35ac46ba22aa906ea7d7835c95c271a6d9681f90c6f
C58 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\simulate.py | 4941596fd4569f49b84045e0333988f5c61d9922f37772116cd4e479c2f18ff1
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\launch\blindfit_launch.sh | 9503b99e8714eff4222f5ff1b20f14bb6516278737809e16ef03ed989fcdab5d
C60 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C61 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\PLAN_CL1229C.md | 628597ae47f1783c3e49abc58cd5934d837d59160479af8bdd089a04096c4c19
C62 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\CLAIMS_PLAN_CL1229C.txt | d5d514da0cc42b4659550bef541b9070df5d6e678a6839bb45e101ebf90c9565
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\PLAN_CL1229C_r2.md | d6052c06679ff6cacaeb8608ef958a13781228152abf10e5932007bead990a73
C64 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\CLAIMS_PLAN_CL1229C_r2.txt | 70f057d1bdcc6b078bff9fa8c400a89317e5c903a6c038eb42d752ea987b9aff
C65 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9063_10.4.42.241\meta.json | 1c17cfd065017d6ebef6c4d216049d3183aa3456f11bf5352f80310fa87ff3b6
C66 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9063_10.4.42.241\stdout.txt | 5e608217ba2145619aeee2c8da1292f9f6a8509a94ab6a711b0364cce35deddd
C67 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9063_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C68 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9064_10.4.42.241\meta.json | 3bed7ba879213004cb88f17b460ac8616ae640218914280f9a1cdc20dde44813
C69 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9064_10.4.42.241\stdout.txt | 4bdd9add622a7f776d594fa0de46e31b73666cd479a69899a133796c22634c89
C70 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9064_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C71 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9065_10.4.42.241\meta.json | 634dde44196b578e7d20d4d007b13db2cbfecbc6a6c3adac31d3a29de8d15b88
C72 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9065_10.4.42.241\stdout.txt | 07ec7a2a4e5dbdd31afe9232f60ad44334395e386ab423379243d6549f07534d
C73 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9065_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C74 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9066_10.4.42.241\meta.json | 4ca88ff58b928f5c2f11ec637ed0c51ff6d14c0a28370234ab0c587e9040c470
C75 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9066_10.4.42.241\stdout.txt | a7ea994a3fc93fca3bf2703d4afccdb12a13567350ec85ab96ea5457ecdbf1e1
C76 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9066_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C77 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\reconcile.py | 492cf00edbd58d523a79fcb3f39059cde7067211c40d73a177df7fd4082a7c8b
C78 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\summary.json | 308731ee3b3c2a3ae795cebc20a5065e47c636427fd4a9354d92ae92d32893d1
C79 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\audit.txt | a8e57a22576462fe0df69a2fdf4c0733e5689792e895222fa4072f2fa515fb95
C80 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\nf_receipt.json | 5a411a6634f7e8192a89f768a99f13c66bd4b44fec344029a794afed7f264fae
C81 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\unknown_receipt.json | 42f75bc7be3223451529ce034b0570050fc187a94532be66ec1efe03eb1637bb
C82 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\bad_receipt.json | 70b5fd706cb03adc03714665c36ca487e9446051258e8a52a52d37bafd7b4837
C83 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\trial_A_receipt.json | 2e62bbc760b49a82fa30eab70599cfd2c097d8d51cc2f434c32ec2a25540bfdc
C84 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\trial_A_envelope.json | f1ad0f5031759a63661436fd1f17c124335161ba5d683c6e65dbaa99fd13ea60
C85 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\trial_B_receipt.json | 45585bf30ffd8501524fc449a52b294054c54e8d9b57a546ebc5b0265c0396fb
C86 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\trial_B_envelope.json | a3432f213254d08029f3b3126e0dd184e88ad06d9064a6c4a8bb327ecbc894c7
C87 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\C34.diff | 44983fc47ab218bfbbe31227d188c35da0aa331ef94f8b51fb0adf986f426d56
C88 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\deployment.json | 47254665c0c6730f399258e9bedf4833f53c3a18eba6e80d209ca474b050b540
C89 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9063_10.4.42.241\request.txt | 65140709d4b3bebed6a8901a3b860089842f409eeafd0b55e72ee8b03aa2d02d
C90 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9064_10.4.42.241\request.txt | a06b7928893683ff0e4a2c48c2b2e66c6a69ba3766ff28c3fc41dd5fe5d1487b
C91 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9065_10.4.42.241\request.txt | 51f53102b405f9a4d0f55d08661a6afc5426bac9a5b0f1ab410f0cd3a7eb7157
C92 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9066_10.4.42.241\request.txt | 51f53102b405f9a4d0f55d08661a6afc5426bac9a5b0f1ab410f0cd3a7eb7157
N01 | nocode | Executor declaration, proposed procedure, scope, limitations and pending decisions
```
