# V0 preserved-failure retry tooling — local fix V2

Status: `LOCAL_TEST_PASS; CLAUDE_REVIEW_REQUIRED; NOT_EXECUTABLE`

Scope is local metadata and synthetic/copy-only testing. No server connection,
real data/array read, GPU use, real policy update, batch init, retry execution,
cleanup, or contract/preregistration change occurred.

## Review findings closed by this candidate

1. The runner now pins the actual reviewed runner-v5 SHA
   `a5ea0feb08d777d238444cae920f343eee6741ddaa652d9d797b957fe72e1576`.
2. The exact canonical retry-approval sidecar SHA is added to the init record,
   retained in the policy entry by gate v11, checked by runner v7 and checked
   again by driver v16 before each policy validation.  Driver v16 keeps the
   validated retry pin for the complete `run_batch` call and clears it in a
   `finally` block.
3. Validator v2 reports the real pre-run ledger state as
   `FAILED_PRESERVED`, labels the structural validation-only state as
   `NOT_STARTED`, and identifies driver v16 and preparer v2.
4. The local test uses the latest copied V0 ledger revision 266.  It exercises
   real preparer v2, validator v2, gate v11, runner v7 and driver v16.  Only
   the final worker SSH `subprocess.Popen` is replaced.  A wrong external
   approval SHA writes no validator result; a wrong policy pin reaches no
   Popen; the correct pin reaches exactly one Popen.

## Test result

- Interpreter: `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
- Invocation: `python.exe -I -B test_v0_retry_chain_v2.py`
- Exit code: `0`
- Final result: `PASS`
- Parent: `2021.07.22.17.54.22_veh-17`
- Retry approval SHA: `cd6622e0ce8833ba822604295e289de5bb41a8e7733f23b4cce98c2368b00cfa`
- Real policy before/after SHA: `66e30d76b371ffc5722dff6edb21e879d085d9e824180c76e7ce1a804ba0dec7`

Failed local test attempts 1–6 are preserved.  They exposed, in order, an
incorrect validation-spec input, an evidence-path ceiling issue, an output
root outside the approved local work root, a missing runner helper, and the
need for the retry pin to remain active through per-parent policy checks.

## Candidate SHA-256

- gate v11: `d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f`
- driver v16: `4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b`
- runner v7: `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`
- preparer v2: `00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee`
- validator v2: `1b03e82ed8598b8a7bd8fbb9b820e3d944ace363c7f1bffd55909b16ba3475ab`
- test: `a940e3c012e33bdfaf58fb6c9723f24813709bda315a1b2ceb06009b738f1f76`
- result: `d42c910cd6515794496175e624c1e8b320ad1d559ee6502fab6933542346c2a1`

Neither failed V0 parent is scheduled or authorized by this package.  A real
retry still needs Claude cross-family PASS, a fixed user approval record, a
new reviewed bundle/request, real policy initialization, and a separate user
approval for every server action.
