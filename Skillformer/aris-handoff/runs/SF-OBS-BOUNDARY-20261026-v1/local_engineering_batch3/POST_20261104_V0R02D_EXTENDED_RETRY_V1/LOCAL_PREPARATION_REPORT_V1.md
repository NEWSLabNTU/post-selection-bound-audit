# V0R02D extended-window local preparation report V1

Status: `LOCAL_PREP_COMPLETE / STRICT_VALIDATION_PASS / NOT_AUTHORIZED`.

The user approved extending the retry window after V0R02B failed its only control-upload attempt at the unchanged I/O gates and V0R02C's original window expired. A new clock measurement was separately approved, executed once, accepted by the unchanged driver validator, recorded PASS and closed with all policy switches false. Its record SHA is `444e2530e08867d160a02a16c8c429222a82b28c7316ce4afcf831383da8b88f`, with offset -244 seconds and 1.078-second round trip.

V0R02D is a distinct local bundle and attempt. The preparer v2 and validator v2 each ran once. Validation returned `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED` with exit code 0.

Fixed identity:

- parent `2021.07.23.00.10.00_veh-47`;
- V0 ledger revision268 SHA `431b0baa2bb257174a253269b19c4439a49e670da089e5298ec4bfb334e1516f`;
- pre-run state `FAILED_PRESERVED`, with original v0b05 failure unchanged;
- v0r02b control-upload failure preserved separately and never entered the ledger;
- v0r02c never initialized or executed;
- new attempt `v0r02d-2021.07.23.00.10.00_veh-47`;
- plan SHA `94202ebe945b3e3464d77066d11d29eb13f84d8f882497574224ea56394dae56`;
- canonical retry sidecar SHA `c46ec4c0935bd61e4824bb69f8422e139d6835966093e53ec429a96401f3b4b1`;
- validation result SHA `40bd8debd758922de871082917058004fca8a0f5da0b4eafce50de84d8b6d2c6`;
- longest projected evidence path 234 characters, required `<240`;
- control script 21,803 bytes;
- exactly one empty `CUDA_VISIBLE_DEVICES=` token.

Times:

- true start deadline 22:30+08:00;
- cutoff 22:25+08:00;
- control expiry 23:15+08:00;
- conservative next-mainline action 00:00+08:00.

Resource gates and scientific request are unchanged. Other laboratory processes may keep I/O PSI over the fixed 10/5 hard limits; this is a disclosed fail-closed risk, not permission to raise the limits.

Blocking finding B1 from the preceding Opus review is supplied with byte-identical text mirrors of the original V0R02B stdout/stderr. No server connection, real-data read, numeric-array access, loader, GPU or extraction-policy initialization occurred during bundle preparation. Fresh incremental cross-family PASS and a separate final execution approval remain required.
