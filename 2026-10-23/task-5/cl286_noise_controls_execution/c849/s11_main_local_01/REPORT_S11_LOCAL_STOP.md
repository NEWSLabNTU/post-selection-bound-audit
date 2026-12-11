# S11 local main-witness preparation: stop record [C01][C03][C04]
Tier 1 - this is reversible local synthetic engineering evidence; retain first outputs and keep target execution unapproved.
Action: none
Written: 2026-12-02 02:16

## Outcome and boundary

The received S11 r3 dispatch and adjacent PASS receipt matched the user's digest, and its eight bound materials matched in step zero.[C01][C02] The prescribed new local root was created exclusively.[N01] The first local acceptance case stopped because the parent returned 1 instead of 0.[C03] No acceptance case was repeated, and the five later cases were not started.[C04][N01] Complete local acceptance remains INCOMPLETE; target authentication and complete F4 are not established by this run.[N01]

The failure is in my added local harness bookkeeping: recv.poll() raised Windows BrokenPipeError after the child had exited.[C05][C06] This is not evidence of candidate authentication failure.[C04][N01] The S11 instruction stops unexpected acceptance/tool failures, so no repair-and-rerun was attempted under the engineering exception.[C01][N01]

## Observed evidence, not a substituted PASS

The saved parent ownership record identifies parent PID 36480 and child PID 27364, child exit 0, child_alive false and no join timeout.[C04] The child trace records the genuine candidate main-file/function path, one native authenticated return, access=None, and an inactive child startup hook.[C04] Child witness digests match the actual local candidate, runtime, manifest, package, freeze, binding and prepared files.[C04] The scope log contains the authentication manifest read and no recorded forbidden label/role-marker open.[C04][N01]

The parent failed after saving these records but before emitting MAIN_MODULE_PASS, so the original check_main.verify and its single-field negative control were not reached.[C03][C04][C05][N01] The saved child witness is partial evidence; it is not a reconstructed parent success record.[N01] The stopped parent returned 1 and the owned child had an explicit completed join/exit observation.[C04] No outstanding local test job is claimed on the basis of parent exit alone.[N01]

The post-stop reader performed 29 comparisons, with 29 matches, on retained files rather than another subprocess run.[C04] Five original-tree snapshots, pre-run script identities and pre-existing fixture files matched.[C04] New positive-case files are inside its witness directory, with no forbidden published or temporary artifact in the final inventory.[C04][N01] This is recorded task evidence, not machine-wide filesystem telemetry.[N01]

## Construction, adaptations and criterion scope

The pre-run PLAN.md defines six property rows, one positive case and five planned negatives, their origins, required refusals and immutable script identities.[C07][C08] The local driver uses actual candidate-file CLI execution, with a parent-specific sys.exit hook before CPython removes main-module metadata.[C06][C09] Candidate executable bytes and the original check_main.py remain unchanged, while synthetic config, package, manifest, freeze, bindings and PREPARED identities were generated for the local paths.[C04][C10][N01]

The local fixture rebinds original dependency bytes, retains the original empty documents map, and prepares no dataset.[C10][N01] The local filesystem guard and Windows kill-on-close job are platform adaptations; they do not replace target authority or establish Linux behavior.[C07][C08][N01] Template-to-copy diffs for the driver, helper and guard are retained under records.[C08][N01]

Before execution, static reading identified the copied global-dictionary behavior of Windows spawn. The child identity check was changed to the actual native function globals, module name and code/file provenance, while the parent condition was retained.[C07][N01] This was a pre-run correction, not a change made after seeing acceptance results.[C08][N01] The saved child trace subsequently reported that its function globals differed from the published module dictionary, as anticipated.[C04]

The extra pipe-receipt retrieval was intended to distinguish planned negative errors from unrelated failures, but I did not handle the positive path's already-closed pipe in recv.poll().[C05][C06][N01] That local harness error prevented the positive result from reaching the original checker.[C03][C05] The prescribed original checker meanings were not weakened to obtain a pass.[N01]

## Unexecuted work and target handoff status

