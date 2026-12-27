# CL1044 PC B-segment replay acceptance plan (pre-run)

All rows use rehearse_d2_b_cl1044.py, SHA-256 e76e849df062251eaaf6ce55c475c8282625675ea76180bfaeaa2363e5521ed6; chain run_d2_b_chain_cl1044.py, SHA-256 483f58cbee2b65a88a74d4a609858ad3035d23c22ca6829b7dbe48c5db8caa08. Governing properties: CL1039 section3 B-1鈥揃-8. No real labels, access journal, unlock or authority files are used or written.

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
| R | CL1044 section 3; run same chain with synthetic CSV | Same stratum for the same vehicle-day; day and F1 succeed | Change city_stratum on one row of a repeated vehicle-day; diagnostic refusal occurs before creating either output, label-reader OPEN marker count zero |
