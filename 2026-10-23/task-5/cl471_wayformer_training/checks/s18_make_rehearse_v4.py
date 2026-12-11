"""CL555 ruling 2: rehearsals that load the new watcher/probe/alarm drafts, built by asserted replacements.  Expectations fixed here.
1. checks/s18_rehearse_chain_v4.py from checks/s18_rehearse_chain_v3.py: watcher v5.3 (probe v5.2) and alarm v3 in place of v5.2 and v2.1.
   Every item and expectation kept, except one that is predicted from alarm v3's code before any run: in mode third, round 4 also raises
   seed_finished (B4: 20261006's run is finished and round 3 had no runs).  Added: the new probe fields are in all four rounds (server_epoch
   rising, gpu_list, ecc_gpu0 recorded, state_mtime, log_last_epoch, a timing entry per run of the state, finished as the state says).
2. checks/s18_rehearse_counts_v3.py from checks/s15_rehearse_counts_v2.py: probe v5.2 through watcher v5.3, and start r3.  Expectations
   unchanged (probe v5.2 keeps every count of v5.1)."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent


def build(src, dst, pairs, diffname):
    text = (H / src).read_text(encoding='utf-8')
    before = text
    for a, b in pairs:
        assert text.count(a) == 1, (dst, a[:80], text.count(a))
        text = text.replace(a, b)
    assert '\r' not in text
    compile(text, dst, 'exec')
    with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    d = difflib.unified_diff(before.splitlines(), text.splitlines(), src, dst, lineterm='', n=0)
    with open(H / ('records/%s' % diffname), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(d) + '\n')
    print('GENERATED %s %s' % (hashlib.sha256(text.encode('utf-8')).hexdigest(), dst))


build('checks/s18_rehearse_chain_v3.py', 'checks/s18_rehearse_chain_v4.py', [
    ('"""CL555 r3 (built by checks/s18_make_rehearse_chain_v3.py from s16_rehearse_chain_v2.py; see that file for what was added): the chain',
     '"""CL555 r3 with watcher v5.3 / probe v5.2 / alarm v3 (chain v4, built by checks/s18_make_rehearse_v4.py from chain v3): the chain'),
    ('s18_rehearse_chain_v3.py MODE      MODE:', 's18_rehearse_chain_v4.py MODE      MODE:'),
    ('import watch_v5_2  # noqa: E402\n\nwatch_v5_2.COMMAND', 'import watch_v5_3  # noqa: E402\n\nwatch_v5_3.COMMAND'),
    ("    rc = watch_v5_2.main(['--log',", "    rc = watch_v5_3.main(['--log',"),
    ("'/pkg/checks/s13_watch_alarm_v2_1.py'", "'/pkg/checks/s18_watch_alarm_v3.py'"),
    ("    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption'}\nif MODE in ('launch', 'third'):",
     "    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption', 'seed_finished'}  # v4: alarm v3, B4\n"
     "if MODE in ('launch', 'third'):"),
    ("# ---- the alarm over the four real rounds, re-armed after each\n",
     "# ---- v4: the new probe fields, in every round the watcher wrote\n"
     "rows = [json.loads(x[6:]) for x in w.read('/out/watch.log').splitlines() if x.startswith('ROUND ')]\n"
     "datas = [r.get('data') or {} for r in rows]\n"
     "keys = ('server_epoch', 'gpu_list', 'ecc_gpu0', 'state_mtime', 'timing', 'log_last_epoch', 'finished')\n"
     "item('probe v5.2: the seven new fields in all four rounds', len(datas) == 4 and all(all(k in d for k in keys) for d in datas),\n"
     "     [sorted(k for k in keys if k not in d) for d in datas])\n"
     "ep = [d.get('server_epoch') for d in datas]\n"
     "item('probe v5.2: server_epoch rises round by round', all(isinstance(e, float) for e in ep) and ep == sorted(ep) and len(set(ep)) == 4, ep)\n"
     "last = datas[-1] if datas else {}\n"
     "item('probe v5.2: gpu_list is the stand-in nvidia-smi -L, ecc_gpu0 recorded (the stand-in answer is not the real form)',\n"
     "     last.get('gpu_list') == ['GPU 0: stand-in', 'GPU 1: stand-in'] and isinstance(last.get('ecc_gpu0'), str), (last.get('gpu_list'), str(last.get('ecc_gpu0'))[:120]))\n"
     "item('probe v5.2: state_mtime and log_last_epoch are times near server_epoch', all(isinstance(last.get(k), float) and 0 <= last['server_epoch'] - last[k] < 3600\n"
     "     for k in ('state_mtime', 'log_last_epoch')), {k: last.get(k) for k in ('server_epoch', 'state_mtime', 'log_last_epoch')})\n"
     "item('probe v5.2: a timing entry for every run of the state, none with a run directory (the stand-in entry stops before it)',\n"
     "     sorted(last.get('timing', {})) == sorted(s.get('runs', {})) and all(isinstance(v, dict) and v['dirs'] == 0 and v['mtime'] is None\n"
     "     for v in last.get('timing', {}).values()), last.get('timing'))\n"
     "item('probe v5.2: finished as the state says', last.get('finished') == sorted(r for r, i in s.get('runs', {}).items() if i.get('state') == 'finished'),\n"
     "     last.get('finished'))\n\n"
     "# ---- the alarm over the four real rounds, re-armed after each\n"),
], 's18_rehearse_chain_v3_v4.diff')

build('checks/s15_rehearse_counts_v2.py', 'checks/s18_rehearse_counts_v3.py', [
    ('"""CL536 section 2 item 4: what every', '"""CL555 (counts v3, built by checks/s18_make_rehearse_v4.py: probe v5.2 via watcher v5.3, start r3; expectations unchanged).\nCL536 section 2 item 4: what every'),
    ('import watch_v5_1  # noqa: E402\n\nwatch_v5_1.COMMAND', 'import watch_v5_3  # noqa: E402\n\nwatch_v5_3.COMMAND'),
    ("PROBE = (w.PKG / 'remote/watch_probe_v5_1.py').read_bytes()", "PROBE = (w.PKG / 'remote/watch_probe_v5_2.py').read_bytes()"),
    ('    d = watch_v5_1.reading(PROBE)', '    d = watch_v5_3.reading(PROBE)'),
    ("'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r2.sh'):", "'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r3.sh'):"),
], 's18_rehearse_counts_v2_v3.diff')
