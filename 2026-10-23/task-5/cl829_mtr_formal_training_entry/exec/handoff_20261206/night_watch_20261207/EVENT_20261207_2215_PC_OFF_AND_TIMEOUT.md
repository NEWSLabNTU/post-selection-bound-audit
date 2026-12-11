# PC was shut down; 07 poll gap; 241 unreachable again (record, 2026-12-07 22:1x)

- The user shut the PC down at about 21:4x to go home ("刚才我关机回公寓了，错过了轮询"). The 07 poll loop bhg1lmtwi and
  the wait task ended with the session (exit 4); last poll in POLL_LOG is poll 1/120 at 21:20:10 (#6331, training,
  epoch 1 batch 286, step 71). Last call to 241 before the shutdown: #6337 at 21:39 (ps check).
- 22:15:35 after restart: rasdial shows NEWSLAB442 and NEWSLAB215 connected; route to 10.4.42.0/24 via NEWSLAB442
  (local address 192.168.42.2).
- #6338, 22:15:41–22:15:56, poll_s07_a0001.sh: rc 255 "ssh: connect to host 10.4.42.241 port 22: Connection timed out"
  (same as #6324/#6328 at 20:37/21:07).
- Per the user's rule (no repeated attempts while the network is down; reconnect only if the link drops): no retry, no
  reconnect. 07's state since 21:39 is unknown. Next: one read-only poll when the user says the network works, then the
  loop, the epoch-1 readback (read_s07_first_epoch_r2.sh) and the advance rehearsal.
