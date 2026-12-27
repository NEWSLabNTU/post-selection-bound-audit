"""On the PC, Z-1 on the real material: check_z.py LATER_PACKAGE P6_MANIFEST SS RECORD_DIR(new)
Seed SS's release from its ledger (make_later_release.py) against the release the released tool make_p7g_release.py writes for seed 06 from the same
inputs: a peak of 22,024 MiB and stand-in seal digests.  Also the step's config against seed 06's released hand-over config."""
import copy
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(H / 'code/cl1038_rehearsal'), str(H / 'code/cl1058_rehearsal'), str(H / 'code/cl1162_home'), str(H / 'code/handover')]
import check_fz as F  # noqa: E402
import handover  # noqa: E402
import make_main_first as M  # noqa: E402
pkg, manifest, ss, rec = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
rec.mkdir(parents=True)
ok = []


def check(name, good, note=''):
    ok.append(bool(good))
    print('CHECK %-46s %s %s' % (name, 'PASS' if good else 'FAIL', note))


def sha(b):
    return hashlib.sha256(b).hexdigest()


cfg, old_cfg = json.loads((pkg / 'STEP_LATER.json').read_bytes()), json.loads((H / 'release_handover_s06_x/CONFIG_SEED_06.json').read_bytes())
peak = 22024 * 2 ** 20
(rec / 'site.json').write_text(json.dumps(dict(code=str(H / 'code/p7g'), allocator=M.SITE['allocator'])))
sets = json.loads((H.parents[2] / 'cl1204_wf_womd_s08_p6_p7_supplement/SITE_S08.json').read_bytes())['sets']
(rec / 'site08.json').write_text(json.dumps(dict(code=str(H / 'code/p7g'), allocator=M.SITE['allocator'], sets=sets)))
side, setting = {}, {}
for tag, tool, man, n, c, more in (('old', H / 'code/handover/make_p7g_release.py', H / 'p6_s06/MANIFEST.json', '06', old_cfg, []), ('new', H / 'code/cl1162_home/make_later_release.py', manifest, ss, cfg, ['5' * 64])):
    free = handover.threshold(peak, c['context_mib'], c['margin_mib'])
    subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(tool), str(rec / tag), n, str(man), '1' * 64, '2' * 64, *more, str(free), c['fit_exit'], str(rec / ('site08.json' if tag=='new' else 'site.json'))], check=True, stdout=subprocess.DEVNULL)
    side[tag] = json.loads(next((rec / tag).glob('RELEASE_P7_*.json')).read_bytes())
    setting[tag] = set(re.findall(r'PYTORCH_CUDA_ALLOC_CONF=([a-z_]+:\w+)', (rec / tag / 'arm_and_place_241.sh').read_text(encoding='utf-8')))
new, old, t = side['new'], side['old'], dict(peak_reserved_bytes=peak, context_mib=cfg['context_mib'], margin_mib=cfg['margin_mib'])
# Compare exact authorized roots before mapping the 06 baseline to the approved 08 location.
root06 = M.SITE['p7'] + '/sets/'
for segment in old['segments']:
    for key in ('ledger','zero_gates','output'):
        if key in segment:
            assert segment[key].startswith(root06+'s06_')
            segment[key] = sets + '/' + segment[key][len(root06):]
bad = F.z1(new, old, setting['new'], setting['old'], t)
check('Z1_seed_%s_like_seed_06' % ss, bad == [], str(bad))
check('Z1_setting_is_the_released_one', setting['new'] == {M.SITE['allocator']}, str(setting['new']))
same = ('context_mib', 'margin_mib', 'fit_exit', 'input_gates', 'input_gates_code_sha256', 'max_polls')
check('step_config_like_the_hand_over_of_seed_06', all(cfg[k] == old_cfg[k] for k in same), ' '.join(same))
check('step_config_binds_tool_and_manifest', cfg['tool_sha256'] == sha((H / 'code/cl1162_home/make_later_release.py').read_bytes()) and cfg['p6_manifest_sha256'] == sha(manifest.read_bytes()))
wa, wb = (json.loads((rec / tag / 'WAITER_CONFIG.json').read_bytes()) for tag in ('new', 'old'))
check('waiter_config', {k for k in wb if wa[k] != wb[k]} == {'seed', 'release', 'work', 'output_root'} and set(wa) == set(wb) and wa['output_root'] == sets and wb['output_root'] == root06.rstrip('/'), str(sorted(k for k in wb if wa[k] != wb[k])))
for name, change in (('n01_batch_of_windows', lambda d: d['segments'][0].update(windows=24)), ('n02_amplitude', lambda d: d['segments'][3].update(amplitude_index=3)),
                     ('n03_code', lambda d: d.update(code_manifest_sha256='3' * 64)), ('n04_threshold', lambda d: d['card'].update(min_free_mib=22928)),
                     ('n05_checkpoint_of_seed_06', lambda d: d['segments'][5].update(checkpoint_sha256=old['segments'][6]['checkpoint_sha256']))):
    altered = copy.deepcopy(new)
    change(altered)
    got = F.z1(altered, old, setting['new'], setting['old'], t)
    check(name, len(got) == 1, str(got))
check('n06_allocator', F.z1(new, old, set(), setting['old'], t) == ['another allocator setting'])
print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
