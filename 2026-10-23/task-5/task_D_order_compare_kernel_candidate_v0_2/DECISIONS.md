# v0_2 bounded correction decision

Source: parent delegation after GPU readback, 2026-10-26; original v0_1 remains preserved. User had approved local preparation of the V1–V8 / comparison candidate (Sentinel_e6970efd811081919964f2fc960708b9). No server execution is authorized by this document.

V8: no reverse ACK. PID1 stable-reads after controlled-task reaping, completes bounded sender writes and exits. The local receiver accepts only actual byte lengths, SHA and complete final frame. Truncated/lost transfer fails; this does not claim tmpfs stays alive until the local receiver accepts. No lifecycle or wire-protocol change.

Short frames: use BufferedReader.read1 rather than a fill-oriented read. Official reference: https://docs.python.org/3/library/io.html#io.BufferedIOBase.read1 . The local fixture sends a short ready frame, flushes and keeps the pipe open for two seconds. Actual _transport must observe it while Popen.poll is None and before the final frame; this tests the real reader, not a synthetic ready flag.

V2: add mkdir, separately executed Python, and /bin/sh redirection. Only private tmpfs fixtures; legitimate same-filesystem sources and unrestricted controls precede the nested restriction. Each denied Python operation needs EACCES and unchanged path contents; the shell exposes no errno, so its evidence uses nonzero exit, C-locale Permission denied, unchanged contents, and successful control/allowed writes. This does not claim every shared host path was attempted.

V7a: keep the existing self SIGKILL, add an immediately preceding marker and require readiness/marker identity and order plus direct Popen exit -9. The previously captured V0 terminal frame reports `unshare from util-linux 2.37.2`. Versioned upstream source https://github.com/util-linux/util-linux/blob/v2.37.2/sys-utils/unshare.c (lines579–588) waits for its child and re-signals itself when that child was signalled. With no intervening shell, Python observes -9, not 137. This source describes the expected convention; it is not a hash proof of the deployed binary. A different/unknown status is rejected, not normalized. Read scope memory.events before/after the existing stimulus and reject OOM changes; this prevents OOM status from being accepted as the intended stimulus. No added pressure case. Arbitrary outside signals cannot be absolutely attributed by these observations.

V7b: terminal scope query must exit0 and return the complete four-property set. inactive/dead plus not-found/empty cgroup or loaded/empty-or-exact-unit cgroup is accepted; failed query, missing/duplicate/mismatched fields is rejected. Same parser also validates normal-case terminal observations.

All comparison sources, exact comparator, 151 identities, two configs, scalar starting_frame handling, resource limits, scope names, normal reaping mechanism and separate BLOCKED real entry are retained. Exact deployed Lightning/Trainer consumer sources remain missing. No new framework or server operation.
