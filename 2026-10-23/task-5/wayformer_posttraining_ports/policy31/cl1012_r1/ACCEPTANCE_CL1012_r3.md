# CL1012 F1–F6 acceptance plan
Tier 1 - Isolated CPU candidate evidence only [C05]; if a result contradicts the dispatch, retain the first result and stop.
Action: none

| ID | Checker | Property and source | Positive | Single-field negative |
|---|---|---|---|---|
| F1 | rehearse.py and verify_l.py [C01][C02] | S05 line 27 via generated l_contract.py; one set of cuts, L=0 remains its own P7 category [C05][C06] | Both reports use the Wayformer bands, P7 includes L=0 | P8 band scheme set back to the legacy pair, leaving P7 unchanged; equality checker rejects |
| F2 | verify_l.py [C02] | Registered S05 positive window counts [C05][C06] | Read only L_w of the exact 241 feature eval CSV and count each bin | Increase only the first cut by one; count check rejects |
| F3 | rehearse.py and revised fit entry [C01][C03] | Dispatch F3 [C05] | All three good reservations pass before creating fits | Add 1 to only additive log byte offset; no fits or payload open |
| F4 | rehearse.py and revised fit entry [C01][C03] | Dispatch F4 [C05] | Authorized additive-only recovery uses a new sibling and six exact files against original own_base | Change only bound prior own_base digest; reject before creating recovery outputs |
| F5 | rehearse.py and common supervisor, called via wrapper shell scripts [C01][C04][C07][C08] | Dispatch F5, CL231 GPU rule and log requirements [C05] | Matched fake PC snapshot, timestamped actual open markers and rc=0; fault exit is preserved | Snapshot SHA differs from source [C05]; no conversion output; injected child exit 17 must remain 17 |
| F6 | rehearse.py [C01] | Dispatch F6 [C05] | Both same wrappers on 241 CPU, 20 fake windows including L=0; complete fit, one additive failure, separate retry and six-file identity | Calling entry directly would lack wrapper timestamps, snapshot and EXIT record; not acceptable evidence [C05] |

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\rehearse.py | ca82a903e7b9f6009d42a46ad192522c7a79e639952d3705f5e03e93e224d221
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\verify_l.py | f0ce4f4d2735b92ff793e76571d83c0c3338c4dd782d9fb9526893021da1e65e
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | d2798784bc6d3e3ea8eab9e85f2c305824b1ab10ce35df042877b195f780cf66
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper.py | 8adf5d367e2a822be75f2a87b2a00e455aa69433b6fbe225634fe145a77934c6
C05 | line | T5\cl1012_wf31_round1_prelaunch\DISPATCH_CL1012_WF31_PRERELEASE_FIXES.md | 48 | contains "F6"
C06 | line | T5\cl788_wayformer_ledger_stage_b\records\S05_FULL_VERIFY_RAW.txt | 27 | contains "wayformer_positive_L_counts"
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_convert_241.sh | 5c2a26252b1687c1fc25463d28f5a2a3df3d7673b1213edd07d7bc78e7f3b24d
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_fit_241.sh | f3b6f6abc2a2d2c81970413b2bbc4e249d950dda17577541e6f69c863fcf689f
```
