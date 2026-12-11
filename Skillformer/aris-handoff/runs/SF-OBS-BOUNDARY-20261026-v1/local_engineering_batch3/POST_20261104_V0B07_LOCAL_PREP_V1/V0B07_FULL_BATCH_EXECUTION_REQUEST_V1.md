# v0b07 V0 execution request v1 (unapproved)

Status: `LOCAL_PREPARED / VALIDATORS_PASS / PENDING_FRESH_CODEX_LIMITED_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`.

## Fixed bindings

- batch / role / future entry: `v0b07` / `V0` / `scaleout_batch_v0b07`
- ledger revision 240 SHA: `91ff19d236346e9bd68af34df22c74fa9010f93acdf9df568467296b2df2dc3e`
- batch_sources v5 SHA: `716fcbc719fb59d980e0eb08b0f6caaaa17b45fd7aec17f1c31b35825f30b6ca`
- clock wk1103b SHA: `31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`; valid until about `2026-11-04T19:14:41+08:00`
- preparer v6 / verifier v3 / static v3: `12c36442884616a87515e43065f4de195d7fb0eb78f8dfe9bfc7c7779489d1be` / `fb34a42ed1acda6bd04a948dd2c1355be0a2b2332acd5cef278b64eb9150c8f3` / `c9cd2819c3652100ce94ecdbe795a835396f62a1822b1fd5107c43ebcd119057`
- gate v10 / runner v5 / driver v14 / worker v14: `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `a5ea0feb08d777d238444cae920f343eee6741ddaa652d9d797b957fe72e1576` / `9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8` / `37c3bef5e2554ee08c56b0c4b31ee6a578d6f5fbd7b1ede207f22a06929bf911`
- validator v5: `78076c4ec391a27338eb5e53821c723f2bc5031a02f8161d93946438328eda07`
- remote tools: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2`
- plan / script / manifest: `638da90595ae4800c8dffd483a5ce2cd363dc2f9141d4cc3b662efa96b346976` / `3bb3ca1d4a85b638d4478c19ece373e858f9085138fc08d6ba04e5b86981ead3` / `ad9fbd3eee5d4784d52451469ebd0c1ee42825933113d01c694eb3584a9d7c79`
- script bytes: `259167` < 1 MiB; all 13 remaining ordinary NOT_STARTED parents fit.

## Parents

1. `2021.10.04.18.25.22_veh-28`
2. `2021.10.04.19.10.20_veh-28`
3. `2021.10.05.13.12.43_veh-28`
4. `2021.10.05.13.49.59_veh-28`
5. `2021.10.05.17.48.44_veh-28`
6. `2021.10.05.18.36.26_veh-28`
7. `2021.10.05.19.11.47_veh-28`
8. `2021.10.13.14.40.14_veh-28`
9. `2021.10.13.17.10.30_veh-28`
10. `2021.10.13.17.44.34_veh-28`
11. `2021.10.13.18.27.19_veh-28`
12. `2021.10.13.19.04.40_veh-28`
13. `2021.10.13.19.37.51_veh-28`

## Time and coexistence

- user confirmed WK ended at `2026-11-04 05:00` and no other-mainline server action today.
- use `other_mainline_server_action_running_user_confirmed=false`; all five coexistence fields must be `null`.
- conservative earliest next-mainline boundary: `2026-11-05T00:00:00+08:00`.
- start deadline `2026-11-04T17:00:00+08:00`; cutoff `2026-11-04T16:55:00+08:00`; policy expiry `2026-11-04T17:45:00+08:00`; local clock basis.
- before each future action, confirm the fixed clock record remains under 24 hours old.

## Execution and stop rules

A future approval must bind `control-upload -> engineering acceptance and record-result PASS -> batch-extract`. Each action is single-use; no retry, cleanup, automatic reconnect, or threshold relaxation. VPN, occupancy hold, quiet window, and awake state require explicit user confirmation at approval. CPU only; do not read B, use GPU, or write another mainline's paths.

Every started parent must pass receipt v6 and validator v5. A suffix not started by cutoff remains NOT_STARTED; a failed parent becomes FAILED_PRESERVED and stops the batch. Record result and confirm full lock before hold release.

Fixed commands (not authorized now):

`python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v5.py v0b07 control-upload`

`python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v5.py v0b07 batch-extract`
