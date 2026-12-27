# CL1313 | HP07-a01 original operator [N01]
Tier 2 - An unsupported budget or isolation claim could spend the single attempt. Hold before P.
Action: none

**HOLD before P.** No new formal result. I used PC source and existing administrative records. I did not contact the host or other operators, use actual inputs or authority, issue records, place code, run a guest, use a GPU or evaluate anything [N01]. The new transfer amendments leave this use unchanged. Preserve original MTR06 acceptance and release, the consecutive H, three CPU checks and paired run, with reporting limited to unlabelled sensitivity and benefit shift bounds [C06][C07][C33][C34].

## Decision from the available evidence

- At 21:57:31 Taipei on Dec 16, #9615 had 113,808,044,032 B RAM available, no swap, three visible memory.max and memory.high values of max, unlimited shell data and virtual space, 1,024 open files allowed, bwrap 0.6.1 and the pinned interpreter hash. The four user and group quota calls returned ESRCH. Neither the process budget of the future job nor personal or project headroom follows from this [C02][C03][C20][C22][C36].
- At 22:53:51, #9635 lines 1–16 had 118,908,219,392 B RAM available, no swap, GPU0 free 23,301,455,872 B with two compute processes and 99% utilization. GPU0 was busy. The home filesystem had 1,331,793,412,096 B and 232,158,894 inodes available. Code placement would use 53 regular files including admission, ten code directories and at most 1,391,547 logical file bytes before rounding. Allow separately for private roots, output, events and tmpfs. These observations carry no reservation [C02][C03][C10][C12][C21][C23][C36].
- Apply the existing strict test to net headroom after other commitments. RAM must exceed 74,832,956,439 B plus ten additional terms and three concurrent child totals. Each process must have residual room at least equal to its allowance, which must exceed its child total. GPU free must exceed the five GPU terms. Effective disk must retain at least 2 GiB after placement. Use the tightest applicable residuals including inherited mappings for each process [C09][C10][C37][C43].

### CPU and unpacking

Per seed, 4,817 windows contain 3,139,908 actions. Each of 4,081 active windows has 15 + 14L actions with L at least one. Each other window has at least one. This gives a single active window ceiling of 3,020,851 after rounding to the action grid and a relaxed two-active-window ceiling of 3,020,881 [C02][C03][C14][C30][C31][C38].

For selected arrays charge 728 B per current row for index, gather and conversion, 480 per preceding row for retained Y and 17,007,168 per seed for the CL1312 policy array scenario. Maximize current rows first. The three-child subtotal becomes 6,648,603,288 B versus 6,908,580,576 previously. After base and this subtotal, #9635 would permit at most 37,426,659,664 B for everything else. This is arithmetic on partial allocations. For each of 6, 7 and 8, private_pages still needs copy-on-write and heap growth, H_numeric needs selection and regression temporaries, H_actions needs row construction and H_objects needs retained plans, menus and Python objects. Include simultaneous barrier retention and avoid double charging packed outputs [C02][C03][C08][C09][C13][C38][C39][C42].

A second stress case uses the reported 69,445,445,520 B across three full ledgers. With the original uncompressed writer, every other action accounts for at least 7,233 numeric bytes and two 64-character quoted digests in JSON lists, at least 134 B including delimiters per pair in aggregate. Subtract (3 × 3,139,908 − 3,020,851) × 7,367. This bounds one raw shard at 22,304,948,129 B conditional on those same ledger totals and format. During immutable conversion charge one decoded trajectory temporary of up to 21,750,127,200 B in addition to the retained payload in the base. This pair of terms alone can be budgeted at 44,055,075,329 B before any extra stream copies, parsing or ZIP costs [C02][C03][C14][C30][C32][C41].

The #9635 residual after base is 44,075,262,953 B. Charging both scenarios under the additive rule leaves a deficit of 6,628,415,664 B before further costs. This conservative construction fails admission. It does not demonstrate simultaneous residency or predict an actual allocation failure. The most useful missing input is a tighter prior administrative bound on largest shard bytes and actions per window or equivalent allocation evidence. Do not open a shard or index to obtain it [C02][C03][C10][C14][C21][C34][C41].

