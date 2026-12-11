# Fresh Claude Opus 5.5 review request: fixed K reader failure evidence readback V1

## Required output

Return exactly the leading fields requested by the API review harness. A PASS requires `SCOPE_COMPLETE: yes` and zero blocking findings.

## Reviewer identity and scope

Act as a fresh, single-turn, cross-family read-only reviewer. Review only this bounded engineering readback. Do not redefine K, infer a scientific K result, authorize K freeze, or review unrelated research code.

## Blocking obligations

1. **Exact source-failure binding.** Confirm the new action is bound to `k_bracket_real_v1_read_reapply1`, its actual fixed local summary SHA `2740e0d37613...`, stdout SHA `c624c2b7...`, source policy status `FAILED_NO_RETRY`, and the same fixed remote root. Confirm init/open fail closed if these differ.
2. **Minimal server read.** Confirm the shell script can read only one hard-gate sample, complete `reader.stderr` within 1 MiB, `report.json` metadata by `stat` only, and start/finish time. It must not list directories, read report content, arrays, DB, map, B, targets, exclusions, or write/delete/rename server files.
3. **Payload integrity.** Confirm the runner requires exact line count/order, size and SHA binding, strict base64, the `CONTENT_NOT_READ` report marker, no extra lines/files, and writes only local evidence. Malformed payloads must not become PASS.
4. **Policy and one-shot behavior.** Confirm only the three named authorization switches can open, the source failed entry remains fixed, other K/read actions cannot be open, the action is one-shot, close precedes interpretation, record-result validates the local evidence, and all switches are false afterward.
5. **Approval and coexistence.** Confirm runtime approval binds request/runner/script/review SHA, active hold/VPN/awake/K-mutex facts, minimum 20-minute other-mainline quiet period, and generic coexistence evidence: running=false requires all five null; running=true validates the fixed decision plus reply file.
6. **Tests.** Inspect the test itself and its recorded output. Confirm real gate and runner code reach the Popen boundary with only Popen replaced for both running paths, and the negative cases meaningfully cover fail-closed behavior. Note the preserved initial SHA-transcription test failure and verify the final exact source SHA is correct.
7. **Standing authorization boundary.** Confirm the user authorization permits this exact fixed readback but does not itself freeze K, start A4/GPU/training, read report content, or authorize arbitrary files.

## Stop rule

Any missing evidence, executable authorization escape, extra server read/write, unbound source failure, incomplete policy closure, or test that does not reach the real boundary is blocking. Non-blocking observations must not be promoted to unrelated redesign requirements.
