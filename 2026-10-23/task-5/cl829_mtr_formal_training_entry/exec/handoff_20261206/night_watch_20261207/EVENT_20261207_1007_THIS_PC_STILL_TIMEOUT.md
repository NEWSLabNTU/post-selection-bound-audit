# This PC still cannot reach 241 while the user can (2026-12-07 10:06 +0800)

Follows EVENT_20261207_0824_STILL_UNREACHABLE.md (not changed). User 10:0x: "能连上，再查" (the user can connect to 241).

- 10:06:32 local state (read-only): rasdial lists only NEWSLAB442 connected (NEWSLAB215 no longer listed; it serves
  142 for another line and was not touched); route 10.4.42.0/24 on-link via 192.168.42.2.
- 10:06:40 one read-only poll #6225 (poll_s06_a0013.sh): ssh rc 255, "ssh: connect to host 10.4.42.241 port 22:
  Connection timed out".
- So 241 answers the user but not this PC through NEWSLAB442. Possible: a block on this PC's address at 241 or a
  firewall in between (repeated SSH from here), or a path difference. Not established; how the user connects was not
  asked yet.
- No further attempts from this PC. Asked the user for a read-only readback of seed 06 from their own connection.
- a0013 last observed by me at 03:55:08 (#6215); pointer still a0012.
