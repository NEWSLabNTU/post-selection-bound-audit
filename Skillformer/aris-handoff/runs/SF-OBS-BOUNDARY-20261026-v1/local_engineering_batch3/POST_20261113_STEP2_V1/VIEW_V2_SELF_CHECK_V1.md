# u_extension_view_v2: self-check V1 (2026-11-16, Taipei)

中文摘要：
- 按第 2d 包延续事项第 1 项（代码复审 ATTEMPT33 的 NB4、NB5）做了 u_extension_view_v2，要在第一次真实 bind 之前完成复审。
  - 由生成脚本 derive_view_v2.py 对冻结的 v1（6f2c0b3c…）做断言替换得到，只改了三处：
    - bind 现在也核对检查记录里的修订摘录 SHA，必须等于已确认的 v6.2 V2 常量；
    - 检查记录和绑定记录的格式名改为 v2；
    - 文件头说明。
  - 检查记录的每个字段，现在要么重新推导后比较，要么按 SHA 钉住。
- 241 测试 t241v2a（探测 s241p_v2_t1 为 CLEAR）全部通过：p2dview2 3 项、p2dview 5 项（v1 原样复跑）。
  - 真实 build_u_inputs_v1t 一路接到 view、冻结的 compute_u_v4 和 bind：k2 完成得到 U=19,200 并完成绑定；k2 超时得到已绑定的 STOPPED_REPORT，没有 U。
  - 元数据篡改：v1 接受改过的修订摘录字段；v2 拒绝它，其他字段被改也都拒绝。
- 第 2d 包冻结的文件都没有改动。

## 1. Change (derive_view_v2.py, exact asserted replacements on frozen v1)
| place | v1 | v2 |
|---|---|---|
| bind, after the reproduction check | `amendment_excerpt_sha256` carried into the binding's check SHA without comparison | `require(check["amendment_excerpt_sha256"] == sch.V62_EXCERPT_SHA256, ...)` |
| CHECK_SCHEMA / BINDING_SCHEMA | `..._check_v1` / `..._binding_v1` | `..._check_v2` / `..._binding_v2` |
| docstring | — | v2 header; predecessor text kept |

Each field of the check record, as bind uses it after v2:
- **schema:** checked;
- **bundle:** pinned, then used to re-derive;
- **ledger_root and entries_root:** used to re-derive;
- **ledger_histories_sha256, view, removed, extension_record_sha256:** compared with the re-derivation;
- **amendment_excerpt_sha256:** compared with the constant (new in v2).

Noted, not changed: the check names its ledger_root and entries_root paths. A byte-identical copy of the ledger at another path would re-derive the same view. The real run uses the authoritative POST_20261113_STEP2_V1/LEDGER_S2 and ENTRIES_S2, and those paths go into the user-facing U package.

## 2. Tests (t241v2a, SERVER_TESTS_t241v2a.log)
### Producer regression (NB4)
P2D/test_p2d_view_v2.py builds World2: a new attempt_ledger_v1t ledger on the real plan ce286e9e, with write-once entries in the step2_entries_v1 formats.
- **Original attempt:** ucal_out_1001's original attempt is replayed byte-equal to the real one (asserted), and its entries are the real r1/e1 copies with the failure record.
- **Later attempts:** each gets a stage-1 entry (summary and completion receipt) and an evidence entry (summary and returned files), holding test_artifacts8_v1.Run outputs bound to that attempt id and request. Their summary SHAs are recorded in the ledger.
- **Preparation:** a preparation folder holds the real plan bytes and the requests by SHA.

The real build_u_inputs_v1t builds the bundle from these. The test asserts:
- the histories equal the ledger's;
- the rulings carry the extension record;
- all 6 rows give evidence.

The bundle then goes through view v2 → frozen compute_u_v4 (H arm, excerpt pin and preregistration source patched as in computeu4 and p2dview) → bind v2:
- k2 complete gives U_SELECTED_H 19,200, with v2 check and binding schemas;
- k2 timeout gives STOP_REPORT TIME_LIMIT, bound STOPPED_REPORT, U null.

### Metadata (NB5)
- v1 view + v1 bind accept a check whose amendment field was altered to another SHA. This demonstrates the gap.
- v2 refuses each altered field, writing no binding file:
  - amendment SHA ("names another amendment text");
  - extension record SHA, ledger histories SHA and removed attempt ("no longer reproduce");
  - the v1 schema name ("check record differs");
  - a view pin ("differs from its pin").
- The genuine v2 check still binds.

### Regression
p2dview (v1 suite, unchanged) 5/5.

## 3. Not covered here
The real H arm: in the real bind it runs unpatched and regenerates the handoff from the live ledger and policy. These tests cover the interface and decision logic, as before.

## 4. Real run after review (local; no server action)
1. `build_u_inputs_v1t.py CAL_B1/bindings/PREP,CAL_B2/bindings/PREP LEDGER_S2 ENTRIES_S2 <rulings with the extension> <out>`
2. `u_extension_view_v2.py view <INPUTS> LEDGER_S2 ENTRIES_S2 <view>`
3. A fresh handoff snapshot from the live policy (amended_state_v1), then `compute_u_v4.py compute <snapshot> <view>/INPUTS.json <output> <report>`.
4. `u_extension_view_v2.py bind ...`
5. The U package for the user: the full ledger history, the original timeout and the exception, the view check, the binding, the output and report, and the v6.2 disclosures.
