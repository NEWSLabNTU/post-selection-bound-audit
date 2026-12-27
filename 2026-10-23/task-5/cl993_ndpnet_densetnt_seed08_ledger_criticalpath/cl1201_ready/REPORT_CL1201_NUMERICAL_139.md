# CL1201 section 3 | NDPNet 20261008 | Independent 139 diagnostic
Tier 1 - A mistaken equivalence decision could affect production. Hold production and retain the measurements.
Action: read-only

## Diagnostic results

The original 243 S0 reference was already staged [C24][C25]. The same two windows and both S0 passes ran in a single tmux sequence on 139 [C01][C07][C12][C36][C41]. The terminal record binds the three JSON files [C03][C04][C05][C23]. Full precision maxima for 60 frames, 30 frames and scores, plus both exceedance counts, are in [MEASUREMENTS_139.tsv](stage139/records/MEASUREMENTS_139.tsv) [C02][C23].

| Pair | Rows | Equal XY | Equal scores | Equal combined | Changed first choice | Above 1e-3 m over 60 frames | Evidence |
|---|---|---|---|---|---|---|---|
| two vs formal S0 | 2 | 0 | 0 | 0 | 0 | 0 | [C02] |
| two N1 vs own S0 | 589 | 0 | 21 | 0 | 0 | 0 | [C02] |
| two N2 S0 vs own S0 | 2 | 0 | 0 | 0 | 0 | 0 | [C02] |
| p1 vs formal S0 | 5858 | 0 | 347 | 0 | 0 | 0 | [C02] |
| p2 vs formal S0 | 5858 | 0 | 337 | 0 | 0 | 0 | [C02] |
| p2 vs p1 | 5858 | 0 | 350 | 0 | 0 | 0 | [C02] |

The reporting copy compares integer indices by value, all six modes across 60 frames and all six scores as corresponding little-endian float64 bytes. The prior mixed-width index byte counter is excluded. Separate coordinate and score counts are shown alongside the combined count [C06][C28]. N1 covers 589 keys. N2 covers 653 keys for identity and value checks, with only the two S0 keys compared numerically against own S0 [C03][C06]. No inference about full action equivalence [N01].

The cross-host discrepancy remains a hold under the owner instruction. Tolerance and exact agreement are separate. The results are diagnostic only [C02][C26][N01].

## Deployment and relay

The executor verified 27274 entries on 139, with 27274 matches, zero missing, zero conflicts and zero unchecked within the manifest. The active site table, dependency manifest, verification time with offset and start receipt are retained [C08][C09][C10][C11][C12][C27][C34][C35][C39][C40]. Selected libraries came from 133. Matching libraries and separately pinned interpreter and host packages were used in place on 139. No whole-environment equality is claimed [C11][C19][C20][C21][C22][C33][N01].

The runtime from 133 to D was 2186549141 compressed bytes before base64. Its entire local relay record including encoding and metadata occupied 2916829310 bytes [C14][C16][C18][C29]. The earlier estimate used a different compression level [C28][C29][N01]. From D to 139 the input, runtime and bundle were 2661324800, 2186549141 and 170475520 bytes. Together these were 5018349461 bytes before transport overhead [C13][C14][C15]. Keep PC and server time stamps separate. Extraction warned of future modification times on sums139 and read139.py. The subsequent content checks matched [C10][C15][C30][N01].

