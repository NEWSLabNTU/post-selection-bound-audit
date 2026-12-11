# CL842 | Source snapshot input discrepancy
Tier 1 - A short release member list could omit reviewed authority documents. Reconcile the source root before drafting. [C01][C05]
Action: none

The historical generator matches the digest in the revision 09 r1 creation record. It hardcodes the candidate, predecessor snapshot, predecessor draft and destinations. An unchanged invocation would use the historical locations. [C03][C04]
An independent read-only inspection reproduced the historical 16-member map exactly [C01]. The same membership rule finds 14 members at the revision 11 root. The sibling authority directory is absent. Its two missing filenames and historical byte digests are recorded in the inspection output. The sole changed digest among common members belongs to the role execution source. [C01][C02]
Property 2 therefore remains unresolved. The source snapshot, release draft, diff and downstream tests are pending. A proposed supplement would authorize copying those two hash-verified original files to the candidate sibling authority directory and rebinding the historical snapshot routine to the named revision 11 paths with revision 09 r1 as its predecessor. Preserve the original program and its membership assertion. [C01][C03][C05]
Scope: local dispatch and receipt verification, searches within the historical prelaunch directory, candidate member enumeration and hashing, historical generation record, and candidate builder source inspection. The candidate roots received no writes. The inspection script, output and this stop record are under the new prelaunch directory. No release operation or remote request was issued. [C01][C02][C05]

```claims
C01 | sha | cl286_noise_controls_execution/amendment04_revision11_prelaunch/SNAPSHOT_INPUTS.json | 773e1ebfd1330f56e09533cf8ba1006a3edb502bdc265f4a80475f3883a4e9f1
C02 | sha | cl286_noise_controls_execution/amendment04_revision11_prelaunch/check_snapshot_inputs.py | 52f2599e06e5d498f958f3be0947eb7e1c45ecb0b17ff58ab6763ce5b7eda385
C03 | sha | cl286_noise_controls_execution/amendment04_revision09_cl540_prelaunch/assemble_release09_draft.py | ce4e6beb239d3392fb8eac1349023361941de92064e47fb4913f37c7cf65cfe1
C04 | sha | cl286_noise_controls_execution/amendment04_revision09_cl540_prelaunch/records/RELEASE09_DRAFT_BUILD.json | 69dabf117d2299e90a89eb3ea8f08b52f651151fe835a1c4fe4048fcd82ae16f
C05 | sha | cl842_cl286_release_procedure_rev11/DISPATCH_CL286_RELEASE_PROCEDURE_REV11.md | 562c60b57b4411cfa07153a82666db620f6928954c28fba181742f61ab06367f
```
