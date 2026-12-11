# CL829 local construction checks

These CPU checks cover the generated package and static strategy helpers before server smoke. The later GPU acceptance has its own bound inputs and segment plan.

| Check | Script and SHA-256 | Expected and origin | Passing case | Single-field challenge |
|---|---|---|---|---|
| Exact derivation | `check_local_entry.py` `83f6eb6301d016813af9ca0146beb0cfefd07302585ff306962d7b66c280f24b` | Every generated module compiles and matches the derivation inventory, CL829 r2 P1 | Read the untouched generated bundle | A changed module digest fails the inventory comparison |
| Ordered prefix | Same local checker | Both physical fields match at the same positions, Supplement 04 | Two physical identities in registered order | Swap adjacent entries |
| Replica state | Same local checker | Same typed values give identical component hashes, CL829 r2 P7 | Compare two reads of the fixture state | Change one tensor element |
| Reference gradients | `check_attention_double.py` `ee5ca78a250353bc3d13620ddca4e07d3532556f42cfba9f4bdd35caaf5ec565` | All four float64 outputs agree on the small fixture, CL829 r2 §3.B S1 pre-threshold correctness only | Include two batches, repeated keys, invalid slots and an empty query | Change one local key to another valid key |
