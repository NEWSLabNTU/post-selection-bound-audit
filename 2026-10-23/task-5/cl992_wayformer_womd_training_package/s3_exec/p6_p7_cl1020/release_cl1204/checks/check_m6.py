"""On the PC, M-6 on the real material: check_m6.py SEED_PACKAGE P6_MANIFEST SS RECORD_DIR(new)
Compares seed SS's two main segments with seed 06's: segment 1 with the released files of release_seg1x_T22928, segment 2 with what the released tool
make_p7g_release.py writes for seed 06 from the same inputs (a peak of 22,024 MiB, stand-in seal digests)."""
import copy
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(H / 'code/cl1038_rehearsal'), str(H / 'code/cl1162_home'), str(H / 'code/handover')]
import check_props as C  # noqa: E402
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


def folder(d):
    files = sorted(d.rglob('*.py'), key=lambda f: f.relative_to(d).as_posix().split('/'))
    return sha(b''.join(('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(d).as_posix())).encode() for f in files))


def allocator(text):
    return sorted(set(re.findall(r'PYTORCH_CUDA_ALLOC_CONF=([a-z_]+:\w+)', text)))


old_hand = json.loads((H / 'release_handover_s06_x/CONFIG_SEED_06.json').read_bytes())
new_hand = json.loads((pkg / ('HANDOVER_CONFIG_S%s.json' % ss)).read_bytes())
peak = 22024 * 2 ** 20
(rec / 'site.json').write_text(json.dumps(dict(code=str(H / 'code/p7g'), allocator=M.SITE['allocator'])))
sets = json.loads((H.parents[2] / 'cl1204_wf_womd_s08_p6_p7_supplement/SITE_S08.json').read_bytes())['sets']
(rec / 'site08.json').write_text(json.dumps(dict(code=str(H / 'code/p7g'), allocator=M.SITE['allocator'], sets=sets)))
side = {}
for tag, tool, man, n, hand in (('old', H / 'code/handover/make_p7g_release.py', H / 'p6_s06/MANIFEST.json', '06', old_hand), ('new', H / 'code/cl1162_home/make_main_release.py', manifest, ss, new_hand)):
    free = handover.threshold(peak, hand['context_mib'], hand['margin_mib'])
    subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(tool), str(rec / tag), n, str(man), '1' * 64, '2' * 64, str(free), hand['fit_exit'], str(rec / ('site08.json' if tag=='new' else 'site.json'))], check=True, stdout=subprocess.DEVNULL)
    release = next((rec / tag).glob('RELEASE_P7_*.json'))
    side[tag] = dict(actions=json.loads(release.read_bytes()), threshold=dict(peak_reserved_bytes=peak, context_mib=hand['context_mib'], margin_mib=hand['margin_mib']),
                     allocator=dict(actions=allocator((rec / tag / 'arm_and_place_241.sh').read_text(encoding='utf-8'))))
side['old']['reference'] = json.loads((H / 'release_seg1x_T22928/RELEASE_P7_S06_X.json').read_bytes())
side['old']['allocator']['reference'] = allocator((H / 'release_seg1x_T22928/switch_241.sh').read_text(encoding='utf-8'))
side['new']['reference'] = json.loads((pkg / ('RELEASE_P7_S%s.json' % ss)).read_bytes())
side['new']['allocator']['reference'] = allocator((pkg / 'arm_segment_1_241.sh').read_text(encoding='utf-8'))
new, old = side['new'], side['old']
check('M6_seed_%s_like_seed_06' % ss, C.m6(new, old) == [] and new['reference']['segments'][0]['output']==sets+'/s08_reference_xy30' and new['actions']['segments'][0]['output']==sets+'/s08_full_actions', str(C.m6(new, old)))
check('code_folders_are_the_released_ones', (folder(H / 'code/p7'), folder(H / 'code/p7g')) == (M.SITE['code_1_manifest'], M.SITE['code_2_manifest'])
      == (new['reference']['code_manifest_sha256'], new['actions']['code_manifest_sha256']))
check('allocator', new['allocator'] == old['allocator'] == dict(reference=['expandable_segments:True'], actions=['expandable_segments:True']), str(new['allocator']))
check('tool_of_the_hand_over_is_bound', new_hand['tool_sha256'] == sha((H / 'code/cl1162_home/make_main_release.py').read_bytes()) and {k for k in old_hand if old_hand[k] != new_hand[k]}
      == {'ss', 'seed', 'segment_1_exit', 'reference', 'tool', 'tool_sha256', 'p6_manifest', 'p6_manifest_sha256', 'site', 'work', 'release_out', 'later_waiter'},
      str(sorted(k for k in old_hand if old_hand[k] != new_hand[k])))
for name, change in (('n09_M6_another_code_manifest', lambda d: d['actions'].update(code_manifest_sha256='3' * 64)), ('n10_M6_another_batch', lambda d: d['reference']['segments'][0].update(batch=24)),
                     ('n11_M6_another_threshold', lambda d: d['reference']['card'].update(min_free_mib=22912)), ('n12_M6_another_allocator', lambda d: d['allocator'].update(actions=[])),
                     ('n13_M6_checkpoint_of_seed_06', lambda d: d['actions']['segments'][0].update(checkpoint_sha256=old['actions']['segments'][0]['checkpoint_sha256']))):
    altered = copy.deepcopy(new)
    change(altered)
    check(name, len(C.m6(altered, old)) == 1, str(C.m6(altered, old)))
print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
