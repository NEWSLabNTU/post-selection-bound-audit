"""v5b of checks/s19_make_rehearse_v5.py, which was never run: two of its anchors were wrong (a no-op pair after the checker-refuses
block, and the launch block's expect_last anchored on "step(" where chain v4 has "if MODE == 'third':", checks/s18_rehearse_chain_v4.py:221-223);
its own count assertions would have stopped it before writing anything.  Same outputs, same expectations as v5's docstring:
1. checks/s19_rehearse_chain_v5.py from checks/s18_rehearse_chain_v4.py: start r4 and release r4; watcher v5.4 (probe v5.3, given the probe's
   SHA-256 as an operator would pass the approved one) and alarm v3.1.  Release r4 refuses a waiting line younger than 150 s, so the driver
   waits, in real time, until the daemon's own line is 155 s old before the release (no hand-written line).
   Expectations kept, except two predicted from alarm v3.1's code before any run (checks/s19_watch_alarm_v3_1.py:248-250):
     launch: round 4 also raises no_run_left (both seeds latched by the two-interruption rule, no restart pending, no seed finished);
     third:  round 4 also raises no_run_left (seed 20261006 finished, the third seed started, both others latched).
   Added: the four new probe fields (ecc_gpu1, restart_pending, third_started, alerted) in all four rounds; every round row carries the
   first 16 hex of the probe digest it sent.
2. checks/s19_rehearse_counts_v4.py from checks/s18_rehearse_counts_v3.py: probe v5.3 through watcher v5.4's reading(), start r4.
   Expectations unchanged."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent


def build(src, dst, pairs, diffname):
    text = (H / src).read_text(encoding='utf-8')
    before = text
    for a, b in pairs:
        assert text.count(a) == 1, (dst, a[:90], text.count(a))
        text = text.replace(a, b)
    assert '\r' not in text
    compile(text, dst, 'exec')
    with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    d = difflib.unified_diff(before.splitlines(), text.splitlines(), src, dst, lineterm='', n=0)
    with open(H / ('records/%s' % diffname), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(d) + '\n')
    print('GENERATED %s %s' % (hashlib.sha256(text.encode('utf-8')).hexdigest(), dst))


build('checks/s18_rehearse_chain_v4.py', 'checks/s19_rehearse_chain_v5.py', [
    ('"""CL555 r3 with watcher v5.3 / probe v5.2 / alarm v3 (chain v4, built by checks/s18_make_rehearse_v4.py from chain v3): the chain',
     '"""CL565 r4 with watcher v5.4 / probe v5.3 / alarm v3.1 (chain v5, built by checks/s19_make_rehearse_v5b.py from chain v4): the chain'),
    ('s18_rehearse_chain_v4.py MODE      MODE:', 's19_rehearse_chain_v5.py MODE      MODE:'),
    ('import json\n', 'import datetime\nimport hashlib\nimport json\n'),
    ('import watch_v5_3  # noqa: E402\n\nwatch_v5_3.COMMAND', 'import watch_v5_4  # noqa: E402\n\nwatch_v5_4.COMMAND'),
    ("    rc = watch_v5_3.main(['--log', '/out/watch.log', '--pid-file', '/out/watcher_%d.pid' % n, '--once'])",
     "    rc = watch_v5_4.main(['--log', '/out/watch.log', '--pid-file', '/out/watcher_%d.pid' % n, '--once', '--probe-sha256', PROBE_SHA])"),
    ("'/pkg/checks/s18_watch_alarm_v3.py'", "'/pkg/checks/s19_watch_alarm_v3_1.py'"),
    ("step('remote/start_v3_2_r3.sh', 0, 'STARTED_V32')\n", "step('remote/start_v3_2_r4.sh', 0, 'STARTED_V32')\n"),
    ("step('remote/release_hold_r3.sh', 0, 'RELEASED')",
     "end_age = time.time() + 420\n"
     "while time.time() < end_age and line_age() < 155:\n"
     "    time.sleep(1)\n"
     "item('r4: the daemon\\'s own waiting line is 155 s old before the release', line_age() >= 155, round(line_age(), 1))\n"
     "step('remote/release_hold_r4.sh', 0, 'RELEASED')"),
    ("def names(path):\n",
     "PROBE_SHA = hashlib.sha256((w.PKG / 'remote/watch_probe_v5_3.py').read_bytes()).hexdigest()\n\n\n"
     "def line_age():\n"
     "    lines = [x for x in w.read(w.NEWLOG).splitlines() if x.strip()]\n"
     "    try:\n"
     "        return time.time() - datetime.datetime.strptime(lines[-1].split(' ', 1)[0], '%Y-%m-%dT%H:%M:%S%z').timestamp()\n"
     "    except (IndexError, ValueError):\n"
     "        return -1.0\n\n\n"
     "def names(path):\n"),
    ("    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption'}\n\nif MODE == 'third':",
     "    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption', 'no_run_left'}  # v5: alarm v3.1 :248-250\n\nif MODE == 'third':"),
    ("    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption', 'seed_finished'}  # v4: alarm v3, B4\n",
     "    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption', 'seed_finished', 'no_run_left'}  # v5: alarm v3.1\n"),
    ("# ---- the alarm over the four real rounds, re-armed after each\n",
     "keys5 = ('ecc_gpu1', 'restart_pending', 'third_started', 'alerted')\n"
     "item('probe v5.3: the four new fields in all four rounds', len(datas) == 4 and all(all(k in d for k in keys5) for d in datas),\n"
     "     [sorted(k for k in keys5 if k not in d) for d in datas])\n"
     "item('watcher v5.4: every round row carries the first 16 hex of the probe digest it sent', len(rows) == 4\n"
     "     and all(r.get('probe_sha256_16') == PROBE_SHA[:16] for r in rows), [r.get('probe_sha256_16') for r in rows])\n\n"
     "# ---- the alarm over the four real rounds, re-armed after each\n"),
], 's19_rehearse_chain_v4_v5.diff')

build('checks/s18_rehearse_counts_v3.py', 'checks/s19_rehearse_counts_v4.py', [
    ('"""CL555 (counts v3, built by checks/s18_make_rehearse_v4.py: probe v5.2 via watcher v5.3, start r3; expectations unchanged).',
     '"""CL565 (counts v4, built by checks/s19_make_rehearse_v5b.py: probe v5.3 via watcher v5.4, start r4; expectations unchanged).'),
    ('import watch_v5_3  # noqa: E402\n\nwatch_v5_3.COMMAND', 'import watch_v5_4  # noqa: E402\n\nwatch_v5_4.COMMAND'),
    ("PROBE = (w.PKG / 'remote/watch_probe_v5_2.py').read_bytes()", "PROBE = (w.PKG / 'remote/watch_probe_v5_3.py').read_bytes()"),
    ('    d = watch_v5_3.reading(PROBE)', '    d = watch_v5_4.reading(PROBE)'),
    ("'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r3.sh'):", "'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r4.sh'):"),
], 's19_rehearse_counts_v3_v4.diff')
