# CL1012 F1–F6 acceptance plan
Tier 1 - Isolated CPU candidate evidence only [C05]; if a result contradicts the dispatch, retain the first result and stop.
Action: none

| ID | Checker | Property and source | Positive | Single-field negative |
|---|---|---|---|---|
| F1 | rehearse_r2.py and verify_l.py [C01][C02] | S05 line 27 via generated l_contract.py; one set of cuts, L=0 remains its own P7 category [C05][C06] | Both reports use the Wayformer bands, P7 includes L=0 | P8 band scheme set back to the legacy pair, leaving P7 unchanged; equality checker rejects |
| F2 | verify_l.py [C02] | Registered S05 positive window counts [C05][C06] | Read only L_w of the exact 241 feature eval CSV and count each bin | Increase only the first cut by one; count check rejects |
| F3 | rehearse_r2.py and revised fit entry [C01][C03] | Dispatch F3 [C05] | All three good reservations pass before creating fits | Add 1 to only additive log byte offset; no fits or payload open |
| F4 | rehearse_r2.py and revised fit entry [C01][C03] | Dispatch F4 [C05] | Authorized additive-only recovery uses a new sibling and six exact files against original own_base | Change only bound prior own_base digest; reject before creating recovery outputs |
| F5 | rehearse_r2.py and common supervisor, called via wrapper shell scripts [C01][C04][C07][C08] | Dispatch F5, CL231 GPU rule and log requirements [C05] | Matched fake PC snapshot, timestamped actual open markers and rc=0; fault exit is preserved | Snapshot SHA differs from source [C05]; no conversion output; injected child exit 17 must remain 17 |
| F6 | rehearse_r2.py [C01] | Dispatch F6 [C05] | Both same wrappers on 241 CPU, 20 fake windows including L=0; complete fit, one additive failure, separate retry and six-file identity | Calling entry directly would lack wrapper timestamps, snapshot and EXIT record; not acceptable evidence [C05] |

| F7 | same fit wrapper [C01][C04][C08] | Fault injection allowed only for isolated rehearsal output | In rehearsal the agreed synthetic fault is observable; a separate CPU-only formal-branch probe with no fault flag is independently refused [C01][C04] | On the same non-rehearsal probe, add only fake_fail_mode=additive. Refuse specifically at injection admission, with no invocation or output directory [C01][C04] |

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\rehearse_r2.py | 6e693cb7cde5e4e39486c9759437eb97b196331a7202181f1bfece0602fc7e78
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\verify_l.py | f0ce4f4d2735b92ff793e76571d83c0c3338c4dd782d9fb9526893021da1e65e
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | d2798784bc6d3e3ea8eab9e85f2c305824b1ab10ce35df042877b195f780cf66
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 0fcf0067102e911b9d6f97ed9413cf2106ac9ccb87198616f459345d4af7f020
C05 | line | T5\cl1012_wf31_round1_prelaunch\DISPATCH_CL1012_WF31_PRERELEASE_FIXES.md | 48 | contains "F6"
C06 | line | T5\cl788_wayformer_ledger_stage_b\records\S05_FULL_VERIFY_RAW.txt | 27 | contains "wayformer_positive_L_counts"
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_convert_241_r2.sh | cdfc2013ceed5eb3828603926de3958cd6b13aa0c0a24c2af9964cbac8ba2d60
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_fit_241_r2.sh | 5da520baad8d32fc4d3b20b3136717c6dfdd4472c28a615802740e0bc0aba5a1
```