### Ten incremental host terms

These partial sizes cannot supply the ten inclusive peaks [C02][C03][C09][C13]. The last column identifies the remaining cost above amounts already in the base [C08][C09][C10].

| Term | Sizing reference | Missing bound |
|---|---|---|
| models_cpu | 6,026,776 B FP32 parameters per model | Largest raw checkpoint, decoded state including non-model tensors and load copies [C03][C40] |
| cpu_scratch | 1,849,344 B paired batch outputs | Host construction, full inputs, tags, tail and allocator temporaries [C13][C39] |
| ipc_extra | 462,528 B three CPU replies | Simultaneous queues, framing and copies above pipe allowance [C09][C13] |
| unpack_peak | Shard case above and largest encoded A1 of 41,292,947 B | Remaining ZIP, decoded arrays, JSON, stream copies and cache or package expansion [C03][C13][C14] |
| libs_and_sandbox | Parent, outer, three CPU children and one active CUDA worker | Unique resident libraries, runtime heaps, private tmpfs and namespace costs [C09][C36][C42] |
| features_policy | 34,014,336 B two policy array sets | Incremental masks, selection, feature and solve temporaries [C13][C38] |
| plan_objects | 14,451 plan tuples | Nested containers and per-window metadata [C13][C42] |
| digest_work | 924,864 B hex payload example | Hash conversion buffers, maps and occurrence sets [C09][C13] |
| parent_recompute | 2,167,650 frame integers per comparison | Python object overhead, rational cells and audit maps [C09][C13] |
| other_and_reserve | Prior 455,191,776 B full-index allowance | Page tables, observer and journal, unassigned transients and explicit reserve [C09][C11][C13] |

### GPU0

Four local source and configuration copies match the bound manifest. Counting by layer and regrouping by primitive gives 1,506,694 parameter elements including 2,688 fixed positional elements. At batch 128, six modes, 60 steps, 16 heads and configured 256 roads of 20 points, use these FP32 reference sizes [C02][C03][C24][C25][C26][C27][C28][C29][C39][C40].

- model has 6,026,776 B in one parameter copy. Actual resident storage and transient device copies remain unbounded here. inputs_outputs has 8,380,416 B assembled feed and 924,672 B returned tensors. Full pre-assembly features, masks, device staging and layout copies remain unknown [C02][C03][C29][C39][C40].
- workspace includes a possible dense map score array of 754,974,720 B, point embedding 335,544,320 B, repeated map 100,663,296 B and projected keys plus values 201,326,592 B. Kernel choice, concurrent activations, softmax and library scratch determine peak. Do not add these shapes as a peak. contexts needs actual driver and library allocations. reserve needs allocator slack, fragmentation and a supported contingency amount. Neither administrative receipt supplies these bounds [C02][C03][C20][C21][C25][C39].

## Separate operator remedy

The approved source checks digest references for exclusion and domain. Guest read-only binds and immutable array backing cannot establish host writer exclusion. The administrative exception concerns accounting independence. It leaves isolation intact [C14][C15][C33][C34][C36][C43]. C01 is a separate candidate for the trusted operator. No change to the 11 CL1312 pins or to the approved archive. CL1312 static review applies to those bytes and does not cover C01 [C01][C03][C12][C16][C17].

