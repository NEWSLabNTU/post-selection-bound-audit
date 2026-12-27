# CL1083 | D2-B formal preparation: review fold-ins

Tier 1
Action: run

**F-9, F-10, F-6 supplement and F-7 supplement passed.** This is an addendum to the CL1078 F-1–F-8 delivery, not a release. The acceptance plan was written before execution. SSH #7280 staged and started the detached CPU checks; #7281 independently read the terminal records. No GPU, real label path or header read/list, real authorization, unlock, or formal access record was used [C01][C02][C03][C04][C05].

## F-9 — fit provenance and negative control

The source manifest was the original own fit's own-base MANIFEST.json (exact path below), not a list reconstructed from present bytes. The original CL1019 exit was rc=0, 2026-12-13 03:20:13.187 Taipei. All 13 content digests and sizes matched the source manifest; every file mtime was at or before that exit. The negative changed one finite system point while preserving its mean, and was refused before config generation. The observed manifest, exit digest and exact 13 comparison rows are bound to the archived host output [C05][C06][C08].

    CL1083_F9_MANIFEST {"path": "/home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/MANIFEST.json", "sha256": "d8b71567cc4c553f7c6c96ba06bccc818d7cf069178a49c79a0ed6ec345c384e [C14]", "mtime_ns": 1797074478294868653, "mtime": "2026-12-12T19:21:18.294869+08:00", "exit_rc": 0, "exit_ended_at": "2026-12-13T03:20:13.187+08:00", "exit_sha256": "4b70c6fe24163c857c692a909d1f4740b1850935750f06a858939b8e43d16759 [C15]"}

| Fit output | Manifest SHA-256 = observed SHA-256 | mtime (Taipei) |
|---|---|---|
| report_P7.json | ea2f76012f045e62fe194e8752bd6dcdd46e5818719214a9ab9f159d74ba1526 [C16] | 2026-12-12T19:20:33.448319+08:00 |
| actions/P_del_s20261006.csv | f45acc3b419cf6fd782ebb4a05218ec64b274f129d9e3f2526f3b1bfe124a072 [C17] | 2026-12-12T14:13:05.538308+08:00 |
| actions/P_del_s20261007.csv | 378473cf2997e1f5aae6430af7f179155be37ea926e2a1d0d9a1082de85dc3d1 [C18] | 2026-12-12T16:10:35.525311+08:00 |
| actions/P_del_s20261008.csv | f8cee7ef4849282cff1054985bf0a3f2ea9655760442cec7c3b3d39540e1b056 [C19] | 2026-12-12T18:08:29.333732+08:00 |
| actions/G_direct_s20261006.csv | e0a70e27c3d64a1dfb8ea9f78ffe4bb5ac62a7588ab11bc83360d8e0e8f44ded [C20] | 2026-12-12T13:51:54.851387+08:00 |
| actions/G_direct_s20261007.csv | 5e46948fdc77f7340194963a92eb55cfe83245361f41b908d91fb1b7895f9252 [C21] | 2026-12-12T15:49:30.405910+08:00 |
| actions/G_direct_s20261008.csv | defce61e74a5c2b9ba1e6c1ae289044082ff4b30ec3a3253662f0b16f2e58d4a [C22] | 2026-12-12T17:47:13.771493+08:00 |
| selection/P_del_s20261006.json | c313e0431223f5c965ccca498083ce0977ba18ba2d103c4745c79cfceb7f5f80 [C23] | 2026-12-12T14:13:05.540308+08:00 |
| selection/P_del_s20261007.json | f2661a8acc5043ca7e1b9dc934b7bbf1a19b8b27edcd19ac323be361450010eb [C24] | 2026-12-12T16:10:35.527311+08:00 |
| selection/P_del_s20261008.json | 8c51cdcc8d45b1356cde663140434e1230cdecd31c1f573fcdb0e2972d26972e [C25] | 2026-12-12T18:08:29.337732+08:00 |
| selection/G_direct_s20261006.json | fac576d9e2bc97e7843b99466c21812ba39e7df91c9d47c2867284cb997451c5 [C26] | 2026-12-12T13:51:54.875388+08:00 |
| selection/G_direct_s20261007.json | aee7ca8f41474ba9b3fd333f3aaab1209c762155197d98bfa797b552c87520ef [C27] | 2026-12-12T15:49:30.469913+08:00 |
| selection/G_direct_s20261008.json | 0867806f68414ccd6fb812939b98b6ed1a00bc273458f88cdada6406d081d908 [C28] | 2026-12-12T17:47:13.815495+08:00 |

