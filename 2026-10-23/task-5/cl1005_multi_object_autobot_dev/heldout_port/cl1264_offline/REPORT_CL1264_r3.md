# CL1264 | Main caller and evidence alignment [C20]
Tier 1 - A false process match could misattribute an opening. Preserve uncertainty and withhold launch [N01].
Action: none

Revision 3 places the site claim before the long input list after two document refusals [N01].

**Static proposal. Stop at authenticated handoff.** Three offline copies and one diff. No invocation of either launcher or collector, new test, live input, evaluation, service, release or deployment. Methods, displays, quota and the CL1260 parent remain unchanged [C01][C03][C11][C12][C13][C14][C20][N01].

## WALK delta

In cl1264_offline, call_formal.sh lines 4–6 exits 3 unconditionally before sourcing anything. The historical command below that refusal is unreachable. Lines 14–28 pin the revised common file and compare ho_label.py to the CL1260 parent digest. ho_start_common.sh lines 8–9, 76–96 and 120 bind the revised collector and include parent_sha256 in the same outer and inner RUN.json identity. Neither the historical configuration literal nor the old evidence digest authorizes this bundle [C03][C05][C06][C11][C12][C14].

Reuse the exact python -B ho_label.py argument order for mode, config, config-sha, root, release, release-sha and shared-line. The caller at lines 23–28, common lines 67–73 and ho_evidence.py lines 121–123 agree. Command and comm checks identify a candidate process. Authentication also requires the independently observed child PID for this invocation [C11][C12][C13][N01].

Site boundary before import. A site-controlled verifier must bind the immutable caller, common, interpreter, parent, collector, import roots and dependencies including isolation and CL1252 q6 to the approved bundle. The supplied source identities cover a subset. code/v2/ho_common.py lines 24–25 and 122–159 run after parent import. CL1260 lines 369–374 also check q6 after import. Neither supplies pre-import trust. No complete authenticated bundle or updated config identity follows from these files [C03][C07][C08][C09][C11][C12][C13][N01].

## EVIDENCE delta

The trusted launch supervisor must supply main(argv, site=..., caller_run=...) from the same evaluation as site.identity and site.plan.run. Keep the sole accounting.start at CL1260 line 292, reader reservation at 85–108 and receipt check at 320–327. Evidence never calls start or issues counts. The two creation reservations and acknowledgments stay in q6.py lines 136–180 [C03][C08][C13][N01].

[C09][C13][N01] The same supervisor must inject ordinary_namespace (Ordinary for that plan and authority), caller_run, authenticated_run (independently expected complete RUN mapping), authenticated_ev (assigned evidence folder) and authenticated_pid (observed child integer) into the collector. These are proposed in-memory inputs. Never derive them from RUN.json, PID, argv or the plan alone [C13][N01]. Lines 21–46, 140 and 254 bind the folder and record to the plan release, root receipt, parent and evidence version. Lines 159–160, 216, 354 and 371–381 tie the process and POST_EXIT checks to that identity. Missing PID cannot prove zero through the process check or complete the evidence. Unknown counts as used. Preserve existing notstarted proof separately at lines 317–342 and never infer it from exit 3 alone [C03][C09][C13][C14][N01].

No such supervisor input is available here. CL1260 lines 408–409 call main without injection. Common lines 159 and 162 use isolated Python with no provision for guarded imports or trusted globals. Both branches remain blocked. Any change to the actual process command requires corresponding PID and evidence review. No CLI override or substitute provider is supplied [C03][C12][C13][C20][N01].

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\REPORT_CL1260_r2.md | 263b40eaf6c38153f7cef6640b6cb6b0bcec2d4fac595f07651293ecd9d6eec3
C02 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\CLAIMS_REPORT_CL1260_r2.txt | 4fea31765be7b81512f7adad86d320e28ccbee97e5f8b981287e608b34bcc190
C03 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ho_label.py | e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\ho_evidence.py | 10274bfa9889fb2e13cc09dd264b4b4593125b553079ea727190959ad350e259
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch_gen\call_formal.sh | 3afd9b878a1067a159bc531770738344cfb8888fa89736277a9bc4179f58bf0a
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch_gen\ho_start_common.sh | f0f4c4fc2f8158e328155338205977de428966076bc4fd985bc0afdc5d38bf17
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\q6.py | c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\isolation.py | af72b376c4f4ab27f036905df46f58f79ece92cd54a1a85c0e0c8d67a5aea2b5
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\call_formal.sh | cba76c3aa12dabb1947e63f7a4c8d79b16b92ef1a0e6a9698b82af9b8c9fd101
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\ho_start_common.sh | 9703640c4de1aaef0c007a66c4c7321acd96ac41b126aeb467a563b125b218ce
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\ho_evidence.py | 47eb92b1c92256566906c0226cb5570932d8c4566ff614d94efdae6a0430f170
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\ENTRY.diff | 90b4fc72d154721b69a924bbff525983d4a4b46a32354fce0193d58a5d0175f3
C20 | sha | T5\cl1264_autobot_entry_alignment\DISPATCH_CL1264_AUTOBOT_ENTRY.md | 37a61756f69c845fdc5aba1bfa4fe5460d4d89f88d487e2c76fc728facfe08aa
N01 | nocode | Scope and pending site inputs
```