1. Before P use C01 before_prefix(o, resources, activation, adapter, pc, plan, record, now_ns) with C10, C09, C37, C35 and C18. Use the existing authenticated operator channel and clock. The operator must independently verify original records and their exact digests. A flag or supplied dictionary cannot authenticate itself. Join the prior holder admission, review covering the actual pins, MTR acceptance and release, readonly_exclusion and original_domain. Bind the quota, runtime and domain bases, original identity, boot, validity, plan, object and binary identities. Keep P and admission digest A out [C01][C10][C17][C18][C35][C37].
2. Use prior custody evidence covering the shared cache, member trees and other approved sources under the 18 item names, including deferred weights by administrative scope alone. Verify no writable handles or shared writable mappings, alternate links or mount aliases, directory replacement or competing writes throughout use. Reuse the same exclusion evidence for covered groups. Establish existing exclusive custody, trusted imports, private output, restricted egress and the existing namespace and device constraints. A momentary empty writer list or file mode cannot guarantee this. The two snapshots provide no lifetime exclusion. If custody cannot establish this, hold. No new locks, service, permission changes or early weight mounts are proposed [C01][C14][C15][C18][C20][C21][C34][C36].
3. Supply net byte residuals for RAM and ancestors, filesystem and effective quota, GPU, and each process including data and address limits. Use unlimited solely for established nonbinding controls. Check file descriptors, blocks and inodes separately. Supply positive supported peaks and process allowances. C01 calls C09 compute and returns a private comparison snapshot and margins. Unknown limits, missing support or busy GPU leave P unissued [C01][C09][C10][C37].
4. After an authentic original P, C01 compare_before_entry(o, snapshot, initial, verified, now_ns) compares the original projection and the P-linked evidence. The manifest travels in initial. The existing observer.origin retains compose, continuation for P and A, bind and execution. Verify actual mount identities, loaded runtime, process and FD chain at the original runtime points. Keep 15 H items, three CPU confirmations, then one weight per admitted seed. Preserve independent desktop reconciliation. Uncertainty after P locks the number without retry [C01][C08][C11][C18][C19][C34][C35][C36][C37][C42].

Local reproduction uses python -IB cl1313_hp_origin/sizing.py and python -IB cl1313_hp_origin/check_local.py. Checks cover arithmetic, static bindings and rejection of malformed primitive inputs. They exercise no authentic or imitation admission. Updated site observations remain with the coordinator [C02][C03][C04][C05][N01].

