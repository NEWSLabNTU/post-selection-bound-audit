# 241 unreachable during the a0013 night poll (2026-12-07 04:26 to 04:58 +0800)

- Poll loop bjwnfyrg6 (poll_s06_a0013.sh) got no output twice: #6216 (04:26:39) and #6217 (04:56:59), both ssh rc 255,
  stderr "ssh: connect to host 10.4.42.241 port 22: Connection timed out". The loop exited with judge code 20.
- 04:57:47 local state: NEWSLAB442 (in front of 241) Disconnected, NEWSLAB215 (in front of 142) Connected.
- 04:58:09 one `rasdial NEWSLAB442` with saved credentials: connected (SESSION_AUTHORITY.json line 9 allows this
  reconnect when the VPN link actually drops; NEWSLAB215 untouched). Route check: 10.4.42.0/24 goes through NEWSLAB442.
- 04:58:21 one read-only poll #6218: still "Connection timed out" on port 22.
- No further reconnect or retry burst (one reconnect only; user's earlier caution against repeated attempts while the
  network is down). The 30-minute poll resumed as background task bf6eejwgg, first poll about 05:29.
- State of a0013 after the 03:55:08 readback (#6215) is unknown; nothing was sent to 241 that could change it.
