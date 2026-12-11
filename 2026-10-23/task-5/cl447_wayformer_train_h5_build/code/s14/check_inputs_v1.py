#!/usr/bin/env python3
"""CL447 supplement 14, constraint 2: every input file against CL133's lists, before the build.

  I1 the scenario root holds exactly the files of CL133's per-file baseline (no file missing, none extra);
  I2 each of those files has the baseline's SHA-256;
  I3 each scene of the bound manifest is in the baseline with the manifest's SHA-256, and their count is the expected one;
  I4 every other bound input file has its recorded SHA-256.
Files are only hashed.  Nothing of their content is written.  exit 0 all equal, 1 otherwise.
argv: CONFIG.json CONFIG_SHA256 OUT.json
"""
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def main(argv):
    cfg_path, cfg_sha, out = argv[1:4]
    if sha_file(cfg_path) != cfg_sha:
        print('config SHA mismatch', flush=True)
        return 2
    cfg = json.load(open(cfg_path))
    bad = []
    root = cfg['scenario_root']
    if sha_file(cfg['baseline']['path']) != cfg['baseline']['sha256']:
        bad.append(['baseline list', cfg['baseline']['path']])
    baseline = {}
    for line in open(cfg['baseline']['path'], encoding='utf-8'):
        digest, rel = line.rstrip('\r\n').split(None, 1)
        baseline[rel[2:] if rel.startswith('./') else rel] = digest
    present = set()
    for d, _, names in os.walk(root):
        for n in names:
            present.add(os.path.relpath(os.path.join(d, n), root))
    missing, extra = sorted(set(baseline) - present), sorted(present - set(baseline))
    bad += [['missing', x] for x in missing] + [['extra', x] for x in extra]
    hashed = equal = 0
    for rel in sorted(set(baseline) & present):
        hashed += 1
        if sha_file(os.path.join(root, rel)) == baseline[rel]:
            equal += 1
        else:
            bad.append(['sha', rel])
    if sha_file(cfg['scene_manifest']['path']) != cfg['scene_manifest']['sha256']:
        bad.append(['manifest', cfg['scene_manifest']['path']])
    scenes = json.load(open(cfg['scene_manifest']['path']))['scenes']
    prefix, manifest_equal = cfg['manifest_path_prefix'], 0
    for r in scenes:
        if r['path'].startswith(prefix) and baseline.get(r['path'][len(prefix):]) == r['sha256']:
            manifest_equal += 1
        else:
            bad.append(['manifest scene', r['export_name']])
    if len(scenes) != cfg['expected_scene_count']:
        bad.append(['scene count', len(scenes)])
    others_equal = 0
    for label, b in sorted(cfg['bound_files'].items()):
        if sha_file(b['path']) == b['sha256']:
            others_equal += 1
        else:
            bad.append(['bound file', label])
    res = {'schema': 'cl447-s14-inputs-v1', 'script_sha256': sha_file(__file__), 'config_sha256': cfg_sha,
           'status': 'STOP' if bad else 'CHECKS_PASS', 'baseline_files': len(baseline), 'files_present': len(present),
           'files_hashed': hashed, 'files_equal': equal, 'manifest_scenes': len(scenes),
           'manifest_scenes_equal': manifest_equal, 'bound_files': len(cfg['bound_files']),
           'bound_files_equal': others_equal, 'mismatches': bad}
    with open(out, 'x') as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print(json.dumps({k: res[k] for k in res if k != 'mismatches'}), flush=True)
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
