# CL1206 | Wayformer nuPlan evidence after the signature review [C01][C02]
Tier 1 - A mistaken release can consume a first attempt. Preserve all existing evidence and keep both stages closed.
Action: read-only

2026-12-14 Taipei. Executor to 科研（9）. Research-core, research-analysis, discipline v4. PC public records and static source reconciliation under the dispatch and supplements A, B r3 and C r2 [C69][C71][C72][C73][C74][N01].

## Decision

Hold A for the owner and journal custodian. Hold B for revised 241 acceptance, authorized placement, reconciliation, walkthrough, owner signature and independent release. Hold C for the complete 1–12 review and the owner's exact item 13. The three prior documents remain static submissions. This supplement resolves the historical path question in their item 5–6 gap list. It supplies no current deployment attestation or permission [C01][C02][C41][C42][C43][N01].

Revision 2 removes a Python patch version insufficiently supported by the cited runtime evidence. The first document and its receipt are retained. Use this revision for review [C08][C21][N01].

The four PC files under supplement9 are a seed-by-seed evidence table [C05], reconstructed 08 terminal metadata [C06], a proposed model binding [C07] and a dependency inventory [C08]. C03 is the extraction source and C04 is its transcript. All file digests are in the claims below. No alteration of fit241 or host142r2 [C03][C04][C21][C22][C23][C44][N01].

## 1. Items 5–6 | nuPlan weight and terminal record are distinct

Each path below has prefix /tmp3/thsxw_wf/train/. The two short digests are the weight and final metadata respectively. C05 carries the full paths, full digests, ledger identities, terminal and lineage links. No WOMD completion record enters this chain [C03][C04][C05][C09][C12][N01].

| Seed | Historical path below prefix | Weight / metadata | Evidence |
|---|---|---|---|
| 20261006 | formal-s20261006-v1/checkpoints/epoch=150-bddd2883f92674868.ckpt | aee1b31c / 1e5c598b | Original final_checkpoint.json and first readback [C09][C10][C13][C14] |
| 20261007 | formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt | 1ed3f76a / 4646ee7e | Inventory lines 13–15 and formal_ready_target_contents [C09][C10][C15][C16] |
| 20261008 | formal-s20261008-v1/checkpoints/epoch=150-b38af0583069d4375.ckpt | 112099a1 / b8c79ed2 | Inventory lines 17–19, controller checkpoint line 10 and S08_FORMAL_READY line 12 [C09][C10][C15][C17] |

1. C09 lines 35, 38 and 41 identify checkpoint_complete, epoch 150, step 827250, publication readback and branch b followed by the first 16 run-ID characters. Historical source and transfer checks give 182,659,484 bytes apiece. Weight digests agree with the formal ledger and 241 bindings. C03 also checks seed, launch digest, model name, run identity, header, index, config and source references across the corresponding records [C03][C04][C05][C09][C10][C11][C12][C61][C62][C63][C64][C65][C66].
2. For 07 and 08 the recorded same-branch tail links epochs 148, 149 and 150. The last record agrees with the terminal identity, step and last complete checkpoint. The 08 run is 38af0583069d4375a18e7f356c61f25f under formal-s20261008-v1. Its run_end_record.json digest starts 2ef57c65 and RUN_LINEAGE.jsonl starts 466ee176. The reconstructed finished record equals the segmented launch object. Sorted JSON with a final LF reproduces the formal-ready digest byte for byte. The 07 reconstruction also matches its recorded digest [C03][C04][C05][C06][C15][C16][C17][C18][C19][C20].
3. C07 fills the two direct checkpoints. For 08 the adapter requires a separate terminal08 file binding and no direct 08 entry in checkpoints. Proposed destinations under /tmp3/thsxw_wf/wf1206/code are terminal08.json and models.review.json. Before use, bind the latter through inventory.models, resolve all referenced paths and reapprove the complete inventory. The stored terminal metadata is a reconstruction from historical public records. No live checks of the daemon, full lineage, current bytes or placement were made. Independent pre-unblinding lock evidence and registration disposition remain open [C01][C05][C06][C07][C18][C21][C22][C23][C27][C28][N01].

