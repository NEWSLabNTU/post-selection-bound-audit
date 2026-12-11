# CL436 formal EVIDENCE · 241 deployment verification

Tier 1 - Administrative deployment evidence. The observations establish the staged identities and planning capacity.

Action: none

## Accepted scope and actual deployment

The owner-confirmed ruling binds a process-local 20,000,000,000-byte EVO startup reserve and the reviewed local entry. On `newslab-server-241`, the deployment request created a fresh code-only directory at `/home/thsxw/cl436_womd_reader/formal_dev35_evo20`. The resource sample in the same request was `2026-12-05T21:46:57.030277+08:00`. The raw records are #5919 stdout and metadata and the follow-up script-context probe #5920 stdout and metadata [C01][C02][C03][C04][C05][C06][C08][C09][C31][C32][N01].

| Object | Observed SHA-256, matched to accepted bytes | Resolved path under the task root |
| --- | --- | --- |
| dev35 archive | `c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b` [C13] | `deploy/dev35.tar` [C08] |
| Member manifest | `09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5` [C12] | `deploy/dev35.tar.sha256` [C08] |
| External entry | `604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee` [C07] | `tools/formal_evo_entry.py` [C08] |
| Environment module | `de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1` [C14] | `deploy/dev35/womdr/environment.py` [C08] |
| Original Writer | `6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba` [C15] | `deploy/dev35/womdr/writers.py` [C08] |
| Original entry | `aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e` [C16] | `deploy/dev35/womdr/entry.py` [C08] |
| Frozen CL298 kernel | `a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6` [C28] | `deploy/dev35/cl298/cl298_core.py` [C08] |
| Frozen CL259 kernel | `1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68` [C29] | `deploy/dev35/cl298/cl259_core.py` [C08] |

The complete deployment tree matched the 99 archive members [C08][C12]. The missing, extra and mismatched sets were each empty. The walk counted regular files and checked unexpected directories and nonregular entries, so unmanifested candidate modules and stale bytecode would appear as extras. The 99 on-host hashes are in the `deployment_identity.members` object in #5919. The wrapper is external to the deployed tree. Its parsed candidate assignment was `environment.EVO_RESERVE = FORMAL_RESERVE`. The pinned source confirms 70,000,000,000 to 20,000,000,000 in memory and retains the original writer and its free-space check [C07][C08][C10][C14][C15].

## Interpreter, search and dependency evidence

The invoked interpreter is `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`, resolving to `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10`. It matched the recorded executable SHA-256, reported in #5919. Its observed version was Python 3.10.22 from conda-forge; the full build string is in both receipts. Its actual working directory was `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35`. #5920 measured the ordinary external-script startup context alongside the formal entry and reproduced the candidate prefix assignment without importing the candidate. Effective ordered paths were [C07][C08][C31].

```text
/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35
/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/frozen
/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298
/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python310.zip
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/lib-dynload
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages
__editable__.metadrive_simulator-0.4.3.finder.__path_hook__
__editable__.scenarionet-0.0.1.finder.__path_hook__
```

Distribution versions observed in #5919 were hydra-core 1.3.7, metadrive-simulator 0.4.3, numpy 2.2.6, omegaconf 2.3.1, pandas 2.3.3, protobuf 7.36.2, scenarionet 0.0.1, scikit-learn 1.7.2, scipy 1.15.3, torch 2.11.0+cu128. For the queried names `tensorflow` and `waymo-open-dataset-tf-2-12-0`, distribution metadata was unavailable. This observation describes the queried names. The formal dependency and external module manifest, including editable dependency origins and whether these names are needed, is pending issuance and runtime reconciliation [C08][C30][C31].

## Mount, capacity and destinations

The resource figures below come from the #5919 sample at `2026-12-05T21:46:57.030277+08:00` [C08]. The bytes are available to the job under `f_bavail * f_frsize` [C08][C10].

