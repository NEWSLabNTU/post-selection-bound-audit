# Final local execution coverage

Only traces tagged with the final production source SHA are accepted. Forced process exits may omit atexit traces. Missing lines are evidence limits, not proof that a line was never executed. No real-server, development-H5, real training PID or production filesystem claim is made.

## cl286_analysis.py

273 / 283 executable lines observed. SHA-256 `c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e`.

| Unobserved line | Function | Evidence limit |
|---:|---|---|
| 31 | score_draws | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 34 | score_draws | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 38 | score_draws | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 55 | aligned_mask | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 66 | reduce_draws | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 98 | DayBundle.__init__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 101 | DayBundle.__init__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 108 | DayBundle.replicate_means | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 230 | keyed | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 281 | incoming_winner_gains | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
## cl286_constructed.py

322 / 325 executable lines observed. SHA-256 `f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba`.

| Unobserved line | Function | Evidence limit |
|---:|---|---|
| 46 | load_module | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 377 | run_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 378 | run_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
## cl286_controller.py

457 / 521 executable lines observed. SHA-256 `ff8c2e55541717f688a362e5f8cd4549a02f5d5ba194ca65b1b0ebbec03e1a22`.

| Unobserved line | Function | Evidence limit |
|---:|---|---|
| 35 | exclusive_writer | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 36 | exclusive_writer | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 37 | exclusive_writer | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 38 | exclusive_writer | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 47 | last_number | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 64 | existing_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 81 | existing_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 96 | append_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 126 | durable_local_record | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 127 | durable_local_record | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 134 | durable_local_record | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 162 | recover_pending_append | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 209 | desktop_environment | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 223 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 224 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 225 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 226 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 227 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 228 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 229 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 230 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 231 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 232 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 234 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 235 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 244 | stream_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 245 | stream_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 246 | stream_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 275 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 279 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 282 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 287 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 290 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 293 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 308 | append_success | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 310 | append_success | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 328 | local_record | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 343 | short_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 344 | short_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 345 | short_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 401 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 404 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 408 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 412 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 417 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 421 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 425 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 433 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 438 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 458 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 461 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 463 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 471 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 480 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 504 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 518 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 530 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 536 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 541 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 543 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 547 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 563 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 564 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 585 | <module> | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
## cl286_preflight.py

543 / 619 executable lines observed. SHA-256 `f214214139d0720e9dd310efccf880a4a40f9d4e3f8f983e2fa1731b77fab951`.

| Unobserved line | Function | Evidence limit |
|---:|---|---|
| 29 | TruthForbidden.__init__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 30 | TruthForbidden.__init__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 38 | nearest | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 84 | desktop_checks | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 94 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 100 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 102 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 104 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 106 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 109 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 112 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 115 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 117 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 119 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 124 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 126 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 127 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 128 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 129 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 130 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 131 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 132 | validate_arrays | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 141 | decode_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 146 | decode_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 158 | decode_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 160 | decode_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 165 | decode_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 173 | decode_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 180 | decode_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 188 | decode_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 193 | decode_all | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 211 | synthetic_pair | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 268 | module_identity | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 274 | module_identity | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 280 | module_identity | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 329 | training_epoch_check | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 336 | training_epoch_check | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 340 | training_epoch_check | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 348 | training_epoch_check | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 357 | training_epoch_check | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 358 | training_epoch_check | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 359 | training_epoch_check | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 360 | training_epoch_check | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 377 | preflight_journal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 378 | preflight_journal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 379 | preflight_journal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 380 | preflight_journal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 392 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 397 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 402 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 404 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 423 | run_preflight.step | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 428 | run_preflight.step | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 442 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 443 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 444 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 452 | run_preflight.prepare | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 456 | run_preflight.prepare | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 484 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 485 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 490 | run_preflight | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 525 | rehearsal_roles.SyntheticTruth.__init__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 585 | rehearsal_worker | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 586 | rehearsal_worker | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 587 | rehearsal_worker | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 588 | rehearsal_worker | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 611 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 613 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 641 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 642 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 643 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 644 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 645 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 650 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 653 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 664 | rehearsal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
## cl286_roles.py

291 / 315 executable lines observed. SHA-256 `98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d`.

| Unobserved line | Function | Evidence limit |
|---:|---|---|
| 57 | Roles.roster | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 59 | Roles.roster | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 65 | Roles.prepare | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 73 | Roles.prepare.require | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 108 | Roles.prepare | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 132 | Roles.u32_support | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 134 | Roles.u32_support | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 176 | Roles.verify_seal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 181 | Roles.verify_seal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 183 | Roles.verify_seal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 186 | Roles.verify_seal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 191 | Roles.verify_seal | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 197 | Roles.search | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 206 | Roles.search | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 216 | Roles.search | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 223 | Roles.search | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 226 | Roles.search | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 252 | Roles.description_guard | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 260 | Roles.description_guard | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 264 | Roles.description_guard | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 269 | Roles.description_guard | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 288 | Roles.describe | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 297 | Roles.describe | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 345 | Roles.cross | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
## cl286_runtime.py

154 / 161 executable lines observed. SHA-256 `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f`.

| Unobserved line | Function | Evidence limit |
|---:|---|---|
| 70 | authenticated | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 76 | authenticated | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 79 | authenticated | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 84 | authenticated | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 88 | authenticated | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 95 | authenticated | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 113 | checked_spec | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
## cl286_truth.py

781 / 868 executable lines observed. SHA-256 `b0d3fe4d50a3c16e35ca8f94152e985f716dadd90b5a5e194c750a0135bb9235`.

| Unobserved line | Function | Evidence limit |
|---:|---|---|
| 86 | persist_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 92 | persist_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 108 | recover_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 113 | recover_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 116 | recover_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 133 | process_identity | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 134 | process_identity | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 162 | group_present | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 169 | group_present | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 170 | group_present | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 183 | transport_config | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 189 | run_directory | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 193 | run_directory | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 195 | run_directory | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 230 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 234 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 238 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 244 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 245 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 259 | starter_present | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 270 | no_role_attempt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 272 | no_role_attempt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 283 | continuation_eligible | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 291 | continuation_eligible | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 296 | continuation_eligible | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 308 | reconcile_accesses | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 322 | reconcile_accesses | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 353 | RunSession.__enter__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 355 | RunSession.__enter__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 359 | RunSession.__enter__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 379 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 380 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 381 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 382 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 383 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 384 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 391 | RunSession.__exit__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 404 | RunSession.__exit__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 425 | FileJournal.exchange | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 432 | FileJournal.exchange | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 438 | FileJournal.exchange | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 464 | validate_ack | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 466 | validate_ack | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 468 | validate_ack | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 470 | validate_ack | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 489 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 496 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 500 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 513 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 517 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 530 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 534 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 541 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 576 | search_summary | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 630 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 631 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 636 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 637 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 638 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 644 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 645 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 686 | interrupted_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 695 | interrupted_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 696 | interrupted_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 749 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 752 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 759 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 763 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 767 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 770 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 787 | cross_transaction | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 791 | cross_transaction | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 797 | cross_transaction | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 803 | cross_transaction | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 826 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 831 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 832 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 833 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 834 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 835 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 841 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 855 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 866 | run_truth_stage.run | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 872 | run_truth_stage.run | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 878 | run_truth_stage.run | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 887 | run_truth_stage.run | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 998 | <module> | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