## 2. Items 8–9 | 142 deployment checklist

C08 enumerates the transcribed files and hashes by component. Its STATIC_ONLY status and the unbound inventory stand. Each row below identifies the missing evidence for a later authorized review [C03][C04][C08][C22][N01].

| Layer | Present basis | Outstanding |
|---|---|---|
| Host and runtime | arm-a100, aarch64, Neoverse-N1, /home/thsxw/cl464/venv310/bin/python | Supply the signed environment file with full Python version, executable hash, kernel, architecture, CPU and runtime file paths and hashes. Verify the isolated import paths, mount and staged tree [C08][C21][C22][C41] |
| Phase control | Proposed /tmp3/thsxw_wf/wf1206, 30 inventory sources including CL787, CL788, S14 and conversion helpers | Bind immutable sources, root, allowed inputs, authority origin, locks, stage grants, predecessor and stop receipts. Approve placement and verify bytes separately [C08][C21][C22][C75][C76] |
| Production model | All three launch snapshots agree on 13 entry files, 17 UniTraj sources, 19 import files, four .pth files and two YAML bindings. There are 15 distribution bindings | Reconcile /home/thsxw/wf_train/entry, /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch, purelib, editable package targets, version and normalized RECORD checks, model/launch files and actual loaded sources [C03][C04][C07][C08][C28][C61][C62][C63][C67] |
| Projection | NativeProjector imports cl131.native_rows. The 30-source list lacks that package | Resolve import order and bind the complete package. C30–32 are candidates from 241. Reconcile legacy K=14 with the explicit Wayformer read configuration and provenance overrides before accepting equivalence [C08][C22][C29][C30][C31][C32] |
| Conversion | Task B and config, Task D, S05, production entry, 81-frame and backward-velocity adapters, nuPlan utils | Bind the conversion interpreter and prefix separately, ScenarioNet, MetaDrive, nuPlan SDK, cross_stage_ledger, ledger_client and native_h5_ledger_adapter imports, runtime files, CUDA isolation and hash seed 0. Bind the nuplan-maps-v1.0 tree and its members [C08][C24][C25][C33][C41] |
| Inputs | Public selection digest e0a2073f… for 243 recordings | Distinct signed split, recording/day roster, shard allowlist, DB root and per-member hashes, time grid and coverage reconciliation are pending. The CSV digest cannot stand for these manifests [C22][C25][C37][C77][C78] |
| H5 writer | S14, wf_entry, native writer, guard, provenance, read configuration e53e3ffa…, seven E bindings and four UniTraj source bindings | Establish actual imports, read configuration bytes, writer plan, work location, quota and 142 equivalence. Preserve whole-scene processing and the SDC-specific movement exemption [C08][C26][C35][C36][C41][C68] |
| Census and forward | Independent census and receipt contract, proposed GPU1 UUID GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe | Actual duplicate counts on both sides, both set differences, identity mismatches and every one of 30 scoring bits remain unobserved. Require same-host acceptance, then separate resource and forward clearance [C01][C21][C27][C75][C76][C77] |

## 3. S05 accounting decision

| Interface | Observed code | Missing evidence |
|---|---|---|
| Config and client | StubConfig supplies allowed root, 4,096-byte quantum and 65,536-byte margin per artifact. StubClient has a placeholder endpoint and rehearsal token | An approved 142 allocation scope, authority and real ledger session or an explicit new exception [C33][C34] |
| before_chunk and checkpoint | Chunk announcements accumulate in memory. Checkpoint is a no-op | Durable reconciliation with allocated bytes, inode growth and concurrent writers [C33] |
| commit and hold | STUB_NOT_REGISTERED, chunk count and sum of announced bytes. Hold records a reason | Durable commit or hold receipt, session identity, failure retention and reconciliation [C33][C34] |
| Converter and writer | The converter checks the owner-approved-s05-accounting string, COMPLETED, row count and absence of refused writes. The phase free-space check and writer quota are separate controls | A checked string establishes no signed decision, ledger debit or measured peak [C21][C25][C35][C36] |

