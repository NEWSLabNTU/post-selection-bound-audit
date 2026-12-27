"""On the PC, R-2 and R-7 on the real material: check_pc_chain.py PACKAGES_DIR RECORD_DIR(new)      PACKAGES_DIR holds s06 and s07
The commands, digests and paths of the two steps against what the released tools write; the rest of seed 06's real release after every possible failure."""
import copy
import json
import re
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(H / 'code/cl1064'), str(H / 'code/cl1055'), str(H / 'code/cl1038')]
import make_rearm_chain as G  # noqa: E402
import types  # noqa: E402
sys.modules.setdefault('pwd', types.ModuleType('pwd'))              # rearm.py imports it; it is not used here
import rearm_chain as A  # noqa: E402
M, pk, rec = G.M, Path(sys.argv[1]), Path(sys.argv[2])
rec.mkdir(parents=True)
ok = []


def check(name, good, note=''):
    ok.append(bool(good))
    print('CHECK %-46s %s %s' % (name, 'PASS' if good else 'FAIL', note))


def started(text):
    return re.findall(r'^tmux new-session -d -s (\S+) "(.*)"$', text, re.M)


(rec / 'site.json').write_text(json.dumps(dict(code=str(H / 'code/p7g'), allocator=M.SITE['allocator'])))
run = lambda *a: subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', *map(str, a)], check=True, stdout=subprocess.DEVNULL)
run(H / 'code/handover/make_p7g_release.py', rec / 's06', '06', H / 'p6_s06/MANIFEST.json', '1' * 64, '2' * 64, '22944', M.SITE['fit_exit'], rec / 'site.json')
run(H / 'code/cl1058/make_later_release.py', rec / 's07', '07', H / 'p6_s07/MANIFEST.json', '1' * 64, '2' * 64, '3' * 64, '22944', M.SITE['fit_exit'], rec / 'site.json')
for ss in ('06', '07'):
    c = json.loads((pk / ('s' + ss) / 'STEP_REARM_CHAIN.json').read_bytes())
    cfg = (rec / ('s' + ss) / 'WAITER_CONFIG.json').read_bytes()
    w, rel = json.loads(cfg), json.loads((rec / ('s' + ss) / ('RELEASE_P7_S%s_LATER.json' % ss)).read_bytes())
    got = [(a, b.replace(str(H / 'code/p7g'), M.SITE['code_2'])) for a, b in started((rec / ('s' + ss) / 'arm_and_place_241.sh').read_text(encoding='utf-8'))]
    mine = [(c['session'], c['command'].replace('CONFIG_SHA256', M.sha(cfg)))]
    check('s%s_command_as_the_tool_writes_it' % ss, got == mine and len(got) == 1, '' if got == mine else str((got, mine)))
    check('s%s_paths' % ss, (c['chain'], c['release'], c['gpu_uuid'], c['nvidia_smi']) == (w['work'], w['release'], w['gpu_uuid'], w['nvidia_smi']))
    check('s%s_code' % ss, c['code_manifest_sha256'] == rel['code_manifest_sha256'] == M.SITE['code_2_manifest'])
    check('s%s_limits' % ss, (c['hold_seconds'], A.LIMIT, c['poll_seconds'], c['watch_seconds']) == (300, 2, 5, 15), str((c['hold_seconds'], A.LIMIT, c['poll_seconds'], c['watch_seconds'])))
    if ss == '06':
        check('n1_another_config_is_seen', [(c['session'], c['command'].replace('CONFIG_SHA256', M.sha(cfg + b' ')))] != got)
        real = re.search(r'PROC \d+ \S+ -B -s \S+/code_p7g/waiter\.py \S+/waiter_s06_later\.json ([0-9a-f]{40,})', (H / 'records/READ_BEFORE_S07_241_LF.txt').read_text(encoding='utf-8')).group(1)
        check('s06_config_is_the_one_that_runs', M.sha(cfg).startswith(real), real[:20])
        sent = (H / 'release_cl1058/s07_later/step_later_241.sh').read_text(encoding='utf-8')
        check('s06_next_is_the_step_that_was_sent', [(c['next']['session'], c['next']['command'])] == started(sent) and c['next']['folder'] == json.loads((H / 'release_cl1058/s07_later/STEP_LATER.json').read_bytes())['work'])
    else:
        check('s07_has_no_next', c['next'] is None)
doc = json.loads((H / 'records/RELEASE_P7_S06_LATER_from_241.json').read_bytes())
raw = (H / 'records/RELEASE_P7_S06_LATER_from_241.json').read_bytes()
parts, seal = doc['segments'], lambda j: ('%02d' % j) * 32


def whole(d, offset):
    """Every reference replaced by the digest of the folder it means; offset: number of segment 0 of d in the first release."""
    m = lambda v: A.LATER.fullmatch(v) if isinstance(v, str) else None
    return [{k: seal(int(m(v).group(1)) + offset) if m(v) else v for k, v in p.items()} for p in d['segments']]


bad = []
for n in range(len(parts)):
    new = A.rest(doc, n, [seal(j) for j in range(n)])
    refs = [int(A.LATER.fullmatch(v).group(1)) for p in new['segments'] for v in p.values() if isinstance(v, str) and A.LATER.fullmatch(v)]
    if whole(new, n) != whole(doc, 0)[n:] or {k: v for k, v in new.items() if k != 'segments'} != {k: v for k, v in doc.items() if k != 'segments'} or any(r < 0 for r in refs):
        bad.append(n)
check('R7_rest_after_a_failure_at_each_of_%d' % len(parts), bad == [] and len(parts) == 12, str(bad))
check('R7_failure_at_0_gives_the_same_file', json.dumps(A.rest(doc, 0, []), indent=1, sort_keys=True).encode() == raw)
two = A.rest(A.rest(doc, 3, [seal(j) for j in range(3)]), 2, [seal(3), seal(4)])
check('R7_a_second_failure', whole(two, 5) == whole(doc, 0)[5:])
bent = copy.deepcopy(A.rest(doc, 8, [seal(j) for j in range(8)]))
bent['segments'][1]['amplitude_index'] += 1
check('n2_one_parameter_is_seen', whole(bent, 8) != whole(doc, 0)[8:])
check('n3_another_seal_is_seen', whole(A.rest(doc, 8, [seal(j + 1) for j in range(8)]), 8) != whole(doc, 0)[8:])
print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