The local candidate was decoded from the fresh host readback and checked against the emitted digest and the earlier candidate's exact bytes. Thus the bytes are unchanged, but now explicitly tied to the fit's manifest. The 17 entries in the files map mean 16 verified entries plus the approved fit-header digest, not 17 freshly checked label-free inputs. Fit CONFIG stores the Python/NumPy versions; the executable comparison separately uses the fit launcher path. See F-1–F-5 in CL1078 [C03][C05][C07].

## F-10 — actual aggregation code

The reporter loads upper policy31.core: its agg3 and components are the upper-core objects, not aliases or re-exports of the variants implementations. The two files contain distinct definitions; this is not a claim of numerical divergence. The numerical comparisons remain the CL1078 F-5 checks. The two reporting/aggregation import paths and exact jdump definition site are below [C03][C05][C06].

    CL1083_F10_SOURCE policy31.core /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/core.py f8c4fcd6e4c10e4a1bdd8719660ca3ab8b6c180f178ea001e369d7f690abfc50 [C29] lines 743
    CL1083_F10_SOURCE policy31.variants_v12.core /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/variants_v12/core.py 7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b [C30] lines 853
    CL1083_F10_SOURCE policy31.cl1012_r1.report_r4 /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/cl1012_r1/report_r4.py 09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78 [C31] lines 431
    CL1083_F10_BIND agg3 reporter_is_upper True upper_is_variant False reporter_file /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/core.py reporter_line 174 variant_file /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/variants_v12/core.py variant_line 183
    CL1083_F10_BIND components reporter_is_upper True upper_is_variant False reporter_file /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/core.py reporter_line 269 variant_file /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/variants_v12/core.py variant_line 278
    CL1083_F10_LINE /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/cl1012_r1/report_r4.py 13 from ..core import (K, METRICS, SYSTEMS, agg3, components, fsum_mean, quantile7, window_values)
    CL1083_F10_LINE /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/cl1012_r1/run_pipeline_r4.py 22 from ..variants_v12 import core as C
    CL1083_F10_LINE /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/cl1012_r1/run_pipeline_r4.py 23 from ..variants_v12 import label_variants as LV
    CL1083_F10_LINE /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/cl1012_r1/run_pipeline_r4.py 41 def jdump(path, obj):

## F-6 supplement — isolated formal-format stand-in

The outer runner hash-verified the copied runtime and feature inputs, then rebound HOME, RUNTIME, FORMAL, OUT and FEATURES to the isolated stand-in tree, with fallback blocked. The positive used four artificial arrays and exited 0. The slice-order negative changed only the bound slice ordering, refused before array access, and did not touch production [C05][C09]. All six negative cases logged zero array opens. The log's synthetic=False line denotes the formal file format, not real label data [C05][C09][C12].

## F-7 supplement — one claim per authorization digest

An exclusive claim file in the common root precedes the direct chain invocation. With a new output directory but the same fake authority, the second invocation exited 73 before calling the entry or creating that directory. The first detached synthetic chain exited 0; a separate deliberate exit-9 fixture retained its command, resolved interpreter, stdout/stderr paths and exit code. The logs were recovered after the starting SSH connection ended. No timed wrapper was used [C04][C05][C10][C12][C13].

## Modified-file register and remaining decision

No frozen implementation, treatment, or acceptance criterion was edited. Added: acceptance plan; fit-provenance and stand-in drivers; exclusive launcher; unexecuted formal launcher draft; staging/readback scripts; candidate byte copy, exact excerpts and this report. The proposed invocation is bash DRAFT_RUN_WF_D2B_FORMAL_CL1083.sh AUTHORITY_PATH ACCESS_SNAPSHOT_PATH UNLOCK_PATH. The full command is in the draft; it is not deployed as the production launcher. The three real paths await release. No retry exception was implemented; the coordinator owns any future retry decision under section 3 [C01][C02][C06][C07][C08][C09][C10][C11][C12][C13].

