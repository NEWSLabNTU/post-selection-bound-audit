# Source reception acceptance
Tier 1 - Crediting a partial packet as complete MTR source would undermine replacement identity; recover before forward execution.
Action: none

The delivered source packet reports itself partial. Receive it and credit the new deployed-slot provenance, while preserving the original-source and complete-map dependency. [N01]

| Property | Script and criterion origin | Positive / single-field failure |
|---|---|---|
| Exact delivered bytes | C01 checks handoff publication, adjacent PASS, bound manifest and listed file hashes | Published bytes pass; changed file digest fails |
| Same named action and cached history | C01 joins the delivered slot record and cached row IDs to the prior accepted readback | Same window, removed ID and inserted ID pass; substituted ID fails |
| Previous four-field comparisons remain reusable | C01 requires unchanged source-member SHA before crediting earlier readback | Same authenticated member passes; changed member fails |
| Incomplete input stays incomplete | C01 invokes the previous input validator on the available keys | Missing MTR fields produce a schema refusal before forward; accidental admission fails reception |

These checks exercise the new receiver linkage. They do not repeat the earlier tensor-edit checks or introduce a prediction experiment. A valid complete source packet would require a subsequent source-to-MTR preparation and execution, which this partial packet cannot establish. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/receive_source.py | bfcc28d56e79fcc6f2ee3c26a74c11c942a5925e96dacbf8f50f96b3aafc0364
N01 | nocode | Scoped reception plan and scientific limits; no complete-source or forward acceptance is claimed.
```
