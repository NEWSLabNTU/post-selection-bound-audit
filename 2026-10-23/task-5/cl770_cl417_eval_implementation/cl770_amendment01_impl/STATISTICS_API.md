# Statistics and terminal integration

The implementation is local under amendment01. Callers supply the frozen, verified D5 module. The statistics functions call its original daily_tables and band methods without altering their arithmetic.

support_statistics(systems, authority, roster, identity_fields, d5_module) accepts two or four ordered per-window mappings. Each row carries vehicle_day, recording, J, H and Hdel. authority binds every known window to the frozen recording and vehicle_day, with an optional block checked against roster. identity_fields binds each roster day to vehicle and date.

The returned metric entries contain first_original. Four systems also produce first_common, second_common and pooled. Each view has tables in X/Y/other order, coverage, window_ids, all six D5 contrast bands and jackknife. pooled keeps the common day set and averages the two pair differences within each day.

vehicle_jackknife returns se_mm, usable, reason, n, point, omission_mean_mm, omissions and the descriptive label. Every contributing vehicle has one omission row, including omissions that empty a block. A roster-only vehicle does not enter n.

terminal_statement(first_j_interval, appended, second_state, metric_interval=None, first_common_point=None, second_common_point=None, *, integrity_ok=True, gates_ready=True, metric="J", unavailable_reason=None) applies the confirmed ordered table. A process result has final=False and main_sentence=None. Waiting states are waiting_start, training and acceptance. Established unavailability uses state unavailable with its recorded unavailable_reason. Available second-pair input uses available. metric is J, H or Hdel. DELTA_MM is fixed in the module. Non-main contrasts have no direction endpoint in this API.

The terminal caller supplies verified gates and the validated first-J interval, append bit and second-pair disposition. The statistics caller independently checks all rows against authoritative identity, including two second-pair arms that share the same erroneous remapping.

First acceptance run finished with 142 saved expected/observed checks. Raw evidence is records/statistics_agent/test.stdout.txt and test.stderr.txt. The pre-run plan and source bindings are in records/statistics_agent/pre_run.json. Test cases use synthetic values exclusively.

The child read baseline d5.py and d5_reports.py, the exact amendment r5 M1–M4 and the confirmation record sections governing current interpretation. Parent owns the full dispatch/receipt and frozen-design reading closure. No child lookup or execution contacted a server or opened candidate data.
