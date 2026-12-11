# CL436 formal WALK · 241 deployment verification

Tier 1 - Deployment evidence and a future command walk. The pending configuration and release must be issued separately.

Action: none

## Recorded identities and pending release fields

On newslab-server-241 this handoff staged the accepted code and the external entry under the established CL436 home directory. The owner-confirmed EVO startup threshold is 20,000,000,000 bytes. Formal invocation, the release and shared access-log sequencing remain pending owner issuance [C01][C03][C08][N01].

| Role | Path or identity for the formal envelope | State |
| --- | --- | --- |
| Task root | `/home/thsxw/cl436_womd_reader/formal_dev35_evo20` (`TASK` below) | Exists, resolved on `/home`; formal envelope binding pending [C08] |
| Candidate working directory | `$TASK/deploy/dev35` | 99 deployment members verified [C08] |
| External entry | `$TASK/tools/formal_evo_entry.py` | Exact locally accepted bytes verified on 241 [C07][C08] |
| Interpreter | `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python` (`PY` below) | Resolves to `python3.10`, Python 3.10.22; executable hash matched [C08][C31] |
| Run root and mode | `$TASK/run-root`, `real` for all four phases [C05][C16] | Single proposed root, absent at site check [C08]. Formal binding pending [N01] |
| Configuration | Proposed `$TASK/bindings/config.json` | Path confirmation and exact config SHA-256 pending issuance, including disk and RAM budgets [C05][C08][N01] |
| Release | Proposed `$TASK/bindings/RELEASE.json` | Path confirmation, release SHA-256, credentials, exact designation and same-root binding pending issuance [C05][C08][C30][N01] |
| Formal controller | Proposed `$TASK/control/formal_serial_controller.py` | Implementation identity, executable digest and signed environment pending issuance. Registry `$TASK/control/ADMISSION.jsonl` and lock `$TASK/control/admission.lock` are planned [C05][C08][C21][N01] |

The accepted rehearsal input identity evidence is retained at #5605 for the bound input inventory and config and at #5600 for the producer seals and 30 CL308 partitions. Use the authorized signed input inventory and preserved receipts to bind the formal configuration. The stand-in receipt establishes provenance for its own inputs and does not supply the new real configuration or release identity. The precise label-free and protected input entries belong to the separately issued formal envelope, with scope and existing receipt digests carried forward [C22][C24][C25][C26][C30].

## Rehearsal census dependency and retention

The prepared formal configuration resolves `formal_root` to `/mnt/evo/thsxw/cl436_a_dev35_02/inputs/census` on 241. Retain this directory and its full subtree at the bound path until the WOMD formal read completes. Exclude them from any rehearsal A cleanup, including recursive removal or relocation of an enclosing A directory that would affect this subtree. The formal input walk continues to use the existing census binding [C34][N02].

## Recorded formal command sequence

The following argv is the proposed exact pattern after issuance. Pending signatures and controller state keep these lines documentary in this handoff. The initial script prefix and the effective import order were observed in a separate Python administrative invocation [C05][C08][C16][C31][N01].

```text
TASK=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PKG=$TASK/deploy/dev35
ENTRY=$TASK/tools/formal_evo_entry.py
RUN=$TASK/run-root
CFG=$TASK/bindings/config.json
RELEASE=$TASK/bindings/RELEASE.json
CFG_SHA256=PENDING_OWNER_ISSUANCE
RELEASE_SHA256=PENDING_OWNER_ISSUANCE
CONTROLLER=$TASK/control/formal_serial_controller.py
CONTROLLER_SHA256=PENDING_OWNER_ISSUANCE
cwd=$PKG
```

Controller environment to bind before spawn. The confirmed `PYTHONPATH` omits the candidate root because the wrapper places the candidate root in slot zero. The known numerical thread limits, hidden GPU and no-bytecode settings satisfy the corresponding original environment checks. The proposed cache and temporary roots are on the verified home parent [C05][C08][C14][C31].

```text
PYTHONPATH=$PKG/frozen:$PKG/cl298:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
PYTHONNOUSERSITE=1  PYTHONDONTWRITEBYTECODE=1
OMP_NUM_THREADS=1  OPENBLAS_NUM_THREADS=1  MKL_NUM_THREADS=1  CUDA_VISIBLE_DEVICES=
TMPDIR=$TASK/tmp  XDG_CACHE_HOME=$TASK/cache  TORCH_HOME=$TASK/cache
```

The controller verifies the signed config SHA-256 independently. The original seed CLI takes the release digest and launch-history path. Joint takes the same configuration and root and an external history, and consumes bound seed products. Each phase is a separate child. Standard input is `/dev/null`. Controller captures go to `$TASK/capture/controller.out` and `$TASK/capture/controller.err` [C05][C08][C16][C18][C21][C30].

