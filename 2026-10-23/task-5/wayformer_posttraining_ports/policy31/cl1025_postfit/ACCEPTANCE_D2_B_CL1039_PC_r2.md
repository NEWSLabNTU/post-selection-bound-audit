# CL1039 PC B-segment acceptance plan (pre-run)

All rows use rehearse_d2_b_cl1039_r2.py, SHA-256 41597cea84b55762ef1c4d857dc526e2c36c075bfff970f0302db96ed9cc0b12. Governing properties: CL1039 section3 B-1鈥揃-8. No real labels, access journal, unlock or authority files are used or written.

| ID | Check and expected source | Pass case | Single-field failure case |
|---|---|---|---|
| B-1 | Registered A file hashes; byte comparison of scientific suffix excluding the moved reference parse | Six shared files unchanged, same reporter/aggregation/comparator and outputs | One non-entry statement differs |
| B-2 | Existing labels_r4 schema + CL1039 B-2 | Matching header/slice binding checked in memory; clean environment synthetic path | In-memory table SHA changed; separate environment-only case refuses before payload |
| B-3 | CL1039 B-3 | Fresh output and one boundary | Same invocation with already-existing output, no payload open |
| B-4 | CL1039 B-4 manifest | Bound inputs and module inventory | One action digest changed; separate unbound action root case |
| B-5 | d2_compare reference_points and CL1039 B-5 | 16 complete finite points and action rebuild before open | One point absent in otherwise digest-matching reference |
| B-6 | CL1039 B-6, CL1019 reservation precedent | Neutral local intent record exists before synthetic payload; no live journal writes | No negative ordered in dispatch; formal reservation review and taken branches not credited to PC fixture |
| B-7 | Frozen compare and F1 | Matching reference writes day table then F1; correct unknown-city name from bound folds | One reference point changed, comparator stops, no day table or F1 |
| B-8 | CL1039 B-8 | Static Linux launcher shows nice 19, CUDA empty, four thread variables; local Python witnesses CPU-only settings | No negative ordered in dispatch; actual nice level to verify during 241 CPU stage |
