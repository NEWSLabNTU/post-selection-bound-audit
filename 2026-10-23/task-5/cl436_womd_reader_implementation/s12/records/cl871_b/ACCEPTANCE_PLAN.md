# CL436 item B synthetic acceptance plan

Check driver `exercise_fixtures.py`, SHA-256 `1dfc206be11e9b578bbc0b5e8077360a57a1c49540639bc8164f6e5c6d485f80`. Code under test `count_tie_exposure.py`, SHA-256 `8b3354a40875589c37403d31f643de54a295f5ad3feb5b53d26cd48ab4d0c936`. Governing criteria are dispatch r2's measurement section and A–F r6 section B.

| Property and reason | Positive witness and predicted observation | One-field violation and predicted observation |
|---|---|---|
| Byte equality preserves signed zero | Two identical winning swaps distinct from S0 give (1,1,1). | Set one matching zero's sign bit in the signed-zero fixture. Its distinct byte keys give (0,1,1). |
| Exact finite numerical equality | Signed-zero variants agree numerically across all 60 coordinates. | Make one coordinate the next finite float32 above 1 in the one-bit fixture. Counts are (0,0,0). |
| S0 exclusion | Numeric-equal winning swaps distinct from S0 expose their pair. | Set their common trajectory equal to S0. The result is (1,1,0). |
| Unordered distinct swap pairs, within a single window | Three equal swaps distinct from S0 produce exactly three pairs. Deletions, order controls and nonwinning modes in the same fixture deliberately share trajectories. | Duplicate one signed action triple in a ledger identity row with its shard aligned. The independent expected action grid detects the duplicate. |
| Totals and distinct exposed windows | Seed 06 has per-window exposed counts 1,1,0,0,3. The fourth total is 3; seed 07's three pairs are in one window; seed 08 has zero exposures. Per-window fixtures use noncontiguous indices. | A sum of pairs in place of a count of indicators produces 5 and 3 instead of 3 and 1. |
| Stored winning-mode alignment | Equal maximal probabilities at modes 1 and 2 with stored mode 1 pass first-argmax authentication. | Set one swap's stored mode to 2. Refusal, no successful window count, no table. |
| Indexed shard authentication | Pinned index and indexed shard digest agree with bytes. | Alter one digit of the shard digest in the authenticated index. Refusal before parsing the shard. |
| Report-pinned index authentication | Fixture header and identity/index pins match the run contract. | Alter one digit of the index pin. Refusal before successful coverage. |
| Output separation and coverage | Each successful receipt reports all synthetic windows and actions validated, with one row per window and only the schema's two keys and three counts. | A refused fixture has zero validated windows and no result table. |

The fixture inputs and outputs are created inside a new `synthetic_fixture_evidence` directory beside these files. No input from the three proposed host ledger roots enters this acceptance run.
