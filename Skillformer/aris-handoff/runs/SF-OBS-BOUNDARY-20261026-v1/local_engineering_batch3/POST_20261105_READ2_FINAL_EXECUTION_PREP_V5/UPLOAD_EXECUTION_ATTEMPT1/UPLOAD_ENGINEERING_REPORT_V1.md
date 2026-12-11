# Read2 catalog upload engineering report V1

- Contract: `SF-OBS-BOUNDARY-20261026-v1`
- Entry: `k_read2_fv2u`
- Action: `upload`
- Final status: `FAILED_NO_RETRY`
- Occupancy window: `read2-final-20261105-hold` (still active; not released)

## Fixed bindings

- Request SHA: `88e66f719caad6476a522fa350698b56781019501316f50d397414c3de7e5566`
- Upload plan SHA: `aa317124077f87ca9d4ac9d1277ba557ee0783170e8b067ea50dd945c7729ecb`
- Review response SHA: `b25833636f796878089eb7a94bc7b8540d8ab0cd85bb83170e81c80a661f07be`
- Approval V2 SHA: `5752cc8f00e8972290623a7a723a968311799d45fa15aef366b7bf6b0321c609`

## Execution

The first sandbox-visible VPN check could not see the host VPN. A separate read-only host `rasdial` check returned `Connected to / NEWSLAB442`; it did not reconnect the VPN or contact the experiment server.

The exact reviewed runner command was started once with `require_escalated`.

- Local start: `2026-11-05T21:50:18.769842+08:00`
- Local finish: `2026-11-05T21:50:34.275049+08:00`
- Runner exit: `1`
- SSH exit: `255`
- stdout: `0 B`, SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- stderr: `64 B`, SHA `a7e3f963c6712096600c005e8e61ab8bf9f30a5d809ed574782a8f3687fcf2cd`
- Complete stderr: `ssh: connect to host 10.4.42.243 port 22: Connection timed out`
- Server start/finish time: unavailable; no valid remote envelope was returned.

Because SSH timed out before any authenticated server envelope or stdout was returned, this evidence does not prove that the remote script began or that any server file was written. It likewise cannot certify absence of a partial remote side effect. The action is therefore not upload PASS.

## Fail-closed result

The runner returned before evidence interpretation. The gate was then closed before any evidence was read. The fixed summary reports `FAILED_NO_RETRY`; local `record-result` recorded that status.

- Summary SHA: `1e4946e05790ab9cd2dc54cfb17845127097d473af06e755b14b3af34a280855`
- Close audit SHA: `5668662a200ef6bce77a79ce717d0365273b5a8339b398b116746ffa6b2f09b5`
- Record-result audit SHA: `7e5d9c3a0d666c146a7e213aca9ea3170be3ec1b2aaa5c35e65636a12aa2ced9`
- Final policy SHA: `55e6644a4fe5bda18a18478b3fb87f7739ec38189ca0335c24500b36e8f52058`
- Final entry status: `FAILED_NO_RETRY`
- Final policy: `execution_forbidden=true`; all authorization switches false.
- Retry: none.
- Cleanup: none.
- Read action: not initialized, not opened, not executed.

The hold remains active pending an explicit user decision. No automatic reconnect, retry, cleanup, K freeze, A4 start, GPU use, or training occurred.