```claims
C01 | sha | T5\cl1083_supp_cl1078_d2b_review_foldins\SUPP_CL1083_D2B_REVIEW_FOLDINS.md | 84af4dbaf2bb1697d5d4da30d7a71dc5df9cef316fbfb91e5c2953d507173213
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_CL1083_FOLDINS.md | 6f798405ca5bfe078bbfaeabaece08a7e57864816f404af3081a8a69f42fb2e9
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1078_D2B_FORMAL_PREP_r2.md | 1081d6ef4501817469ccf7c4b098754fa23c45f3d70f061f24ed61d86f299c8a
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7280_10.4.42.241\stdout.txt | 7e220ac809a13591d3dcf0335005605ac5bd828a64949ed9387cf58899959c8a
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7281_10.4.42.241\stdout.txt | 9a6e63fbde1449e179daa49a4b7d0c13183441294cdba10de73e48c9f03849d4
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | 2e6d2edb746ef13a3a0bc0fc562685a8ee9d6f340d124381408a1ef81944d469
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\FORMAL_CONFIG_CL1083_CANDIDATE.json | 07c8f1efc6763158d346a9b8f48118c58bc77a23fcbb12f81b0fa8db37d2c594
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\check_cl1083_fit_provenance.py | 8826c13c30505f0e69ef837b27ddf1e242d3ce9f7eb90f956b90225a384eecc3
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_cl1083_formal_standin.py | dbb2f4fea41d83642478e7186abdd1693a0f576d23ace96e81233aea0672e9ce
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_wf_d2b_claim_once_cl1083.sh | ac949d1ebc41725af2e31fc7381866eaaf77157ab72651e8c0ac143b3dfb081d
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DRAFT_RUN_WF_D2B_FORMAL_CL1083.sh | 637e960117bbfad588405b0a231a958c5626209a67db67f0af70817649ff8288
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\STAGE_AND_START_CL1083_SYNTHETIC_241.sh | a406c9acdf0e138a036e23678888972d48158ba0931976552b631445683f18a3
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\READ_CL1083_RECEIPT_241.sh | 57830e8498a37c55f257cfc132a5698d1ac51054be262052386717368f4097e7
C14 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_MANIFEST .*d8b71567cc4c553f7c6c96ba06bccc818d7cf069178a49c79a0ed6ec345c384e.*$ | exactly 1
C15 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_MANIFEST .*4b70c6fe24163c857c692a909d1f4740b1850935750f06a858939b8e43d16759.*$ | exactly 1
C16 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*ea2f76012f045e62fe194e8752bd6dcdd46e5818719214a9ab9f159d74ba1526.*$ | exactly 1
C17 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*f45acc3b419cf6fd782ebb4a05218ec64b274f129d9e3f2526f3b1bfe124a072.*$ | exactly 1
C18 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*378473cf2997e1f5aae6430af7f179155be37ea926e2a1d0d9a1082de85dc3d1.*$ | exactly 1
C19 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*f8cee7ef4849282cff1054985bf0a3f2ea9655760442cec7c3b3d39540e1b056.*$ | exactly 1
C20 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*e0a70e27c3d64a1dfb8ea9f78ffe4bb5ac62a7588ab11bc83360d8e0e8f44ded.*$ | exactly 1
C21 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*5e46948fdc77f7340194963a92eb55cfe83245361f41b908d91fb1b7895f9252.*$ | exactly 1
C22 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*defce61e74a5c2b9ba1e6c1ae289044082ff4b30ec3a3253662f0b16f2e58d4a.*$ | exactly 1
C23 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*c313e0431223f5c965ccca498083ce0977ba18ba2d103c4745c79cfceb7f5f80.*$ | exactly 1
C24 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*f2661a8acc5043ca7e1b9dc934b7bbf1a19b8b27edcd19ac323be361450010eb.*$ | exactly 1
C25 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*8c51cdcc8d45b1356cde663140434e1230cdecd31c1f573fcdb0e2972d26972e.*$ | exactly 1
C26 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*fac576d9e2bc97e7843b99466c21812ba39e7df91c9d47c2867284cb997451c5.*$ | exactly 1
C27 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*aee7ca8f41474ba9b3fd333f3aaab1209c762155197d98bfa797b552c87520ef.*$ | exactly 1
C28 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F9_ITEM .*0867806f68414ccd6fb812939b98b6ed1a00bc273458f88cdada6406d081d908.*$ | exactly 1
C29 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F10_SOURCE .*f8c4fcd6e4c10e4a1bdd8719660ca3ab8b6c180f178ea001e369d7f690abfc50.*$ | exactly 1
C30 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F10_SOURCE .*7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b.*$ | exactly 1
C31 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1083_F9_F10_RAW_EXCERPTS.txt | regex ^CL1083_F10_SOURCE .*09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78.*$ | exactly 1
```