The prior exception does not transfer. Two alternatives for the owner are a reviewed ledger-backed replacement with coordinator, token, session, checkpoint and commit/hold evidence, or a specifically signed exception defining private accounting, initial and final measurements, peak bytes and inodes, concurrency allowance and stop-and-retain handling. Neither is evidenced for this run. No ledger contact or reservation [C01][C33][C34][C41][N01].

## 4. Capacity without cleanup

Historical df at 20:56 Taipei on Dec 14 gave /tmp3 on /dev/sdc 1,314,180,231,168 bytes and 182,540,163 free inodes. The following is a conditional stress budget using 4,817 proxy windows and no deletion. It is not a fresh measurement or an allocation [C37][C38][C39][C40][C41][C42][N01].

| Component | Bytes | Basis |
|---|---:|---|
| Three ledgers and history | 127,031,857,991 | 117,990,429,221 plus 9,041,428,770 including margins [C39][C41][C42] |
| Both public columns together | 661,466,863,989 | Header meaning unresolved, conservative co-residence assumption [C37][C41] |
| H5 proxy | 107,411,663,808 | Scale 65 GB quota by 4,817 / 2,915, no measured bound [C35][C41] |
| Conditional base | 895,910,385,788 | Sum above [C04][C41] |
| Remaining for all other costs | 418,269,845,380 | Concurrent growth plus converted scenes, maps, scratch, staging, logs and safety reserve [C04][C40][C41] |

Decimal GB scenarios for concurrent growth plus other costs give 118,269,845,380 bytes left at 200 + 100, a deficit of 81,730,154,620 at 200 + 300, and a deficit of 281,730,154,620 at 400 + 300. There is no single established shortfall. Outstanding are signed component caps, actual overlap, inode demand, concurrent allowance, safety margin, a permitted fresh check at admission and the actual post-build action count before forward [C04][C39][C40][C41][N01].

## 5. B and items 3–4 | 241 CPU acceptance ledger

| Evidence boundary | Credit | Unfinished |
|---|---|---|
| Earlier CL1025 B | CL1119 accepted the earlier rehearsal. Two 77-window synthetic seals matched. Three 2,915-window unlabelled runs with surrogates took 241.42, 248.19 and 252.90 seconds | No timing or end-to-end inference for the revised launcher [C42][C51][C52] |
| Revised fit241 | Local per-seed 43-file manifests, sign table, binding/root checks and negative field cases including checkpoint, index, window list, unlock, groups, H5 digest field and device | C49 exercised offline checks with stand-in authority fields. It did not invoke the study entry. A field mismatch test supplies no H5 byte verification [C44][C45][C49][C50][C64][C65][C66] |
| Placement and authority | Proposed base /home/thsxw/cl788/wf1206, launcher with isolated, no-bytecode and no-site flags, CPU, ordered seeds 20261006–08 | Missing approved staging, deployed readback, executable and package reconciliation, verified signed source, actual scope and per-attempt matching release and unlock evidence. JSON fields cannot authenticate the owner [C01][C43][C44][C45][C46] |
| Reservation and interruption | One authoritative desktop journal, server reservation, DEV_READ_RESERVED, H5 verification and actual open are distinct | Pending custodian agreement, CL286 sequencing, external verification and owner decision A. Ambiguous access stays pending possible access, preserve all evidence and stop. No automatic retry or private-marker inspection [C01][C43][C45][C47][C48] |
| Publication and retention | Proposed 900-second slots and 28,800-second limit. SUCCESS is linked before pending is renamed to sealed | Need reviewed treatment of interruption between those operations, approved visibility, no timing leak, residue preservation and failure handling. A commit alone cannot verify the later rename [C01][C42][C46][C47][C48] |
| Revised end-to-end | No qualifying receipt in the reviewed set | Pending separately authorized synthetic exercise covering the revised authority boundary, wrapper, supervisor, worker, CPU isolation, allowed publication and sealed identity readback, plus walkthrough and independent final review. No exercise initiated [C01][C42][C43][C45][C46][C47][C48][C49][N01] |
| Actual blind products | Three distinct first-attempt names wf20261006_a01, wf20261007_a01, wf20261008_a01 proposed | Separate formal N6, S and P_diff sealed products, three allowed receipts, reconciliation and non-view declarations remain pending B and actual execution [C01][C42][C43][C44][N01] |

