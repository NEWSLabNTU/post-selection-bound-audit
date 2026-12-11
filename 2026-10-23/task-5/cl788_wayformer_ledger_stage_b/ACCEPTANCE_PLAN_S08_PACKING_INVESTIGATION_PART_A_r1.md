# Acceptance plan: CL788 seed 20261008 packing investigation, Part A (reads on 142, writes nothing there)

Tier 1 - if a check here is wrong, seed 08's packing comparison is settled on a misaligned or incomplete count; recovered by: the two ledgers, DIFFERENCES.jsonl and RECEIPT.json stay unchanged on 142 and the reader can be rerun.
Action: none (plan; the runs below follow once its digest is recorded)

Written 2026-12-06 20:52 by the session 「CL462 接续」 for dispatch `DISPATCH_CL788_S08_PACKING_INVESTIGATION_20261206.md` (aa4a2da6af4f3cf936f860c64c016d24a1cd5f2ffc5f1f310aa5a2c84fbaa9d5), section 1. Part B is planned separately.

## 1 Files this plan binds

| Role | Path (under `T5\cl788_wayformer_ledger_stage_b\records\` unless shown) | SHA-256 |
| --- | --- | --- |
| Reader program (runs locally on stand-ins and on 142, same bytes) | `s08_packing_reader_20261206_01.py` | 4463076e6a89412f02c07906ccfd5220e1440b90a58adda3d94b436e185f8932 |
| Builder of the 142 script (row A1d) | `build_s08_reader_script_20261206_01.py` | 83dc4dbaf65209b2b03e442e8d2ab4079cb66b362a55ed6a3d2ed54a8e294bbe |
| Static write scan (row A6c) | `scan_s08_reader_writes_20261206_01.py` | b56e34fe123094a255ac0de95ee140cc2f31dbe1b9da22f2ecc2651f9216ccb3 |
| Local stand-in harness (all must-fail cases, local pass case) | `test_s08_reader_standin_20261206_01.py` | 0bb9dbffd955ccd5572aec95ac143851d63ee22de96f09913d752698c4e3ecf3 |
| Closeout JSON, source of every expected value (dispatch C02) | `S08_CLOSEOUT_20261206_03_JSON.txt` | 576728200d5b340b31fed620a25ae5c64de275302b54c9cc9ef004895a17eb48 |
| packing.py, PC copy (dispatch C24) | `T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py` | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457 |
| packing_gate.py, PC copy (dispatch C25) | `T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py` | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45 |
| ssh wrapper (dispatch C01) | `T5\cl471_wayformer_training\remote\ssh142.py` | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d |

The 142 script `investigate_s08_packing_20261206_01_142.sh` does not exist yet. The builder writes it after this plan is recorded (mode "x"); its digest is printed by the builder and checked by the ssh log. It holds the reader program byte for byte inside `PROG='...'` (the builder refuses otherwise) and the expected values as literal arguments.

## 2 How the reader is shaped (what the rows check)

- One python process, `CUDA_VISIBLE_DEVICES=''`, `python -I -B -c "$PROG"` with stdin from /dev/null. No heredoc (a large heredoc can make bash write a temporary file), no output redirection, no file opened for writing.
- Order inside the process: A6 start snapshot, A1, A3, A2, A4, A5, A6 end. A1 and A2 order: the dispatch lists A2 before A3; the reader binds all identities first (A1), streams DIFFERENCES once (A3), then parses the INDEX bytes that A1 hashed (A2). No DIFFERENCES row is parsed before A1 holds.
- The DIFFERENCES rows and the INDEX files are parsed from the same bytes that were hashed in A1 (read once into memory, about 2.4 GB in all). Shards are hashed from the bytes that are then read.
- Exit codes, first match wins: 5 a change in the read folders or in the RECEIPT/DIFFERENCES digests; 2 stopped (identity, scope, alignment or shard digest); 3 integrity failure (unreachable flip, or stored Top-1 not the first maximum); 4 a recomputed flip metric differs from DIFFERENCES; 0 every row holds.

## 3 Rows

Every must-fail case below is a local stand-in case of the harness: a copy of the stand-in tree with one field changed, every digest that binds that field re-bound (except the check under test), and the reader file run unchanged. The pass cases are run twice: once on the stand-in (P0) and once on 142 (the counted run). Stand-ins never go to 142.

| Row | Property (dispatch section 1) | Check | Must pass | Must fail (one field) |
| --- | --- | --- | --- | --- |
| A1 | RECEIPT 000eee38…, DIFFERENCES 9aba6833…, formal INDEX 23f2999d…, certificate INDEX ebf1b7ef… equal the #2180 values before any row is parsed; the receipt fields name the same formal, certificate and differences digests; the bundle packing.py and packing_gate.py equal the PC copies; DIFFERENCES has the closeout size (1,470,211,802 B) | reader `run()` A1 block; event `A1_identities_verified_before_rows` precedes `A3_stream_started` | 142 run: event present, then the stream; P0 the same | A1a expected RECEIPT digest with one hex digit changed: stop "A1 identity differs: RECEIPT", no `A3_stream_started`. A1b receipt `formal_sha256` field changed (receipt digest re-bound): stop "A1 receipt fields name other digests", no stream. A1c bundle packing_gate.py one byte longer: stop "A1 identity differs: …packing_gate.py", no stream |
| A1d | The expected values come from the closeout JSON by script | builder: closeout digest must equal C02; fields must agree with each other (receipt fields = DIFFERENCES / certificate INDEX digests, COMPLETE ledger_sha256, actions = lines = 2,563,170, windows 2,915, status investigate, seed folder) and with the dispatch prefixes; PC copies must equal C24/C25; reader text ASCII without a single quote; script clean of the ssh142 deny list | `--check-only` on the real closeout prints BUILD_VALUES, rc 0; the writing run prints BUILD_WROTE with the script digest | closeout copy with one hex digit of the RECEIPT digest changed: BUILD_REFUSED "closeout JSON digest differs", rc 1 |
| A2 | Both COMPLETE name 2,915 windows and 2,563,170 actions and their own INDEX digest; both INDEX list 2,915 windows / 2,563,170 actions; the two window lists agree on `window_id, key, vehicle_day, slot_ids, candidate_ids, actions, input_sha256` in order (the identity set of `packing.py:61`); HEADER `model, cache_sha256, code_sha256, K, slots, store` equal (`packing.py:57`); roles formal / certificate; certificate HEADER and COMPLETE digests equal the closeout readings (5d15fd46…, 6a173402…) | reader A2 block; event `A2_scope_headers_window_lists` | 142 run and P0: event present with `window_lists_equal` true | A2a certificate HEADER `cache_sha256` changed (HEADER, INDEX, COMPLETE, RECEIPT re-bound): stop "A2 HEADER field differs: cache_sha256". A2b certificate COMPLETE `windows` +1: stop "A2 certificate COMPLETE scope differs". A2c one certificate INDEX window `vehicle_day` changed (re-bound): stop "A2 INDEX window lists differ at window position 1" |
| A3 | Every DIFFERENCES row read once; metrics finite and non-negative; `top1_flip` agrees with the two indices; count above 0.1 mm (strict), windows with a count each, maximum row or rows; rows, flips and maximum equal the receipt (2,563,170 / 4 / 0.14423200863072036) and the row count equals the closeout | reader A3 block; event `A3_counts` | 142 run: totals equal the receipt; P0: 4 crossings in 2 windows, unique maximum at line 105, 2 flips | A3 the maximum row's `max_xy_mm` ×1.25 in DIFFERENCES (RECEIPT `differences_sha256` re-bound): stop "A3 stream totals differ from the receipt" |
| A4 | Each above-line action (and each maximum row and flip) has one position in the formal INDEX window and one in the certificate INDEX window, found separately; the positions are equal and both INDEX input digests equal the DIFFERENCES input digest; listed with window, action, input digest, slot, candidate, max_xy, e, e6, both Top-1 | reader `locate()`; events `A4_above_line_action`, `A4_maximum_rows` | 142 run: one event per above-line action; P0: positions 10, 50, 51 (window 0) and 5 (window 2), lines 11, 51, 52, 105 | A4 one above-line DIFFERENCES row (line 11) with another `input_sha256` (re-bound): stop "A4 input digest differs at line 11" |
| A5 | For each flip: its row; registered reachability `formal_margin <= 2 * max_probability_difference` and the row's `flip_reachable`; stored Top-1 equals the first maximum of the stored probabilities in both ledgers; stored layout (count, 6, 60, 5) float32 / (count, 6) float32 / (count,) int16, finite, probabilities valid; e, e6, max_xy, both Top-1, flip, both margins, largest probability difference and reachability recomputed with the `compare_window` expressions on a one-row batch and exactly equal to DIFFERENCES; distance between the two selected modes in each ledger; overlap with above-line actions and windows. Each shard is hashed and checked against INDEX before its row is read; only the flipped rows are decoded | reader A5 block; events `A5_flipped_action`, `A5_summary` | 142 run: 4 events, no integrity failure, no mismatch; P0: 2 events (one a certificate tie, margin 0), mode separation about 100 m | A5a one flip row `flip_reachable` false (re-bound): exit 3, integrity "A5 reachability" at line 31. A5b certificate stored Top-1 of a flip set to 0 (shard, INDEX, COMPLETE, RECEIPT re-bound): exit 3, integrity "A5 first maximum". A5c one byte of a flip shard flipped, INDEX not re-bound: stop "A5 before row identity differs: formal shard …", that flip not read. A5d one flip row `e_mm` one ulp up (re-bound): exit 4, mismatch (98, e_mm) |
| A6 | `CUDA_VISIBLE_DEVICES` empty; the reader creates no file; every entry in the read folders (seed folder, formal, attempt, certificate ledger, compare, the two bundle folders) has the same size, mtime, ctime and inode at the end; RECEIPT and DIFFERENCES digests at the end equal those seen at the start | reader start/end; event `A6_nothing_changed`; static scan of the reader and of the generated script | 142 run: `holds` true, exit 0, scan CLEAN on the generated script; P0 the same | A6a `CUDA_VISIBLE_DEVICES=0`: stop "A6 CUDA_VISIBLE_DEVICES is not empty", nothing read. A6b snapshot comparison with one planted file / one mtime +1 µs: reported as added / changed; unchanged folders compare same. A6c a reader copy with one `write_text` call: scan FINDINGS, rc 1 |

## 4 Run order

1. Record this plan's digest (`records/PLAN_DIGEST_RECORD_S08_PART_A_r1.txt`).
2. Harness on the PC: `python -I -B records/test_s08_reader_standin_20261206_01.py <new scratch folder>`, output to `records/S08_READER_STANDIN_LOCAL_OUTPUT.txt`. Expected `STANDIN_RESULT PASS`.
3. Builder, writing run: `python -I -B records/build_s08_reader_script_20261206_01.py`, output to `records/S08_READER_BUILD_RAW.txt`.
4. Static scan of the reader and the generated script: `python -I -B records/scan_s08_reader_writes_20261206_01.py <reader> <script>`, output to `records/S08_READER_SCAN_OUTPUT.txt`. Expected CLEAN.
5. 142: `python cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --script records/investigate_s08_packing_20261206_01_142.sh --timeout 900`, output to `records/S08_PACKING_INVESTIGATION_20261206_01_RAW.txt`.
   - Timeout basis: 07's first reader hashed the inputs, scanned the stream and loaded both INDEX files in 61 s (#2157, 10:35:48–10:36:49), and its four-flip readback took 12 s (#2158). This reader does both plus one more DIFFERENCES hash at the end, on a machine with 8 nice-15 CPU shards running. 900 s is about 12 times 07's total.
   - Memory: about 2.4 GB of hashed bytes plus one parsed INDEX at a time; MemAvailable was 444 GB at #2193.
   - It runs while the CL807 seed-07 CPU shards run, as the dispatch allows (section 1, last paragraph). It uses no GPU.
6. The machine investigation JSON (`records/S08_PACKING_INVESTIGATION_20261206_01.json`, schema `cl788-packing-investigation-v1`) is built from the raw output by a formatting script written after the run. That script recomputes nothing on 142 data. Its digest goes into the report.

A row counts as passed only when its pass case holds on 142 and its must-fail cases fail as named in step 2.

## 5 Stops

- Dispatch section 4: an A1 or A2 identity differs; a flip is unreachable, or a stored Top-1 is not the first maximum (report without a recommendation); any write on 142 (exit 5, or a scan finding on the generated script).
- An A4 alignment failure, an A5 shard digest failure or an A5 metric mismatch on 142: stop and report with the raw output.
- My own tools (harness, builder, scan, formatter): a defect in them is fixed under a new file name and rerun; every version and output is kept and listed in the delivery. A case that does not match the reader or the code under test, or a wish to change a case or an expected value so that a test passes: stop and report.

## 6 Access in this round

- 142, read: `/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008` (formal, certificate_r7_a01/ledger, certificate_r7_a01/compare, the two folder listings), `/tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle` (the two code files and their folder listings), `/home/thsxw/cl464` (the python). Nothing written on 142.
- PC, write: new files in `T5\cl788_wayformer_ledger_stage_b\records\` and this plan; the ssh log. The harness writes stand-in trees only under its scratch folder.
- Not opened: labels, truth, scoring outputs, sealed payloads, checkpoints, and any prediction row other than the four flipped actions.