```text
/usr/bin/nice -n 19 /usr/bin/ionice -c2 -n7 "$PY" -B "$ENTRY" --config "$CFG" --mode real --root "$RUN" --release "$RELEASE" --release-sha "$RELEASE_SHA256" --launch-history "$TASK/history/20261006.jsonl" seed 20261006 < /dev/null > "$TASK/capture/20261006.out" 2> "$TASK/capture/20261006.err"
/usr/bin/nice -n 19 /usr/bin/ionice -c2 -n7 "$PY" -B "$ENTRY" --config "$CFG" --mode real --root "$RUN" --release "$RELEASE" --release-sha "$RELEASE_SHA256" --launch-history "$TASK/history/20261007.jsonl" seed 20261007 < /dev/null > "$TASK/capture/20261007.out" 2> "$TASK/capture/20261007.err"
/usr/bin/nice -n 19 /usr/bin/ionice -c2 -n7 "$PY" -B "$ENTRY" --config "$CFG" --mode real --root "$RUN" --release "$RELEASE" --release-sha "$RELEASE_SHA256" --launch-history "$TASK/history/20261008.jsonl" seed 20261008 < /dev/null > "$TASK/capture/20261008.out" 2> "$TASK/capture/20261008.err"
/usr/bin/nice -n 19 /usr/bin/ionice -c2 -n7 "$PY" -B "$ENTRY" --config "$CFG" --mode real --root "$RUN" --launch-history "$TASK/history/joint.jsonl" joint < /dev/null > "$TASK/capture/joint.out" 2> "$TASK/capture/joint.err"
```

The shell notation identifies the targets. The issued controller is to open fresh captures exclusively and bind the actual descriptors to the verified home device. A scientific usability gate that is represented by a completed seed is handled by the original joint dependency rules. The sequence stops on an invocation failure [C05][C18][C21][C22].

## Ordered boundary and stop evidence

1. The controller binds the deployment and approved invocation, records pre-invocation occupancy and actual child PID, then reaps that same PID. The wrapper binds local source origins and logs the old and effective EVO reserve before candidate entry. Each child records a fresh external launch history. Each preflight checks the environment and free capacity at that startup's then-current values [C07][C14][C16][C17][C18][C20][C21].
2. Each seed checks run and seed order, then environment, release and the designated annotation's existence metadata. The first seed-state write attempt follows the existence result. Bound input and code checks precede real provider construction. The provider commits its exclusive access record and fsyncs the file and directory before runtime preparation and the first protected lookup. Joint reads the completed seed products after its own startup environment check [C16][C17][C18][C19][C20][C22][C30].
3. A later capacity refusal before its seed-state write leaves the earlier access occupation and artifacts in place. For the refused child, match root, phase, mode, PID and exit to the external history, prior registry and actual state/access boundaries. Record the specific capacity predicate when the contemporaneous evidence distinguishes EVO, run-device budgeting and RAM. Otherwise retain the bounded category and uncertainty. The whole run stops once prior access is established. The same disposition preserves any bounded joint stop and prior products. There is no continuation, root swap or second joint [C14][C17][C18][C20][C21][C22].

The raw deployment and mount record is #5919 stdout and metadata. The actual administrative script interpreter context is #5920 stdout and metadata. Protected source operations and runtime PID evidence remain outside this deployment handoff [C08][C09][C31][C32][N01].

```claims
C01 | sha | cl893_autobot_rehearsal_result_review/RULING_CL436_FORMAL_EVO_RESERVE_CONFIRMED.md | 8ac64e3ad1ca0d778915e0244948b872e76e3c6c33594ac8876b11ddc053ac72
C03 | sha | cl893_autobot_rehearsal_result_review/GATE_CL436_FORMAL_EVO_LOCAL.md | c8cc8cdeb92da30103f1592800cea87b24f4098768c1fbd0e87248932f44e25d
C05 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/CL436_FORMAL_EVO_PREACCESS_WALK_EVIDENCE.md | 5b42c29ed84107579d551af3f997d86dc54702d4b29d0fc4ab809f4f7e12d60e
C07 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/formal_evo_entry.py | 604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5919_10.4.42.241/stdout.txt | e45d7056dc7e9239d2fbc9d9affdccf4195eac7c67ab3c64962b736450b94ae6
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5919_10.4.42.241/meta.json | 4d55df26e659354058add1023728f2150fe67d2835ee36dcc18f40984452d258
C14 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
C16 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/entry.py | aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e
C17 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C18 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/joint_main.py | e2547ec8907933bf18fec7f066ecb37785a5c6919312cb0f0102242a87973710
C19 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C20 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/launch_history.py | 30a08711fee85deae6f8acd88f2c6c019c0507e87928ebc2e6aa200c3bd94b88
C21 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/a_control.py | 1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7
C22 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C24 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5605_10.4.42.241/stdout.txt | 8f591f5e060b98327b3b2474395e453357df246b549735a726341cf3db34aa93
C25 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5600_10.4.42.241/stdout.txt | 613e48f88d69cc2091cd4b55b72ec15fc89f2844d9c8f4250419b78885fc0924
C26 | sha | cl436_womd_reader_implementation/s12/records/REPORT_CL893_A_ON_241_FINAL_R2.md | 563e94a6d47d5ec8dcf21a466ab16a3dfbc95fb804af429840af1360889feed6
C30 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/release.py | eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27
C31 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5920_10.4.42.241/stdout.txt | e4cd541a11608b0bdbe1fcb62a4a36c43a2961b3ea3bbf9d92fe2c5e995f6207
C32 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5920_10.4.42.241/meta.json | e105146862a3b6c19838b4fd1d36d8a776ac4458fd28c472d116090ebe6e39cf
C34 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
N02 | nocode | Owner-confirmed retention of the bound census subtree on 241 through completion of the WOMD formal read.
N01 | nocode | Owner authorization scope, proposed paths and pending signatures, and collection boundaries of this deployment handoff.
```
