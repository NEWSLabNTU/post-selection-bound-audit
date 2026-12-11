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

495 / 562 executable lines observed. SHA-256 `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c`.

| Unobserved line | Function | Evidence limit |
|---:|---|---|
| 35 | exclusive_writer | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 36 | exclusive_writer | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 37 | exclusive_writer | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 38 | exclusive_writer | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 47 | last_number | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 64 | existing_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 81 | existing_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 92 | pending_directory | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 107 | append_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 130 | durable_local_record | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 140 | durable_local_record | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 141 | durable_local_record | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 148 | durable_local_record | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 176 | recover_pending_append | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 223 | desktop_environment | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 237 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 238 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 239 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 240 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 241 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 242 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 243 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 244 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 245 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 246 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 248 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 249 | stream_command.drain | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 258 | stream_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 259 | stream_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 260 | stream_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 289 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 293 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 296 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 301 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 304 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 307 | fetch_reports | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 322 | append_success | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 324 | append_success | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 367 | preflight_log_guard | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 377 | local_record | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 392 | short_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 393 | short_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 394 | short_command | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 450 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 453 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 457 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 461 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 466 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 470 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 474 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 482 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 487 | acknowledge_snapshot | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 507 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 510 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 512 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 520 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 529 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 559 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 573 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 585 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 591 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 596 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 598 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 602 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 618 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 619 | main | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 635 | <module> | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
## cl286_preflight.py

543 / 619 executable lines observed. SHA-256 `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae`.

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

810 / 898 executable lines observed. SHA-256 `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b`.

| Unobserved line | Function | Evidence limit |
|---:|---|---|
| 86 | persist_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 92 | persist_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 108 | recover_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 113 | recover_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 116 | recover_role_result | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 138 | process_identity | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 139 | process_identity | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 140 | process_identity | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 154 | process_metadata | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 164 | same_process | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 191 | group_present | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 196 | group_present | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 210 | transport_config | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 216 | run_directory | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 220 | run_directory | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 222 | run_directory | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 257 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 261 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 265 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 271 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 272 | reconcile_launch | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 288 | starter_present | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 291 | starter_present | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 302 | no_role_attempt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 304 | no_role_attempt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 315 | continuation_eligible | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 323 | continuation_eligible | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 328 | continuation_eligible | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 340 | reconcile_accesses | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 354 | reconcile_accesses | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 389 | RunSession.__enter__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 391 | RunSession.__enter__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 395 | RunSession.__enter__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 415 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 416 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 417 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 418 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 419 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 420 | RunSession.pulse | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 427 | RunSession.__exit__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 440 | RunSession.__exit__ | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 461 | FileJournal.exchange | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 468 | FileJournal.exchange | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 474 | FileJournal.exchange | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 500 | validate_ack | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 502 | validate_ack | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 504 | validate_ack | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 506 | validate_ack | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 525 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 532 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 536 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 549 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 553 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 566 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 570 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 577 | transport_operation | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 612 | search_summary | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 666 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 667 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 672 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 673 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 674 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 680 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 681 | run_role | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 722 | interrupted_receipt | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 785 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 788 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 795 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 799 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 803 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 806 | cross_output_verified | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 823 | cross_transaction | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 827 | cross_transaction | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 833 | cross_transaction | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 839 | cross_transaction | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 862 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 867 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 868 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 869 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 870 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 871 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 877 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 891 | run_truth_stage | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 902 | run_truth_stage.run | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 908 | run_truth_stage.run | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 914 | run_truth_stage.run | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 923 | run_truth_stage.run | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
| 1034 | <module> | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |
