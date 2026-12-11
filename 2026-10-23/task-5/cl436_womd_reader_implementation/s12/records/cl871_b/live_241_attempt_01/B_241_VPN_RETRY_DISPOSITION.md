# CL436 item B · VPN retry disposition

Tier 2 - Preserve both connection receipts and the released execution identity.

Action: none. This note adds the user-authorized retry observed after the VPN reconnection report. The first connection failure remains in the earlier disposition [C01].

1. Wrapper request #5556 ran from 13:40:32 to 13:40:48 Taipei time on 2026-12-04. The payload digest matches request #5555 and the saved launch payload. SSH returned 255 with a TCP port 22 connection timeout. Remote stdout contained zero bytes. No remote preflight, launch PID, seed progress, exit state, administrative receipt or count was observed [C01][C02][C03][C04][C05][C06][C07].
2. The local Windows route query using CIM returned an access error. A passive reading from `route.exe print -4` then found a matching on-link route for 10.4.42.0/24. This establishes a route-table entry. The reason that TCP connection did not complete remains unresolved. The route read sent no packets [C08][C09][N01].
3. The prior request and evidence were preserved. This turn sent one SSH request and performed two local route queries. There was no observed remote write, restart, output constant change, ledger count, rehearsal A or label access. The reviewer continuation for a diagnosed seed failure is inapplicable to this connection failure [C01][C02][C03][C04][C05][C06][C07][C08][N01].

The scope audit covers this turn's wrapper invocation, exact receipt reads, local route queries and new report files. The raw wrapper log is under `cl131_post_seed2_tools/phase_b/ssh_log/5556_10.4.42.241/`. Deletes, moves, prior-file overwrites and process signals were zero [C03][C04][C05][C06][C07][C08][N01].

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/B_241_LAUNCH_DISPOSITION.md | 9e1900ffbda60d8c3d8ca2dfece4f28e23030d6c94f5fb88151c56269230d473
C02 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/launch_241.sh | 5848062caeff3669b7e0bd90feb0f7f77fb8fc0d0886e6f903be55d1f560e71a
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5556_10.4.42.241/meta.json | 0e52660e7fceea0c87550fbf485041abc7fb8251efea8943dc46bc326ac9d42e
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5556_10.4.42.241/stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5556_10.4.42.241/stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C06 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/VPN_RETRY_INVOCATION.txt | 8534fa80e87aed3e84f395a5e0a2e23dea70452b0a10c03d5ced6dc16eaa2881
C07 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/VPN_RETRY_WRAPPER.txt | a9f386f0cfb1ca39fc346cc2cf6d7c6e4fdfa9544c7de4f7b090aee921be08f5
C08 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/VPN_RETRY_ROUTE_PRINT.json | d595fe992cd8e0e4a55b118dcb8e298875b278e44a35363574513c2df519652b
C09 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/local_ipv4_route.py | d5ab105498a88227676ba4c287abe21908c06ef073340d2b9724c26c1e8a5e98
N01 | nocode | Observed local audit and failure disposition.
```
