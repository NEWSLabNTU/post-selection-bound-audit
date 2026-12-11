# 241 still unreachable after the user said the network is back (2026-12-07 08:21 to 08:24 +0800)

Follows EVENT_20261207_0600_POLL_STOPPED.md (not changed). User 08:2x: "网络通了，查06".

- 08:21:23 one read-only poll #6222 (poll_s06_a0013.sh): ssh rc 255, "ssh: connect to host 10.4.42.241 port 22:
  Connection timed out".
- 08:21:53 local state (read-only): NEWSLAB442 and NEWSLAB215 Connected; NEWSLAB442 address 192.168.42.2; route
  10.4.42.0/24 on-link via 192.168.42.2.
- 08:22:33 ICMP: 2 pings each to 10.4.42.241 and 10.4.42.139 (another host behind the same VPN), 100% loss on both.
  Whether ICMP normally answers on this path was not checked before, so this alone does not prove the tunnel is dead.
- 08:23 `rasdial NEWSLAB442 /disconnect` then `rasdial NEWSLAB442` (saved credentials, SESSION_AUTHORITY line 9;
  treated as a drop because the link showed Connected but no host on 10.4.42.0/24 answered). Reconnected at 08:23:12:
  user name and password verified by the VPN gateway, same address 192.168.42.2, route back. NEWSLAB215 untouched.
- 08:23:22 pings to .139 and .241 still 100% loss; 08:23:38 one poll #6223: same port-22 timeout.
- Reading: the VPN gateway answers and authenticates, but no host behind it answered (241, 139). The fault is behind
  the gateway (lab network or the servers), not on this PC. Not established.
- No further attempts. a0013 (driver 3796517, child 3796522, GPU1, fr13) last observed training at 03:55:08 (#6215);
  state since unknown. Nothing was sent to 241 that could change it. Pointer still a0012.