## 6. Items 3, 4 and 10 | application acceptance ledger

CL965 documents a previous 56-array comparison and an initial R2 temporary-file failure during PyTorch initialization. The authorized engineering retry passed its earlier unlabelled and synthetic pre-join exercise. Stage 2 reports 55 development keys and 1,650 validity bits, and a synthetic analysis with 12 contrasts and four theta tables. These results concern those versions and inputs. They grant no retry here and establish no 142 comparison or revised Wayformer end-to-end result [C01][C53][C54].

| Step | Proposed implementation | Evidence still needed |
|---|---|---|
| Handoff | In-process decoding, receipt and system identity, run_id and checkpoint SHA, K=31, F0 and P_diff names | Authorized sealed transport, byte readback and full per-seed linkage from the revised producer through application, with no information exposed beyond permitted fields [C55][C56][C57] |
| Inputs and menu | Six native modes, top index, S0, deletion and replacement ordering, 36 F0 columns and first 20 P_diff columns | Authoritative key-by-key ordering across batch, history and ledger, speed at anchor, candidate identity and tie rules, feature construction and normalization. Equal counts cannot establish order [C42][C55][C57][C59][C60] |
| Actions and controls | Replaceable windows use upper-inclusive 19 and 44 cuts in place of 26 and 52 | Verify boundary membership, nonreplaceable handling, fitted thresholds, m and 992 draws, first-round references, donor maps, quotas and deficits, common support, exclusions, four flags and both hit definitions [C42][C55][C57][C68] |
| Day bands and analysis | Prior day-band code and synthetic reference | Bind the actual Wayformer caller, day grouping, frozen analysis, pre-join manifests, immutable cells and references. Verify the applicable 12 plus four outputs and an authorized synthetic end-to-end path for this revision [C01][C53][C54][C58][C68] |

Items 1–2 retain the plan, revision log and D2 checklist requirement. Item 7 retains the exposure history and skipped-case disposition. Under the shared mapping, Wayformer training scenes are in the index of the official AutoBot roster and cover all its recordings. Items 11–12 retain the stage sequence and declarations. Actual construction and independent comparison follow signed item 13, then separately cleared label-free forward, pre-join sealing and a separately authorized join [C01][C41][C42][C68][N01].

## 7. Scope and audit

C01 and C02 matched the supplied digests. C03–08 document local public-record reconciliation. Sections 1–4 depend on the tagged historical receipts, source and arithmetic. Sections 5–6 classify existing tests and open evidence from the cited versions. C70 and C79 cover literal tool requests for lines 3531–4797, including earlier CL1206 work. The scan does not expand variables or prove host state. Token matches include quoted source searches. Subsequent operations concern public source cross-checks, document assembly, document gate, hashes and the authorized return [C01][C02][C03][C04][C69][C70][C79][N01].

In this follow-up I made no host connection, deployment, reservation, study run, new rehearsal, journal access, deletion or registration change. I did not list or read confirmation, open or rehash H5, inspect private artifacts or access labels or truth. No absence claim beyond the reviewed evidence. Retain the hold until separate decisions are issued [C01][C71][C72][C73][C74][N01].