| Location | Resolved sample path | Mount and device | Available bytes |
| --- | --- | --- | ---: |
| CL436 home base | `/home/thsxw/cl436_womd_reader` | `/home` ext4, mount ID 168, st_dev 2065, 8:17 | 2,479,843,233,792 |
| EVO | `/mnt/evo` | `/mnt/evo` ext4, mount ID 164, st_dev 66308, 259:4 | 54,721,884,160 |

The staged task root resolves below that home base. It is on the `/home` device and mount. The sample found no nested mount in the task subtree. The post-staging path check verified both existing code paths and the canonical existing parent for each of the 28 other planned roles. Their currently existing anchor is the task root. Final directory and descriptor device checks remain due at creation [C08][C10].

| Write class | Planned location under the task root | Result at deployment |
| --- | --- | --- |
| Reader and its products | `run-root`, `run-root/run`, `run-root/seed`, `run-root/joint`, `run-root/pair`, `run-root/shared` | Existing home anchor verified [C08] |
| Temporary and dependency caches | `tmp`, `cache` | Existing home anchor verified. Python bytecode writing is disabled in the tested context [C08][C31] |
| Signed config and release placement | `bindings` | Existing home anchor verified; exact files and digests pending issuance [C08][N01] |
| Independent phase histories | `history/20261006.jsonl`, `history/20261007.jsonl`, `history/20261008.jsonl`, `history/joint.jsonl` | Existing home anchor verified [C08] |
| Controller and audit | `control/formal_serial_controller.py`, `control/ADMISSION.jsonl`, `control/admission.lock`, `audit` | Existing home anchor verified [C08] |
| Standard output and error | `capture/controller.out`, `capture/controller.err`, and per-phase `capture/{20261006,20261007,20261008,joint}.{out,err}` | Existing home anchor verified; verify final capture descriptors at creation [C08] |

The final formal `budget.disk_bytes` and `budget.ram_bytes` are pending a signed config. The latest full-scale A reference was 8,500,000,000 disk bytes and 25,769,803,776 RAM bytes. Subtracting that disk budget leaves **2,471,343,233,792 bytes** on home, above the 1,000,000,000-byte local floor. EVO is **34,721,884,160 bytes** above its 20,000,000,000-byte floor. Available RAM was **88,243,335,168 bytes** and active swap devices were **0**. CL417 second-pair and MTR WOMD occupancy are both unknown. These are sample and reference-budget results. The original checks apply the signed budget and fresh site values when each formal child starts [C01][C08][C14][C23][C27].

## Retained input dependency

The prepared formal configuration binds `formal_root` to `/mnt/evo/thsxw/cl436_a_dev35_02/inputs/census`. The owner requires this 241 directory and all contents to remain at that path through completion of the WOMD formal read. It is outside the scope of rehearsal A cleanup. This evidence is from local configuration readback and the owner's retention instruction [C34][N02].

## Evidence still to collect

- **Owner issuance.** Bind final config path and digest, authorized input and release identities, the formal controller executable and digest, the approved run identity, and the shared-log write order. The current references and proposed paths are recorded in WALK [C01][C03][C05][C22][C24][C25][C30][N01].
- **Before launch after authorization.** Reconcile deployed sources, import pins and actual cache/write devices against the signed envelope. Check the actual config budget against fresh home, EVO, available RAM and swap observations. Bind the created directories and capture descriptors to the home device and keep input locations read-only [C05][C08][C14][C15][C30][N01].
- **For each child after launch authorization.** Record independent controller argv, root, phase, mode, PID and exit in `control/ADMISSION.jsonl` and audit. Bind the exact history and `capture/<phase>.out` and `.err` to that child. The stdout line supplies deployed environment and entry origins and their hashes, the PID and archived/effective reserve values. Cross-check with the durable history and reaped status and preserve existing occupation on failure. These observations are pending for the four formal children [C07][C16][C20][C21][C22][N01].

**Administrative command record.** #5919 ran the pinned deployment and receipt script, with its output and metadata retained on the PC. #5920 ran the candidate-external script-context probe after verifying the entry digest. The accepted local receipt supplied the reference byte pins. This handoff used staged code and administrative metadata [C06][C08][C09][C10][C11][C31][C32][C33][N01].