The named-import, forbidden-access, post-authentication helper-failure, publication-containment and stalled-child cases are unexecuted.[C04][C07] Their scripts and pre-run expectations remain retained, not accepted.[C07][C08] The target-only executable entry and its identity/authorization proposal were not completed after this unexpected stop.[C04][N01] In particular, there is no new active authorization, remote root selection, remote repinning, upload, SSH/API request or extension of the former S10 window in this work.[N01]

A subsequent disposition can isolate the local closed-pipe handling and decide the bounded continuation; this report does not authorize it.[N01] The original six S10 case outcomes remain at the governing gate's accepted partial-synthetic scope.[C11] They were not replayed here.[N01]

## Premises, reading and scope

Premises closed for this stop: exact S11 dispatch/receipt and cited gate/screening/mechanism result; original S6 main-module property; original main driver/helper/checker/guard; candidate authentication and role-call path; original fixture producer; local generation sources, pre-run plan/pins/diffs; actual command/stdout/stderr/exit and child artifacts; and saved post-stop comparisons.[C01][C02][C04][C07][C08][C10][N01]

The existing local mechanism probe is credited at CPython3.9.13 scope, not rerun or presented as target-build evidence.[C01] Protected production journals, real datasets, private consultation priors and remote hosts were excluded.[N01] The screening document's reference to a private prior was not followed.[N01]

Tool-call records for the main session and assisting agents are archived under scope; the scope closure includes the final report/gate operations and explicitly states its last-record boundary.[N01] Matrix prepared the fixture builder and performed static source reading; the main executor read the builder, saved script identities, performed the single local invocation and independently re-derived stop conclusions through closeout.py.[C04][C08][C10][N01] First outputs remain retained.[N01]

```claims
C01 | sha | T5\cl866_cl286_fable_process_consult\s11_dispatch\SUPPLEMENT_CL849_S11_MAIN_LOCAL_r3.md | 9b9e985899306582d6ff6edc04f087cf6c8f2df48156f04ca8fe248590c42af5
C02 | sha | T5\cl286_noise_controls_execution\c849\s11_main_local_01\records\STEP0.json | 9a641685f049808dfd7bb24b096c7321bfcf8b159443c2e8d9157247bc003815
C03 | sha | T5\cl286_noise_controls_execution\c849\s11_main_local_01\records\RUN.stdout.txt | 80e097d55dc44bd847762cb4961a140588e129c062212630e95805253b1733fd
C04 | sha | T5\cl286_noise_controls_execution\c849\s11_main_local_01\records\CLOSEOUT.json | 46858dd4f2c76b3b78f2b20d45378648e31f7c0cbb2d09cd06223321b7b0133d
C05 | sha | T5\cl286_noise_controls_execution\c849\s11_main_local_01\records\positive\stderr.txt | a7126ed977c99f202020d9b6600d8026a7d7f0dd3e9550d059342887eebead5d
C06 | sha | T5\cl286_noise_controls_execution\c849\s11_main_local_01\f4_main_auth.py | c2c299bcc227e31ad1f5d6569e27db24bc382c84d6d752e394765bc3d62e9310
C07 | sha | T5\cl286_noise_controls_execution\c849\s11_main_local_01\PLAN.md | d49cea5bf16573dd1c8669b01c648965ed55b2390ddd322a83d676b1f2304319
C08 | sha | T5\cl286_noise_controls_execution\c849\s11_main_local_01\records\PRE_RUN_PINS.json | 0c6634cc427d9c4a543c8a0e80cfe0491f40fc845051c95193f60f904289355a
C09 | sha | T5\cl286_noise_controls_execution\c849\s11_main_local_01\sitecustomize.py | 96a1e73146c4e987cc358e881493d33ebfd1351bab7a6c10857764ed21e4dfae
C10 | sha | T5\cl286_noise_controls_execution\c849\s11_main_local_01\build_fixture.py | 3eb6eccf4a83cef2379388fb05a103aa2e7470513fcc2ad18da56f4af04bb1ea
C11 | sha | T5\cl866_cl286_fable_process_consult\s10_gate_review\GATE_S10.md | d7ee57e4f34087c778a6c50165fd1c95349de941f37d89495b249cb202768504
N01 | nocode | Executor provenance, stop disposition, unexecuted work and evidence limitations; no new execution or scientific conclusion
```
