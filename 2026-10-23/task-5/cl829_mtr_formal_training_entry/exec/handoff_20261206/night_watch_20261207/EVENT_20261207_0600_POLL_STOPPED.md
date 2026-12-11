# Night poll stopped: 241 still unreachable (2026-12-07 06:00 +0800)

Follows EVENT_20261207_0457_SSH_TIMEOUT.md (not changed).

- Poll loop bf6eejwgg (poll_s06_a0013.sh, request sha 07f8d75a...) got no output twice: #6219 (05:29:16) and #6221
  (05:59:35), both ssh rc 255, stderr "ssh: connect to host 10.4.42.241 port 22: Connection timed out". The loop exited
  with judge code 20 (POLL_LOG.txt lines 9-10). #6220 is not one of my calls and was not opened.
- 06:00:20 local state (read-only): rasdial lists NEWSLAB215 and NEWSLAB442 connected; Get-VpnConnection shows both
  Connected; route 10.4.42.0/24 on-link via 192.168.42.2 (NEWSLAB442). So the VPN link has not dropped again; the
  timeout is beyond the local VPN (241 itself, the path behind the VPN gateway, or a firewall block). Cause not known.
- Timed-out SSH attempts since 04:26: #6216, #6217, #6218, #6219, #6221 (five, about 30 min apart after the one
  reconnect at 04:58:09).
- Decision: no further polls, no second reconnect (the link is up, so SESSION_AUTHORITY line 9 does not apply), per the
  user's standing instruction not to keep trying while the network is down (firewall risk). Polling resumes only when
  the user says the network is back or asks for it.
- a0013 (driver 3796517, child 3796522, GPU1, fr13) was last observed training at 03:55:08 (#6215). Its state since is
  unknown. Nothing was sent to 241 that could change it.
- Pointer exec\CURRENT_WOMD_241_NAS.json still names a0012; update to a0013 waits for the user's yes.
- When the network is back: one read-only poll (poll_s06_a0013.sh). If seed 06 stopped and completed epoch >= 31,
  resume as a0014 per RUNBOOK_A0014.md; if it stopped inside epoch 31, stop and ask (runbook step 2).
