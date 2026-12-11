# K reader failure readback local test report V1

## Result

`PASS` on Windows Python 3.9 with `-I -B`; bash syntax check also passed. No server connection or real-policy write occurred.

The final test command exercised the real gate and real runner with a copy of the current real policy and replaced only `subprocess.Popen` at the SSH boundary. It covered:

- `running=false` positive flow: init, open, exact script stdin at Popen, payload validation, close, record-result PASS;
- `running=true` positive flow with a real fixed coexistence decision/reply pair;
- an extra payload line, which produced `FAILED_NO_RETRY` and remained fully locked after record-result;
- `running=false` with a non-null coexistence field, rejected;
- wrong source-summary SHA in init, rejected;
- source policy status changed from `FAILED_NO_RETRY` to `PASS`, rejected.

Final stdout says: `PASS: true/false exact gate+runner to Popen; malformed payload and three binding negatives fail closed`.

## Evidence

- test file SHA-256: `cef7be206d511d958b44e6d898d0e46e0e0a68f8a05e4685da9f24243e49298a`;
- stdout SHA-256: `d1de2f13e7b0e20c77f41555a62826a1a1ce92cdc41c40ae5a22b5e0f71f3a2a`;
- stderr SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty);
- exit-code file SHA-256: `13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354` (`0`).

## Preserved development failure

The first test invocation failed before init because the source summary SHA was transcribed as `2740e0d37693...`; the actual fixed file is `2740e0d37613...`. That failed stdout/stderr/exit evidence remains under `test-evidence/TEST_*_V1.txt`. The constant, request, init, and prior execution report were corrected before the final test. No server or real policy was touched by either invocation.
