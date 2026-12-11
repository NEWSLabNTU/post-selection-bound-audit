"""CL v0.88 P1 checks, local and read-only:
  A. structured diff base b8515647 -> new config (every changed / added / removed JSON path)
  B. load_config of driver v4.1 4ef75682 as is (with check_resume_config and unbound()) on base and new config
  C. the start-check item found in P2: driver v4.1 resume_exception_problems (unchanged function) on the dev-v1
     exception entry, base vs new config.  Only the ruling-record and ruling-source bindings are pointed at the local
     copies (same full SHA as bound); every other binding keeps its server path, so its problems here are
     environment noise and are listed, not judged.

Run: python -B check_c2r_config.py  -> prints one JSON document (kept as evidence\\check_c2r_config.json)
"""
import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TASK = HERE.parents[1]
DRIVER = TASK / 'cl83_driver_v4_1' / 'serial_driver.py'
DRIVER_SHA = '4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70'
DEPLOY = TASK / 'cl76_supplement_6_7' / 'deploy' / 'task_CL76_supplement_v1'
RULES_SHA = 'a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b'
BASE = TASK / 'cl83_driver_v4_1' / 'config' / 'SERIAL_CONFIG_C2_v4_1_DRAFT.json'
NEW = HERE / 'SERIAL_CONFIG_C2R_v4_1_DRAFT.json'
LOCAL_RULING = {
    'RESUME_EXCEPTION_RULING_dev-v1.json': TASK / 'cl83_driver_v4_1' / 'ruling' / 'RESUME_EXCEPTION_RULING_dev-v1.json',
    'APPROVAL_NOTE_CL_v0_83.md': TASK / 'cl83_driver_v4_1' / 'APPROVAL_NOTE_CL_v0_83.md',
    'PROMPT_CL_v0_83_driver_v4_1_local.md': TASK / 'cl83_driver_v4_1' / 'PROMPT_CL_v0_83_driver_v4_1_local.md',
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_driver():
    if sha(DRIVER) != DRIVER_SHA or sha(DEPLOY / 'v4_rules.py') != RULES_SHA:
        raise SystemExit('driver / v4_rules SHA mismatch')
    sys.path[:0] = [str(DEPLOY)]  # v4_rules.py (a3b31653) as deployed; load_config imports it
    spec = importlib.util.spec_from_file_location('serial_driver', DRIVER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def diff(a, b, where='$'):
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            p = '%s.%s' % (where, k)
            if k not in a:
                out.append({'op': 'added', 'path': p, 'new': b[k]})
            elif k not in b:
                out.append({'op': 'removed', 'path': p, 'old': a[k]})
            else:
                out += diff(a[k], b[k], p)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            out += diff(x, y, '%s[%d]' % (where, i))
    elif isinstance(a, list) and isinstance(b, list) and len(b) > len(a) and b[:len(a)] == a:
        out += [{'op': 'appended', 'path': '%s[%d]' % (where, i), 'new': b[i]} for i in range(len(a), len(b))]
    elif a != b or type(a) is not type(b):
        out.append({'op': 'changed', 'path': where, 'old': a, 'new': b})
    return out


def label_seq(path, cfg):
    """$.sequence[16] -> $.sequence[16](train-s02-batch-0003) for readability."""
    if path.startswith('$.sequence['):
        i = int(path[len('$.sequence['):].split(']')[0])
        return path.replace('[%d]' % i, '[%d](%s)' % (i, cfg['sequence'][i]['batch_id']), 1)
    return path


def try_load(S, path):
    digest = sha(path)
    try:
        cfg = S.load_config(str(path), digest)
        return {'config': path.name, 'sha256': digest, 'result': 'ACCEPTED', 'unbound': S.unbound(cfg)}, cfg
    except SystemExit as exc:
        return {'config': path.name, 'sha256': digest, 'result': 'REFUSED', 'message': str(exc)}, None


def exception_check(S, cfg):
    s = copy.deepcopy(cfg['resume']['stopped_pending_ruling'][0])
    remap = []
    for key in ('ruling_record',):
        name = Path(s[key]['path']).name
        if sha(LOCAL_RULING[name]) != s[key]['sha256']:
            raise SystemExit('local copy SHA differs: ' + name)
        remap.append({'binding': key, 'server_path': s[key]['path'], 'local_path': str(LOCAL_RULING[name])})
        s[key] = {'path': str(LOCAL_RULING[name]), 'sha256': s[key]['sha256']}
    for i, b in enumerate(s['ruling_sources']):
        name = Path(b['path']).name
        if sha(LOCAL_RULING[name]) != b['sha256']:
            raise SystemExit('local copy SHA differs: ' + name)
        remap.append({'binding': 'ruling_sources[%d]' % i, 'server_path': b['path'], 'local_path': str(LOCAL_RULING[name])})
        s['ruling_sources'][i] = {'path': str(LOCAL_RULING[name]), 'sha256': b['sha256']}
    problems, ev = S.resume_exception_problems(cfg, s, {}, Path(cfg['control_dir']), None)
    ruling = [p for p in problems if p.startswith('ruling record') or p.startswith('user source')
              or p.startswith('ruling_record') or p.startswith('ruling_source')]
    return {'execution_list': cfg['execution_list'], 'remapped_bindings': remap,
            'ruling_record_problems': ruling,
            'other_problems_environment_noise': [p for p in problems if p not in ruling],
            'ruling_id_read': ev.get('ruling_id'),
            'ruling_record_read_sha256': (ev.get('ruling_record') or {}).get('sha256_read')}


def main():
    S = load_driver()
    base_raw, new_raw = BASE.read_bytes(), NEW.read_bytes()
    base, new = json.loads(base_raw), json.loads(new_raw)
    d = diff(base, new)
    for item in d:
        item['path'] = label_seq(item['path'], new)
    reser = json.dumps(new, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8') == new_raw
    load_base, cfg_base = try_load(S, BASE)
    load_new, cfg_new = try_load(S, NEW)
    out = {'driver': {'path': str(DRIVER), 'sha256': sha(DRIVER)},
           'v4_rules': {'path': str(DEPLOY / 'v4_rules.py'), 'sha256': sha(DEPLOY / 'v4_rules.py')},
           'base': {'path': str(BASE), 'sha256': sha(BASE), 'bytes': len(base_raw)},
           'new': {'path': str(NEW), 'sha256': sha(NEW), 'bytes': len(new_raw),
                   'serialisation_same_as_base': reser},
           'structured_diff': d,
           'unchanged_bytes': {k: json.dumps(base['resume'][k], sort_keys=True) == json.dumps(new['resume'][k], sort_keys=True)
                               for k in ('stopped_pending_ruling', 'accepted')},
           'unchanged_c2': base['c2'] == new['c2'],
           'load_config': [load_base, load_new]}
    if cfg_base is not None and cfg_new is not None:
        out['resume_exception_ruling_record'] = {'base': exception_check(S, cfg_base), 'new': exception_check(S, cfg_new)}
    print(json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    main()