At the owner's request six verified PC relay copies were removed, totaling 5580463061 bytes. The inventory retains full file digests. The two encoded streams retain metadata with payload placeholders. Original server files were left in place [C16][C17][C18][C31][C32][N01].

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\watch39.txt | dd00fa1fe2637b55bb8b6c7159d247b99d18227d9bc9c532a14df79c12a3ea29
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\MEASUREMENTS_139.tsv | f856235d37653458f92065e4f891c81a3ba350fea743a062be72821ed0f48934
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\two.json | 9ffd136fb5e5c3163c371a9f1713a57ea7e348170e479407b775c690aa398458
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\p1.json | b0918d66047028a5630ac6161f996335a49d3567e5f0328a0163cb78d754af53
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\p2.json | 34c847684ed6545537f4e565afd1ce659a90d017b24054a60cc5244cccdec86d
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\src\read139.py | 96c70c38b4d775f547781a5237a7e3417bbc30e1786e72d54aae39de62076d62
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\src\numerical139.sh | 8a69feb64681542390d2d711251e63c2b6a5934abf03b62c2e7e5c269c812f6c
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\CL1220_139_active.tsv | 05c845b3ae4bf9a21880aff6cfd7c7e11b07ea35021e03c8a699ac4029bbaf9d
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\sums139 | 3729cae929cb285c5d8ce8729a1b45f70426d5e5802e63bb8930714292f6cce6
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\verify139.txt | f94af5d0987fe087671b69b451f29b5b28e15b692ac94a0f86fa16ad9fc6608b
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\pre139.txt | f6d63ac248cd0ebb1349374db037564791a1003546073b9e64fe7dcb07903f09
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\start139.txt | 86d570e0931129c6b038d23214e64da432ef0f8e3855683bbfc8de4cd878f650
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\logs\native.tar.txt | 301cb4a7b18734261179bc7e946261cab2e3bb2c6c9120ede3c6afe20c2f6001
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\logs\runtime.tar.gz.txt | 1e335e05eff4c20ae87fb1e67513c31c6be84de5984003178350cf1f5ab12c3f
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\logs\bundle139.tar.txt | 0c1718ed8c566ac8aee08003f99a83246c1cd09642ad9d5330dbd5e8d2a47dcb
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\relay_inventory.tsv | cf86f918e0c95abdb1e552d84317353f2e85c560055b59418d58f1f2222d1c41
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\cleanup139.txt | 4610d55b8a73c7b90eec0700eec0d8de46f8524e93f0e0e554fd633704daae2f
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\cl1201_sendenv133_15103600.metadata | a064e6400bc9e1fe8764a0dfe02ec23bc1c3e39a6da1157a5b7e628fab49b482
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\env133.sha256 | 7f9b47f1ed939e4fb87ce4984ef509c859f1991dce11d66fe504cc7ed0137a61
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\common139.txt | 914a959487b5572faedfbcc83bab9e55de3ec408e89087683b4b438ff324fc01
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\localdeps.txt | 6e66b08047870fda6abc326db1a3643f84eef84b33c3262facf56a2050ff1502
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\site01.txt | e0ccfb8568296d7fd8f82eb1d23cc4b4d0774608c79d598dff631e43f10771a4
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\aggregate139.py | d32395e7c902c558fc9c688ed214f0ef9f57f846add381a2ea2b1f09e3642424
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\formal_s0_20261008.npz | bb4d1bf85239659bd888c494e50cd0d344f6537a6bd2a0c7149e3c8c1e81894b
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\formal_s0_20261008.json | 841b0e986310801165733ca7a582ae49cfda47a63c0a21daf01fca159c6dd216
C26 | sha | T5\cl1246_recovery_queue\SUPPLEMENT_CL1246A_NDPNET_139_D_RELAY_r3.md | eb1e98ebe7ceba1788c8e301b002e882e83642221a2f658b043d62177d8a735e
C27 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\REPORT_CL1201_NUMERICAL_133_139_r2.md | f296a321cf6a0f6b4b3743f8fb416260146bc83772ff2ec4f4b82e7043456b93
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\sendenv133.sh | 4c9e021e5a9362d7a2ba76f0af55df6ccb83185cb7254fe61464a479046a2730
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\unpack01.txt | 63b7d9795ab4d07f8dcfa2fd9746022b382d3e86cca57743c11974cc7b2c1b6a
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\cl1201_pull118_15101614.metadata | 766ecf8949c8fbbe683def3f683469c38fc73393c11b344c4be858f1fd03985a
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\relay_inventory.py | 85757f4a53d6dd7744a3149515472bcddb4a0fa6d15c7fcbd22014a3c69063b9
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\pack139.py | d2a36c22acebdba1d160a336948c0465a0104e8e45629d6b1f13b117107f732c
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\origin139.tsv | 1ef6c2b3e19f5e5ca4d75497923737122377879ca9416ebb57971678180427d0
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\site_table.py | c66d8d399e016149fd0e61901b246148188482f31c0dd97bf5de89744d6ae342
C36 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md | c31cd53e7d7ee0a8bac31462bf9178af3cd333d5ebabc2589a40b6589a1b428e
N01 | nocode | Owner instructions, operational notes and scope limits
C39 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\verify139.txt | regex ^MATCH 27274 | exactly 1
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\CL1220_139_active.tsv | regex MATCH | exactly 27274
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\watch39.txt | regex ^JOB_END rc=0 | exactly 1
```