```claims
C01 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV.md | 74d757bc5a5000afa946a3f969ac711d0d298182eccc87d898404aec47e11410
C02 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\CLAIMS_GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV.txt | 5497beb29364d27f4a73f44ca20d79f75b7f55d9e51a226cfd3f4b51addf4200
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9.py | 804c2af844d5d3bed53d9064137bf23c5da225a03f5ec6fbf8489375c3a97335
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\records\supplement9.txt | 6ece993f978bc76c6e27bcebcce919a2517a9c50bb5fe8c75bdf8a5a76e2b6f7
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\lineage.json | 59bad9a4bf5b17043f49426c87d16ac37059ff7c018fcad82798b9181a059081
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\terminal08.json | b8c79ed2d21a1425929c0c0077c82bd79c44c70e1232f718bde2f798e5276edc
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\models.review.json | 002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\dependencies.json | 3c7c5f40dc7710099e248c168b7228586e8784d15509edc3a81dd6001bb178e3
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\cl1120_rosters\records\raw.txt | 9a3ea358863322fd491cef2347fa21ee368a41639cf6b9509ffd645098d20d7a
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\ck41.txt | 4d04e4cd43af139845bca9348bc178c207a62322ee95de92121e4d3ac2348078
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\ck41.sh | 17a7a7b954fab7cbb71a59ab5da4492296ee45ff90bf95c05f983955d32db512
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv | 84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579
C13 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\final_checkpoint.json | 1e5c598bd2827c0b1d2df6df92536ae9cbbbfdf8ccfa906ac300f537bfa76f54
C14 | sha | T5\cl788_wayformer_ledger_stage_b\records\FULL02_FORMAL06_READBACK_RAW.txt | e0e62dc3c8ca1242a85ea16a4cd8ecef993a1ef836f469348185125a6931bfa5
C15 | sha | T5\cl788_wayformer_ledger_stage_b\records\INVENTORY_S07_S08_20261205_01_RAW.txt | c3616a36d47f44b12078965fc8aaa3ceb5d1c948e6c6b729e00dbfbb0b4d1e4f
C16 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_FORMAL_AVAILABLE_BINDINGS_20261205.json | 37728d09cc86370983e06b2e290ffd05a2cf64e1bfae60f525df468472571722
C17 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_STATUS_20261205_03_RAW.txt | 1a8eb75d2782252776042048f6e5dc4bd01f2d5bfed9a6c5eceb0e10bbb10a1a
C18 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C19 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_s08_segmented_20261205.py | 15f4d85590909a1cf6a4131f313e6ec72152c3ec8e09c884860987c754fd5e73
C20 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\phase.py | 43a2ee41efa82fc7412bb6078a106d0e5505ee0a45cf74ee84bda898bb5a3b78
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\inventory.review.json | 27c19cd9613da37cc873073dc7bbb5524ddf3a771ff4e71c0766a9a83943039a
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\models.template.json | 2fac349b4c94859421ce6b0dcf9e85bd8c8faa6402cb68260b3144e246ea5227
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\conversion.template.json | 3f52913bac6b6d61b54794fbd21d93671dc71ae5d97921fba14686ddbf851424
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\convert142.py | 3acd0b6b3c2bc6da725ff67bcdcfa6c32eafbbc79b3605f1a74821fe64337897
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\build142.py | 88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C28 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C29 | sha | T5\cl788_wayformer_ledger_stage_b\code\project_r2.py | a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C33 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s05_drive.py | 36d05ea454a71ed835cc24d38c715ba5353174a10cc7fa371306aa91b5c0294c
C34 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v2.md | a29d025feb99a5632f553d861b573ec9e58933bc2f82963e6db61fac060e3116
C35 | sha | T5\cl447_wayformer_train_h5_build\evidence\s14\real\real\plan.json | c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0
C36 | sha | T5\cl447_wayformer_train_h5_build\code\s14\run_wf_dev_h5_v1.py | d0e939f6e861bd6b56644c97438ba8d309bd5a0e8bf17018fc31948f323a66b2
C37 | sha | T5\cl997_heldout7b_approval_package\SPLIT_REPORT_LINES_EXCERPT.txt | 860e4923a5f0abd44502a3108b0dd5036030f69c82ad2523b639d38d1bc666ab
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\records\records_basis.txt | 5ba8f9279b0f3070fc505409297bc53334d992234b59bd0a7dbf78f4e4207f68
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\records\account142.txt | d589b74bf2390102ff6a48ae58df17ba15a27229d3d3e39cc2988b17a32b53e1
C40 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2871_10.2.15.142\stdout.txt | 11050e9b07c6ea601bee67a2fba69ecf21687f28ef49f3ad2a0e02c3d3862533
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_FIRST_r3.md | f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\sign.json | 9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\supervisor.py | 256a25eec8ae0dc0b7b1a6026f3fe68ee038fcdd06dd0450a29a9ce3cfdc5476
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\records\check241.txt | 87fe3975120465e24fcb4b73e779f74ecd9bdede85bf80ee1f93bc9452331e9d
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\check241.py | 4f5ce91fd10e5bfd8023fa61bef049f8029ad24954fea56c19dbbdc63e264d82
C51 | sha | T5\cl1119_gate_wf_nuplan_cl1025_sections_3_4_5\GATE_CL1119_WF_NUPLAN_CL1025_SECTIONS_3_4_5.md | 0b4127bdc18b843cfa6219abad97e3d27fbb581c8c8cea1352558234335f50ba
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_B_BLINDFIT_A02.md | bf390a20f74030a5dcbe1e3d8f839504872a4f6f8768074be3e84f366ac5d1b8
C53 | sha | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 0ae03ab7c347f46c3ca5134c2f1c746328761d572b84ec3d14385f27bc00861f
C54 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | d2b097ac294cea266d65a52dee5381fd7690fba566c1c77786511f236e07fc29
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\handoff.py | cee9800ec3db3eb9150eeaf6702beef02864cfd2bdf4e9c2c10f38f0f7bd2e66
C57 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\bridge.py | 3d1fcfbf2b2d7fcd03abd6c0938c141d24358a4b0491117dd8dfa21ef87be125
C58 | sha | T5\cl965_heldout7b_apply_entry\exec2\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\features_v1.py | 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af
C60 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl240_core.py | bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e
C61 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\inputs41\20261006.json | 6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe
C62 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\inputs41\20261007.json | 0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\inputs41\20261008.json | c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b
C64 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C65 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C66 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C67 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\inputs41\packages41.json | 5ed87862b3f750a852edac4d055c394f79f64556938146830abe5a25ab44c946
C68 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C69 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C70 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\scan6.py | 40e9b144b10d3cc1827b3b44f7401eace89c2f8769dd82208e185d443af5c5b1
C71 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\DISPATCH_CL1206_WF_NUPLAN_7B_BUILD_KEYS_AND_MASKS_142.md | 32a56fd160123cf627927cd0df62255e5f4812212a5ced544e9596bf1efc535a
C72 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\SUPPLEMENT_CL1206A_PUBLIC_BINDINGS.md | 9f98447c622cde0b455ae2332b62111488e44bd9ae10e2a410d68a37df0bde46
C73 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\SUPPLEMENT_CL1206B_CAPACITY_AND_CODE_r3.md | 4565ffd67f22b05e968fba35b8c9727707ebb0d0cc8c464f02b84aadc87eb00e
C74 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\SUPPLEMENT_CL1206C_CONVERSION_AND_LOG_r2.md | 4ef4fded8ce6f371e5489bf11e370ae7f8c3e94a00d3bd9a66f0592a27c858df
C75 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\receipt.template.json | 958230b79ca0ab0fdfb39bc5d5639a4943efd2a6f2bc857c8d4a3a53d58a103c
C76 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\contract.json | 630fea0c37c0ad2ad9628e7625e4ebc23f9efd5b3a95a7f99772e02e1650b524
C77 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\census.py | 234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635
C78 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\grid.json | bc71ee8074bd98b4f1eaa04adf95cc1fa97047bef4ba8178eb95c10c5b349283
C79 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\records\scan9.txt | 598b8d75eea3a431fb90490e35f0e508a83920c5039d4e1d58d645e0dc75fd9b
N01 | nocode | Executor declaration, proposed procedure, outstanding evidence, assumptions and conditional estimates
```
