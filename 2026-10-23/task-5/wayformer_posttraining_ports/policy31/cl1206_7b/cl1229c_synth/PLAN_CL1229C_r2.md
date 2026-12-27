# CL1229C | Revised synthetic path and receipt verification on 241 [C01][C03]
Tier 1 - A false pass could invalidate the pre-release evidence. Stop, retain evidence and refer discrepancies.
Action: run run.sh

2026-12-15 Taipei. Wayformer executor, research-core and research-analysis. Scope follows CL1229C r2, with the isolated procedure inherited from CL1229A. All four supplied hashes matched. No formal inputs, credentials, journals, GPU, 142, old host roots, release, deletion, overwrite or Drive transfer [C01][C02][C03][C04][C05][C06][N01].

## RUN and counters

Use C11 on 10.4.42.241 with --script place.sh [C12] once, --script run.sh [C13] once after checking the logged landing and --script collect.sh [C14] to read the synthetic summary and driver audit. Inspect no failure residue. All host writes are confined to /home/thsxw/cl788/cl1229c_synth [C01][C12][C13][C15]. Reject aliases or preexistence. Require account ownership, mode 0700, free space and inodes, O_TMPFILE, linkat, fsync and flock before placement. Check the isolated interpreter and ordered distribution metadata against C34. Recheck PC sources, C35 and each packaged SHA, exclusive new targets, 0600 and all 57 target SHA values before dispatch [C01][C05][C11][C12][C13][C14][C33][C34][C35][C39].

The specific RUN entry C13 uses private tmux and the approved interpreter with -IBu on sequence.py [C15]. It runs three sequential fabricated record cases under cases via branch_check.py with -IBS [C16] before one sequential pair via exercise.py [C19]. Stop on any unexpected result or uncertainty. Each case and success root is fresh. Retain failures without retry, including any packaging or isolation failure [C01][C13][C15][C16][C19].

## What differs from dispatch C34

The dispatch's C34 is this plan's C10. C18 and C22 each replace the mode check with a stand-in, system and no-fixture restriction and add a root and binding check. The complete _run suffix is byte-identical to C10 in both copies. C36 records the diffs. The actual failure logic, receipt encoder and pipe decoder are shared. C24 and C27 always refuse real bindings [C10][C18][C22][C24][C25][C26][C27][C28][C29][C36][C39][C52][C53].

- The seven-file branch table C38 uses system 20261230, three named mock bindings, six invented files per case and C17 in place of a fitting worker. C16 imports the branch supervisor and calls main. It observes decoder return, first-slot arguments and return, directory creation and attempted disposal using Python profiling and audit hooks. It reads the public receipt and uses no residue content or post-failure path check. The mock record arrives in one child write on the inherited descriptor. No hook changes the decoder or slot computation [C15][C16][C17][C18][C28][C29][C30][C38].
- The 43-file success table C37 uses 20261229, trial_A and trial_B. The prior driver, shell and simulated launcher change their base path. Its worker, CPU checks, fixture exclusion, mock controls, handoff and receipt checks remain. No negative-case entry is inserted into that driver. The prior identity hashes are historical, including the CL1229B projection with the old root [C19][C20][C21][C22][C23][C31][C32][C36][C37][C40][C41][C44][C46][C48][C49][C56][C57][C58][C59].

## Acceptance fixed before execution

| Property and checker | Required observation and origin | Disqualifying observation |
|---|---|---|
| nf via C16–18 | Exit 3, decoded FAILED with nonfinite 1, fixed receipt flag 1 [C07][C10][C16][C17][C18][C28][C29] | Null instead of the known bit [C07][C16] |
| unknown via C16–18 | Same exit and status with the input flag absent, decoder and receipt null [C16][C17][C28][C29] | A positive or zero flag [C16][C29] |
| bad via C16–18 | One altered magic byte with flag 1 still present, decoder rejects, public FAILED flag null, slot index positive [C16][C17][C28][C29] | Copying a bit from the malformed record [C16][C28] |
| Slots and fields via C16 | Exact receipt encoding, null result fields, 0444, delay and period 2 s. Slot at or after observed worker end and previous slot earlier if present. Publication ctime at or after that slot [C10][C16][C18][C29] | Earlier publication or skipped eligible slot [C16] |
| Retention via C16 | One pending creation event, zero audited disposal attempts, unchanged retention source and a fixed producer with no disposal operation [C10][C16][C17][C18] | Removal, rename or truncation event blocks the sequence. This probes the synthetic supervisor process and supplies no filesystem-wide audit [C16][C17] |
| Two successes via C19 | Same revised manifest and invented binding, 77 windows, independent roots, full byte and SHA equality and normalized receipt equality. Mode 000 synthetic readback restoration follows C41 [C19][C23][C37][C41][C44] | Changed byte, digest, identity, CPU settings, mock scope or failed status rejected by the existing driver [C19][C20] |

The synthetic records test worker-to-receipt forwarding, not the numerical cause of an exception. Successful artifacts remain on the host. The two new handoffs are compared to each other, with no requirement to match old package bytes. This is engineering evidence for later independent assessment [C01][C03][C07][C08][C09][C15][C19][C40][C54][C60][N01].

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
C11 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C12 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\place.sh | 9282ca7b0462b6bcabb59a42cc9a83be9026aa3b6e3272707dfc6685d1817896
C13 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\run.sh | 7509b2f4bae0b8731062b3fefd5c5d11463c4a3054285bf4306487e1926949ac
C14 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\collect.sh | 091af43205138fb1052040dba466ffd42bef9dce34376edbc7f96d979c8e1895
C15 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\sequence.py | 3f1c6335c1f960e3ba26b8550f9e74e87738c688cd6798dc1b3a3f647535657d
C16 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch_check.py | 4066c073cce3338062f7be2fcf52155063f4f9a3afc7bbf5b14b55ffc5d66c36
C17 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch\cl449\worker.py | 1af57f3ed0aacd3fe9189912ae353af626365f6f97a8ce0a74383d64aa73cafd
C18 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\branch\cl449\supervisor.py | 5e1f106d00864d75d9e5945835ac79db2a119557634e1928384a7024ed892971
C19 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\exercise.py | b58c9842d9199a99623d982ab377a9c27898bd1d0c5f2b1b2dabc212b5bdbe98
C20 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\simulate.py | 911bdcfd8c1aa527ebe6254649473363effd04f576365e27e0e170cd385b6201
C21 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\launch\blindfit_launch.sh | 3e9a6c58e844a32a36aefda8f1a3aecd595d22a3954de3664d3c672d7d9a8c0c
C22 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\supervisor.py | f3f72163c8f1f50c9b30c72296c8255066ed4723480e2207b79023d2f078d364
C23 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\worker.py | 0cd5cbd856aef7750e27d5077b9a4a8afb275ede27758d7d9777f66022c92c38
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
N01 | nocode | Executor declaration, proposed procedure, scope, limitations and pending decisions
```
