# Extended-window clock preparation report V1

Status: `LOCAL_PREPARED / NOT_INITIALIZED / NOT_AUTHORIZED`.

The accepted extended-window proposal requires a new clock measurement before any replacement retry bundle is generated. The historical V0R02C bundle and its 18:25 cutoff are expired and must not be executed.

Prepared reusable clock instance:

- entry: `scaleout_clock_remeasure_v0r02d`;
- record root: `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/CLOCK_GENERIC_V1/scaleout_clock_remeasure_v0r02d`;
- init JSON: `CLOCK_POLICY_INIT_V1.json`, SHA-256 `59684cb6251eeadc32c71cccd8b3e961aa9c1ca095edeaf659231bb66aecd60f`;
- not-authorized approval template: `CLOCK_APPROVAL_TEMPLATE_NOT_AUTHORIZED_V1.json`, SHA-256 `35d8aa77f945c585ad5090b39fbbabe4293fae57655b101d9f1e4c03ff50acc9`;
- fixed request V4: `REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V4_DRAFT.md`, SHA-256 `e122ee072afc9ca4f80b59a70690647756462289678e2baf5fdae945446aefe0`;
- gate v7 SHA-256 `57d838a058f8da9c1601be32721778433779ae7f7b595acd2e54e856451ebee7`;
- runner v8 SHA-256 `38c2c671e3b41dfab2fed7f470a9422dd46ff1cea993cc72b3346c7ea894c93a`;
- clock tool v2 SHA-256 `c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286`;
- driver formula source SHA-256 `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`;
- prior cross-family clock-chain PASS response SHA-256 `3625ab250bbfe4a1d07b1ab4bad3a4954b4e77bd166d9164cf0fcd2cd7a74123`.

The fixed runner command, if separately approved, is:

`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v8.py scaleout_clock_remeasure_v0r02d D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\CLOCK_GENERIC_V1\scaleout_clock_remeasure_v0r02d clock-measure`

The remote action is only `/usr/bin/date -u +%s.%N`. It reads no data and uses no GPU. A future approval must still provide current VPN/awake/hold/other-mainline facts. With `other_mainline_server_action_running_user_confirmed=false`, all five coexistence fields remain JSON null.

After a PASS clock measurement, the replacement retry bundle will use:

- true start deadline `2026-11-04T22:30:00+08:00`;
- driver cutoff `2026-11-04T22:25:00+08:00`;
- policy expiry `2026-11-04T23:15:00+08:00`;
- conservative next-mainline action `2026-11-05T00:00:00+08:00`;
- unchanged 1,800-second gate wait and all unchanged load, memory and I/O thresholds.

Real execution policy SHA-256 at preparation time was `02a1600257f894c1e8f1bf250329177a9704ba8e0f6cc4dfb41dbfbd877804da`; this preparation did not modify it and did not connect to the server.
