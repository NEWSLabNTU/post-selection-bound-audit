"""CL436 supplement 07 runner (outside the dev29 package; dev29 c38b1237 unchanged).

Runs dev29's standin.real_preaccess for one seed with wave 1 at its archive location (CONFIG_WAVE1_AFTER.json):
real_preaccess builds its wave-1 configuration from four harness_supp locations (gates directory and the three pinned
files); this runner sets them to the archive paths of the configuration file, after checking that every [path, sha256]
of that file exists with that digest, and checks afterwards that the evidence names exactly the configured paths and
digests.

usage: python -B run_s07.py CONFIG_WAVE1_AFTER.json OUT_DIR SEED"""
import hashlib
import json
import os
import sys


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    cfg_path, out, seed = sys.argv[1], sys.argv[2], sys.argv[3]
    cfg = json.load(open(cfg_path, encoding='utf-8'))
    w = cfg['noise']['waves'][0]
    pre = {'config_sha256': sha(cfg_path), 'files_checked': 0, 'mismatch': []}
    ents = [w[k] for k in ('code_pin', 'identity_map', 'common_py', 'config_json', 'sandbox_sh', 'guard_change')]
    ents += list(cfg['noise_gates'][seed].values())
    for p, d in ents:
        pre['files_checked'] += 1
        if not os.path.isfile(p) or sha(p) != d:
            pre['mismatch'].append(p)
    os.makedirs(out)
    with open(os.path.join(out, 'S07_PRECHECK.json'), 'w', encoding='utf-8') as f:
        json.dump(pre, f, indent=1, sort_keys=True)
    if pre['mismatch']:
        print('STOP: configured file missing or digest differs', pre['mismatch'])
        sys.exit(2)
    from standin import harness_supp as HS
    from standin import real_preaccess as RP
    gates = w['gates_dir']
    assert os.path.join(os.path.dirname(gates), 'data') == w['data_dir']     # real_preaccess derives data_dir so
    assert all(os.path.dirname(e[0]) == gates for e in cfg['noise_gates'][seed].values())
    HS.REAL_CL308_GATES = gates
    HS.REAL_CL308_COMMON, HS.REAL_CL308_CONFIG, HS.REAL_CL308_SANDBOX = \
        w['common_py'][0], w['config_json'][0], w['sandbox_sh'][0]
    sys.argv = ['standin.real_preaccess', out, seed]
    RP.main()
    ev = json.load(open(os.path.join(out, 'REAL_PREACCESS_EVIDENCE.json'), encoding='utf-8'))
    w1 = ev['wave1']
    post = {'wave1_matches_config': w1['gates_dir'] == gates and w1['data_dir'] == w['data_dir'] and
            all(w1[k] == w[k][1] for k in ('code_pin', 'identity_map', 'common_py', 'config_json', 'sandbox_sh',
                                            'guard_change'))}
    rec = ev['per_seed'][seed]
    if rec.get('gates'):
        post['gates_match_config'] = rec['gates'] == {k: v[1] for k, v in cfg['noise_gates'][seed].items()}
    post['seal_paths'] = (rec.get('seal') or {}).get('gates_dir'), (rec.get('seal') or {}).get('data_dir')
    with open(os.path.join(out, 'S07_POSTCHECK.json'), 'w', encoding='utf-8') as f:
        json.dump(post, f, indent=1, sort_keys=True)
    print(json.dumps(post, sort_keys=True))


if __name__ == '__main__':
    main()
