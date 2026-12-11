# Saved F4a generation-one acknowledgement contract

Offline analysis of existing synthetic bytes. The main executor runs the pinned script once under its offline guard. An unexpected result, an exception other than the prescribed ValueError, or a changed source/input stops acceptance. Retain raw stdout/stderr for partial output. Write the exclusive success record only after the last predicate passes.

- `run_saved_ack_contract.py` SHA-256 `32b8565fe54fa9eeca7fc395f5fe157524bcc0e20aee1fa8123ccc1cbec3fc13`
- `f4_predicates.py` SHA-256 `b704a436205f50265c1bd8dd2456c5a65cd67e656869b92a10a9d9a4c4a22835`
- `F4_PREDICATES_S8_TO_S9.diff` SHA-256 `8e04493d32ff80dae8895e69faa247d2acb1831363b38348df7fee3e3269b782`

## Producers, consumers and approved observation

Revision 12 cl286_truth.py, run_truth_stage, constructs the durable identity from auth_args[1] and [3]. It stores these two SHA fields, role and acknowledgement in the per-role acknowledged record. FileJournal.exchange stores session run_id, mode, freeze and bindings, sequence, role, payload and its canonical SHA in the envelope. validate_ack checks the full transport identity before exchange returns the nested acknowledgement. cl286_controller.py acknowledge_snapshot binds the payload and the response to the authoritative sequence. existing_receipt reconstructs each full text section using receipt_entry and receipt_text and returns role, number, time, preceding digest and resulting digest. The same acknowledgement must match both saved copies. The local verifier extracts only the four pure controller helpers and original F4 validate function by AST. All candidate module top-level, transport and execution paths remain unexecuted. The full derived F4 check runs on original log bytes and baseline number 2, capacity_refused, 2 roles, generation 1, F4a.

## Frozen inputs

CASE = cl286_noise_controls_execution/c849F4aS8, S8 = cl286_noise_controls_execution/c849/s8_f4_01, CAND = cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04.

- witness: `CASE / 'records/witness_g1.stdout.txt'` — `4f39a1853de814f694cdf84d75f36aa84129ea565b8cc60cb8ba12d1114a9a8d`
- log: `CASE / 'records/synthetic_log_g1.md'` — `20b64a03ab388cb54d3185de7b6141aa3638cb84ad31fc5c673e8481500b294e`
- initial: `CASE / 'records/initial_copy.json'` — `8aa3e062736be54e7ec0b2327f9acca2ceafa0514bad7b1549fee7787eb26c1a`
- baseline: `S8 / 'SYNTHETIC_BASELINE.md'` — `b44ad76d5248a1af9dbd6519b2305ce5072465a4060defeef58c032a8d334024`
- prepared: `CASE / 'PREPARED.json'` — `e18b8ab6425f2d3038b499e7a83773dbe8bf7d453466c5ada661bdd31a6aa2e4`
- controller: `CAND / 'cl286_controller.py'` — `c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af`
- truth: `CAND / 'cl286_truth.py'` — `b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611`
- old_checker: `S8 / 'f4_predicates.py'` — `2ffc3d9fd565eabc9b24b9030c8d7556c80c0f57e94c6d853caa7a4100ac819f`
- exercise: `S8 / 'f4_check.py'` — `8a0e7c09c78305e4cf5a0fed7a18ad34967da06ddcd543730bccd77fb6cca51e`

## Property matrix

Every row uses the script and checker pinned above. The positive is the same unaltered saved F4a generation-one witness, initial record, baseline, generation log and PREPARED, under both the inherited validate and complete check. Each mutation uses a fresh in-memory sample and changes just its named field. Correct rejection means an exact ValueError message. A traceback or KeyError cannot satisfy a negative.

| Property / mutated input | Positive observation | Negative expected | Source of criterion |
|---|---|---|---|
| source cl286_truth.py | Complete saved predicate accepted | bound revision | S8 inherited controls |
| A1 status | Complete saved predicate accepted | completed receipt | S8 inherited controls |
| A3 opened | Complete saved predicate accepted | unused evidence | S8 inherited controls |
| A2.acknowledged_record.freeze_sha256 | Complete saved predicate accepted | durable freeze identity | S9 §1–2 and native record contracts above |
| A2.acknowledged_record.bindings_sha256 | Complete saved predicate accepted | durable bindings identity | S9 §1–2 and native record contracts above |
| A2.acknowledged_record.role | Complete saved predicate accepted | durable role identity | S9 §1–2 and native record contracts above |
| A2.acknowledged_record.acknowledgement.after_sha256 | Complete saved predicate accepted | durable acknowledgement | S9 §1–2 and native record contracts above |
| A2.envelope_record.run_id | Complete saved predicate accepted | envelope identity | S9 §1–2 and native record contracts above |
| A2.envelope_record.mode | Complete saved predicate accepted | envelope identity | S9 §1–2 and native record contracts above |
| A2.ack_record.run_id | Complete saved predicate accepted | response binding | S9 §1–2 and native record contracts above |
| A2.ack_record.mode | Complete saved predicate accepted | response binding | S9 §1–2 and native record contracts above |
| A2.ack_record.payload_sha256 | Complete saved predicate accepted | response binding | S9 §1–2 and native record contracts above |
| A2.envelope_record.payload_sha256 | Complete saved predicate accepted | original payload binding | S9 §1–2 and native record contracts above |
| A2.actual | Complete saved predicate accepted | original payload binding | S9 §1–2 and native record contracts above |
| A2.envelope | Complete saved predicate accepted | data hashes | S9 §1–2 and native record contracts above |
| A2.ack | Complete saved predicate accepted | data hashes | S9 §1–2 and native record contracts above |
| A2.acknowledged | Complete saved predicate accepted | data hashes | S9 §1–2 and native record contracts above |
| A2 generation log append time, change final seconds digit | Native existing_receipt and durable/transport objects agree | desktop log linkage | Controller reconstructed section plus authoritative digest |

The original witness contains the A1/A2 spawn prefix, no subsequent opens, a capacity refusal before A3, and a final exit-check object. The full check retains those predicates, along with ordering, prefix length, candidate and material identities and all three per-role record digests. Binding checks separately pin the pre-run baseline hash/number, matching log prefix, nonce, controller/checker/exercise sources and saved inputs.