```claims
C01 | sha | T5\cl1313_hp_origin\operator_inputs.py | f6c2dcc1f3bb6fdcac564b5caaeafefbd7b0a4d6e362445282d53f9f3dba05e7
C02 | sha | T5\cl1313_hp_origin\sizing.py | fb2702708b5adc368cab68357530699c9c45edc39c06f48f575e2cca7f278694
C03 | sha | T5\cl1313_hp_origin\sizing.txt | 8d8361dd539072cdc187e7d9bd9e987385bdafd42f2088fca7453f71cd2c2a29
C04 | sha | T5\cl1313_hp_origin\check_local.py | d4d182d307bfd1bc7a6536fbf182efc8eda15198c89d18999c90237f417cab0e
C05 | sha | T5\cl1313_hp_origin\checks.txt | f86d2dd4805ffa68279e980e6a712ead2d6bd9ecddc013646a833f3f0c949fb0
C06 | sha | T5\cl_mainline_after_cl1312_20261216\FOLLOWUP_CL1312.md | 81e78d895f9b450c4740fc7fb236f2bb3ca1e60c88dee5ade9eec325a528e493
C07 | sha | T5\cl_mainline_after_cl1312_20261216\CLAIMS_FOLLOWUP_CL1312.txt | d85bee0dd03977d1d6c2b23caf0dbc090934fe64b3c39e0be5f9dc8929746c85
C08 | sha | T5\cl1312_hp_origin\HANDOFF_CL1312.md | 5f19743942de33c762ba04c877f9a040cbc56b5957ad81d69005c4d67cc6d7aa
C09 | sha | T5\cl1312_hp_origin\resources.py | f555579f2bebca19a40d01c666db9f8b50a39d51741ad81dc9e763613edfbb5f
C10 | sha | T5\cl1312_hp_origin\origin_outer.py | 1a6270d14d3122b6fbb0e80b829c035e2276c677d7f743f4cfd1600989015f58
C11 | sha | T5\cl1312_hp_origin\observer.py | d0500c2bc021f3e5d285cb3993a5c41c8aca23dcb6dd73c6ac32be00bd9c6501
C12 | sha | T5\cl1312_hp_origin\code_only.zip | 2a7e65198b7bb6b6eece12975200458573bececc3bdfd43ecdae77cb242d7ce5
C13 | sha | T5\cl1312_hp_origin\local.txt | e9c52db2001d5ec7a8e08db2dc9f21b81488620d2d03ca627711177b209255ab
C14 | sha | T5\cl1312_hp_origin\changes\cl1307_hp_heldout\sources.py | 035b57895f5768abd4065b10a5131aaa546e980a857e836646fa4b8412435c04
C15 | sha | T5\cl1312_hp_origin\changes\cl1307_keyan10\hp\controller.py | a376f784ea3acdbfdd305a2ee80597575d1538e24b2686adc9d1e93c4c01f88b
C16 | sha | T5\cl1312_keyan10\work\hpv.txt | a417e0452d76fdd5feb5a7a2d8fd98e8a200a45a5005abebb5ae6452b17f8109
C17 | sha | T5\cl1312_keyan10\hp\pins.tsv | 9eeb971c100f422f6cbb212e87e94eb395203db1ec9581a426610599c36347b8
C18 | sha | T5\cl1312_keyan10\hp\pc_link_r2.py | 8c96863020d62c65e11477d45b7c971d5d62f1c6656888d24cbafcc579d57a3a
C19 | sha | T5\cl1312_keyan10\hp\desktop.py | c83ba17dca7151fa7cca6361ec283e8cb0b07ecebfd360d6dbda479def6d6eb8
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9615_10.4.42.241\stdout.txt | 7e333634e01110622bc9ba76bdf5c5b97d9707c984f68c0244f24b7847f8c5d9
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9635_10.4.42.241\stdout.txt | 5a976684645e2222a566cc31a7d3fcb449316e8022395d50e3d57c5ac88677f4
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9615_10.4.42.241\meta.json | 965c20f67013555cb419b3310ebdd2087eea765cba2495a003fc694191726ef7
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9635_10.4.42.241\meta.json | 46e762ca4d7434206f228947f2bb63d80c641521cfa92915105eb1da50720386
C24 | sha | T5\cl131_post_seed2_tools\phase_b\bound_seed2.json | f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6
C25 | sha | T5\cl131_post_seed2_tools\tests\fixtures\unitraj_root\unitraj\models\autobot\autobot.py | ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431
C26 | sha | T5\cl131_post_seed2_tools\tests\fixtures\unitraj_root\unitraj\models\base_model\base_model.py | 86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65
C27 | sha | T5\cl131_post_seed2_tools\tests\fixtures\unitraj_root\unitraj\configs\config.yaml | d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b
C28 | sha | T5\cl131_post_seed2_tools\tests\fixtures\unitraj_root\unitraj\configs\method\autobot.yaml | df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82
C29 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C30 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C31 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C32 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C33 | sha | T5\cl1307_keyan10\OWNER_HP_CL1307.txt | 694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6
C34 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C35 | sha | T5\cl1308_hp_origin\adapter.py | 1f03413a8bb23a6933f411841101f7261f9fd096ccec6b0a42deb25839eb15fa
C36 | sha | T5\cl1307_hp_fd_r2\patches\hp07_fd.py | da43f2e62904d57f36c7a55158b4997ff266e0a704ec6be625e0c022ef123597
C37 | sha | T5\cl1311_hp_origin\activation.py | 783b4eb8a408301df8aa459f009b8b76150a1fd41f5e9a60731bd3a2d421b036
C38 | sha | T5\cl1306_keyan10\auto\core\policy.py | 23a5ba8b5836c7152aa1700a0ed5150cfb944efdc8da90c59795b6995219def3
C39 | sha | T5\cl1306_keyan10\auto\core\pair.py | d8d843b70522f490390bbed6533b92a73e51194730be493dabfd0f447413a947
C40 | sha | T5\cl1307_hp_heldout\weights.py | 49d7cf3c6fb4a93d96f04eb89bb96d93739a3f461dcf9f923fd5bbe3e1a671ea
C41 | sha | T5\cl1304_keyan10_execution\auto\CAPACITY.tsv | 83e2520ba7b24fb786529774ac56112d8de22da1918e3b630188f21c2dba67e5
C42 | sha | T5\cl1307_hp_heldout\parent_r2.py | 0e5acd48718825750f4cbfaefa283f4bcd3baec50f0d9669c65c7f8e9d07adf3
C43 | sha | T5\cl1306_keyan10\auto\core\resident.py | c363960e852e81cf78fa2db81b6ebf80bc8260614e17cdec1f208a0ea6e16bee
N01 | nocode | Local task scope, division of work and operator status
```
