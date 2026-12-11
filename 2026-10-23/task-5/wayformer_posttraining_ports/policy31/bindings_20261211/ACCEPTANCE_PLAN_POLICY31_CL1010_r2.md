# CL1010 Wayformer nuPlan policy31 acceptance supplement
Tier 0 - A fabricated CPU rehearsal can be repeated in a clean task-owned directory; no development scores or GPU are used.
Action: none
On 241 CPU only, under ~/cl788/wayformer_nuplan_policy31_rehearsal_20261211_cl1010_a01. The fake profile, fake reservations, scores and unlock will be confined to that root. No real authority or formal log; do not start production. This supplements the previous acceptance plan with the authenticated CL1010 request. [G01]

| Property | Positive case | Single-field violation |
|---|---|---|
| G1 fixture coverage | 20 invented evaluation windows on 5 days, 4/day; 5 strata and folds; L=0/1/2/3/7; same convert/fit launcher completes, 3 slices and 3 mode reports | Replace only the L_w field across the coverage fixture by 2; must fail the fixture coverage test before it can count as evidence. | [G01]
| G2 authority approval | Fake authority approved=true and bound to profile | approved=false only: refuse. | [G02]
| G2 stage | Fake authority for the invoked stage | stage=fit for convert only: refuse. | [G02]
| G2 reservation | Exact recorded byte range and digest on the fake log | offset +1 for 08 only: refuse before 06 can start. | [G02]
| G2 fit identity | As-built assembled header digest, verified unlock bytes and three slice identities | fit authority header SHA differs only: refuse; separately change only unlock digest: refuse. | [G02]
| G3 all-seed preflight | Reservations and three ledger+receipt bindings finish before first payload opening | Bound receipt digest for 08 only wrong: refuse before 06 and before any output root exists. | [G03]
| A1 shared files | 6 exact comparisons per variant | One header byte in V-add seed 20261006 action CSV differs: refuse. The previous trial also used 06. | [G03]
| A2 31 slots | Fixture conversion/fit sees total 31×sum(L) replacements and 31×number of replaceable windows deletions | Decrement one n_rows only: refuse. | [G03]
| A3 registered Δ | Native numeric 2.4881979157507845 in all modes | Same digits as string: refuse; separately set numeric 2.488: refuse. Previous trial tested the string, not numeric rounding. | [G03]

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\bound_launch_r3.py | ed731f361d13f37b346603f7ccb099e4ee546810b49f117851aba5d226181797
C02 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\make_bound_fixture_r3.py | 29c811fddaa0616376eb8c2a05aaa7996a6c32f9888c14db3e4e8580af8fa802
C03 | sha | T5\cl1010_gate_wf_nuplan_policy31_bundle_20261211\GATE_CL1010_WF_NUPLAN_POLICY31_BUNDLE.md | 43cd0d3788a577278bf114e135ceb61796e253e82a4b6bb279ceadb0821f16d2
G01 | line | T5\cl1010_gate_wf_nuplan_policy31_bundle_20261211\GATE_CL1010_WF_NUPLAN_POLICY31_BUNDLE.md | 28 | contains "G1"
G02 | line | T5\cl1010_gate_wf_nuplan_policy31_bundle_20261211\GATE_CL1010_WF_NUPLAN_POLICY31_BUNDLE.md | 29 | contains "G2"
G03 | line | T5\cl1010_gate_wf_nuplan_policy31_bundle_20261211\GATE_CL1010_WF_NUPLAN_POLICY31_BUNDLE.md | 30 | contains "G3"
N01 | nocode | planning record only; candidate CPU verification scenarios
```