```claims
C01 | sha | cl893_autobot_rehearsal_result_review/RULING_CL436_FORMAL_EVO_RESERVE_CONFIRMED.md | 8ac64e3ad1ca0d778915e0244948b872e76e3c6c33594ac8876b11ddc053ac72
C02 | sha | cl893_autobot_rehearsal_result_review/CLAIMS_RULING_CL436_FORMAL_EVO_RESERVE_CONFIRMED.txt | 2b2c9824526417da5648c4aba197bd9225d7bae63b1e08092187fec732bfae98
C03 | sha | cl893_autobot_rehearsal_result_review/GATE_CL436_FORMAL_EVO_LOCAL.md | c8cc8cdeb92da30103f1592800cea87b24f4098768c1fbd0e87248932f44e25d
C04 | sha | cl893_autobot_rehearsal_result_review/CLAIMS_GATE_CL436_FORMAL_EVO_LOCAL.txt | 054a30026dfb6a7da3cde529148b2c2680f9016ab6222d885c2c93e47a07d5a5
C05 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/CL436_FORMAL_EVO_PREACCESS_WALK_EVIDENCE.md | 5b42c29ed84107579d551af3f997d86dc54702d4b29d0fc4ab809f4f7e12d60e
C06 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/LOCAL_EVO_PREACCESS_CHECK.json | 403aec0504db32f5a1a556f5ba28fc07c0d02869092ca4c14352b3409ac81316
C07 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/formal_evo_entry.py | 604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5919_10.4.42.241/stdout.txt | e45d7056dc7e9239d2fbc9d9affdccf4195eac7c67ab3c64962b736450b94ae6
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5919_10.4.42.241/meta.json | 4d55df26e659354058add1023728f2150fe67d2835ee36dcc18f40984452d258
C10 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_deployment/verify_deployment_241.py | 41440778867b2970cade3b5aeb06eb7ac7d52407457bd8c107b4b5435a398471
C11 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_deployment/DEPLOY_AND_VERIFY_CL436_241.sh | abc2f45f98842015fcf8e0d6b6e9ac51180e42b50ec0970b2ec41f189a4cea3a
C12 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar.sha256 | 09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5
C13 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar | c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b
C14 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
C15 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/writers.py | 6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba
C16 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/entry.py | aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e
C20 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/launch_history.py | 30a08711fee85deae6f8acd88f2c6c019c0507e87928ebc2e6aa200c3bd94b88
C21 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/a_control.py | 1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7
C22 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C23 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/BUILD_CL893_STANDIN_CONFIG.sh | 65f8f9c02ec8a1cfde584764c67ddc1f3cd3f016398b0f63ef295ac2ed4ba016
C24 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5605_10.4.42.241/stdout.txt | 8f591f5e060b98327b3b2474395e453357df246b549735a726341cf3db34aa93
C25 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5600_10.4.42.241/stdout.txt | 613e48f88d69cc2091cd4b55b72ec15fc89f2844d9c8f4250419b78885fc0924
C27 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C28 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C29 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C30 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/release.py | eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27
C31 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5920_10.4.42.241/stdout.txt | e4cd541a11608b0bdbe1fcb62a4a36c43a2961b3ea3bbf9d92fe2c5e995f6207
C32 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5920_10.4.42.241/meta.json | e105146862a3b6c19838b4fd1d36d8a776ac4458fd28c472d116090ebe6e39cf
C33 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_deployment/CONFIRM_FORMAL_SCRIPT_IMPORT_ORDER.sh | a714b5e3f61e45dd02bde27411e58a337fe3dcf1826d34231c5dd23d498741a7
C34 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
N02 | nocode | Owner-confirmed retention of the bound census subtree on 241 through completion of the WOMD formal read.
N01 | nocode | Owner authorization scope, proposed paths and pending signatures, and collection boundaries of this deployment handoff.
```
