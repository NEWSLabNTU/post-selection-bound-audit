"""On the PC, R-2 on the real material: check_pc.py PACKAGES_DIR RECORD_DIR(new)
The re-arm step's commands, digests and paths against the scripts that were run on 241 (segment 1, hand-over) and against what the released tool writes (later chain)."""
import json
import re
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(H / 'code/cl1055'))
import make_rearm as G  # noqa: E402
M, pk, rec = G.M, Path(sys.argv[1]), Path(sys.argv[2])
rec.mkdir(parents=True)
ok = []


def check(name, good, note=''):
    ok.append(bool(good))
    print('CHECK %-44s %s %s' % (name, 'PASS' if good else 'FAIL', note))


def started(text):
    return re.findall(r'^tmux new-session -d -s (\S+) "(.*)"$', text, re.M)


one, led = (json.loads((pk / t / 'STEP_REARM.json').read_bytes()) for t in ('segment_1', 'ledger'))
old = (H / 'release_seg1x_T22928/switch_241.sh').read_text(encoding='utf-8')
cfg = (H / 'release_seg1x_T22928/WAITER_CONFIG_S06_X.json').read_bytes()
want = [(a, b.replace('$C/', M.SITE['code_1'] + '/')) for a, b in started(old)]
mine = [(one['session'], one['command'].replace('CONFIG_SHA256', M.sha(cfg)))]
check('segment_1_command_as_run', mine == want and len(want) == 1)
hand = started((H / 'release_handover_s06_x/deploy_and_start_handover_241.sh').read_text(encoding='utf-8'))
check('hand_over_command_as_run', [(one['handover']['session'], one['handover']['command'])] == hand and len(hand) == 1)
w, rel = json.loads(cfg), json.loads((H / 'release_seg1x_T22928/RELEASE_P7_S06_X.json').read_bytes())
check('segment_1_paths', (one['chain'], one['release'], one['output'], one['gpu_uuid'], one['nvidia_smi']) == (w['work'], w['release'], rel['segments'][0]['output'], w['gpu_uuid'], w['nvidia_smi']))
check('segment_1_code', one['code_manifest_sha256'] == rel['code_manifest_sha256'])
(rec / 'site.json').write_text(json.dumps(dict(code=str(H / 'code/p7g'), allocator=M.SITE['allocator'])))
subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(H / 'code/handover/make_p7g_release.py'), str(rec / 'later'), '06', str(H / 'p6_s06/MANIFEST.json'), '1' * 64, '2' * 64, '22944',
                M.SITE['fit_exit'], str(rec / 'site.json')], check=True, stdout=subprocess.DEVNULL)
text, w = (rec / 'later/arm_and_place_241.sh').read_text(encoding='utf-8'), json.loads((rec / 'later/WAITER_CONFIG.json').read_bytes())
rel = json.loads((rec / 'later/RELEASE_P7_S06_LATER.json').read_bytes())
got = [(a, b.replace(str(H / 'code/p7g'), M.SITE['code_2'])) for a, b in started(text)]
mine = [(led['session'], led['command'].replace('CONFIG_SHA256', M.sha((rec / 'later/WAITER_CONFIG.json').read_bytes())))]
check('ledger_command_as_the_tool_writes_it', got == mine and len(got) == 1, '' if got == mine else str((got, mine)))
check('ledger_paths', (led['chain'], led['release'], led['output'], led['gpu_uuid'], led['nvidia_smi']) == (w['work'], w['release'], rel['segments'][0]['output'], w['gpu_uuid'], w['nvidia_smi']))
check('ledger_code', led['code_manifest_sha256'] == rel['code_manifest_sha256'] == M.SITE['code_2_manifest'])
check('limits', (one['hold_seconds'], one['max_rearms'], led['hold_seconds'], led['max_rearms']) == (300, 2, 300, 2))
bent = [(a, b.replace('expandable_segments:True', 'max_split_size_mb:512')) for a, b in want]
check('n1_another_allocator_is_seen', bent != [(one['session'], one['command'].replace('CONFIG_SHA256', M.sha(cfg)))] and bent != want)
check('n2_another_config_is_seen', [(one['session'], one['command'].replace('CONFIG_SHA256', M.sha(cfg + b' ')))] != want)
print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
