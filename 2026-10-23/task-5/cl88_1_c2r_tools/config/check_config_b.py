"""CL v0.88.1 section 3.2 checks, local and read only; writes evidence/config_b_check.json:
structured diffs against b8515647 and 71ad3517; driver v4.1 load_config as is; stopped_pending_ruling[0] other fields
byte-identical; registration consistency (config ruling_record / ruling_sources, record user_sources, c2r registrations);
the six c2r.ruling files read locally by name and full SHA.  Run: python -B check_config_b.py"""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
DRIVER = T5 / 'cl83_driver_v4_1' / 'serial_driver.py'
DEPLOY = T5 / 'cl76_supplement_6_7' / 'deploy' / 'task_CL76_supplement_v1'
BASE = T5 / 'cl83_driver_v4_1' / 'config' / 'SERIAL_CONFIG_C2_v4_1_DRAFT.json'
DRAFT = T5 / 'cl88_c2r_tools' / 'config' / 'SERIAL_CONFIG_C2R_v4_1_DRAFT.json'
NEW = HERE / 'SERIAL_CONFIG_C2R_v4_1_B.json'
RECORD = TOOLS / 'record' / 'RESUME_EXCEPTION_RULING_dev-v1_c2r.json'
ALLOWED_VS_DRAFT = {'$.c2r.blocked_draft', '$.c2r.dev_exception_rebind', '$.c2r.ruling.approval_note', '$.c2r.ruling.items', '$.c2r.ruling.location',
                    '$.c2r.ruling.prompt', '$.c2r.ruling.ruling_record', '$.c2r.ruling.use', '$.revision',
                    '$.resume.stopped_pending_ruling[0].ruling_record.path', '$.resume.stopped_pending_ruling[0].ruling_record.sha256',
                    '$.resume.stopped_pending_ruling[0].ruling_sources[2]'}


def sha(b):
    return hashlib.sha256(b).hexdigest()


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


def registration_problems(cfg, rec, tools=TOOLS):
    """Local tool check (the driver checks only the name / SHA pairs and the record fields in resume_exception_problems)."""
    p = []
    s = cfg['resume']['stopped_pending_ruling'][0]
    pairs = [(Path(b['path']).name, b['sha256']) for b in s['ruling_sources']]
    if pairs != [(x['name'], x['sha256']) for x in rec['user_sources']]:
        p.append('ruling_sources and record user_sources differ in name, SHA or order')
    if len(pairs) != 3:
        p.append('expected three ruling_sources, found %d' % len(pairs))
    reb = cfg['c2r']['dev_exception_rebind']
    if reb['new_record'] != {'name': Path(s['ruling_record']['path']).name, 'sha256': s['ruling_record']['sha256']}:
        p.append('c2r.dev_exception_rebind.new_record differs from ruling_record')
    items = {i['name']: i['sha256'] for i in cfg['c2r']['ruling']['items']}
    if len(items) != 6 or len(cfg['c2r']['ruling']['items']) != 6:
        p.append('c2r.ruling does not list exactly six items')
    last = pairs[-1] if pairs else (None, None)
    if items.get(last[0]) != last[1]:
        p.append('third ruling source is not registered with the same SHA in c2r.ruling')
    return p


def ruling_file_problems(cfg, t5=T5):
    p = []
    for i in cfg['c2r']['ruling']['items']:
        f = t5 / i['local_dir'] / i['name']
        got = sha(f.read_bytes()) if f.is_file() else None
        if got != i['sha256']:
            p.append('%s: %s, registered %s' % (i['name'], got, i['sha256']))
    return p


def main():
    sys.path[:0] = [str(DEPLOY)]
    spec = importlib.util.spec_from_file_location('serial_driver', DRIVER)
    S = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(S)
    base_raw, draft_raw, new_raw = BASE.read_bytes(), DRAFT.read_bytes(), NEW.read_bytes()
    base, draft, new = json.loads(base_raw), json.loads(draft_raw), json.loads(new_raw)
    rec = json.loads(RECORD.read_bytes())
    d_base, d_draft = diff(base, new), diff(draft, new)
    try:
        cfg = S.load_config(str(NEW), sha(new_raw))
        load = {'result': 'ACCEPTED', 'unbound': S.unbound(cfg), 'execution_list': cfg['execution_list'], 'start': cfg['resume']['start']}
    except SystemExit as exc:
        load = {'result': 'REFUSED', 'message': str(exc)}
    os_, ns_ = base['resume']['stopped_pending_ruling'][0], new['resume']['stopped_pending_ruling'][0]
    same = {k: json.dumps(os_[k], sort_keys=True) == json.dumps(ns_[k], sort_keys=True) for k in os_ if k not in ('ruling_record', 'ruling_sources')}
    out = {'new': {'sha256': sha(new_raw), 'bytes': len(new_raw),
                   'serialisation_as_base': json.dumps(new, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8') == new_raw},
           'base_sha256': sha(base_raw), 'draft_sha256': sha(draft_raw), 'driver_sha256': sha(DRIVER.read_bytes()),
           'load_config': load, 'diff_vs_b8515647': d_base, 'diff_vs_71ad3517': d_draft,
           'diff_vs_71ad3517_only_allowed_paths': sorted({x['path'] for x in d_draft} - ALLOWED_VS_DRAFT) == [],
           'stopped_other_fields_unchanged': same, 'first_two_sources_unchanged': ns_['ruling_sources'][:2] == os_['ruling_sources'],
           'accepted_unchanged': base['resume']['accepted'] == new['resume']['accepted'], 'c2_unchanged': base['c2'] == new['c2'],
           'status': new['status'], 'registration_problems': registration_problems(new, rec), 'ruling_file_problems': ruling_file_problems(new)}
    out['ok'] = (load['result'] == 'ACCEPTED' and not load.get('unbound') and out['new']['serialisation_as_base'] and out['diff_vs_71ad3517_only_allowed_paths']
                 and all(same.values()) and out['first_two_sources_unchanged'] and not out['registration_problems'] and not out['ruling_file_problems'])
    (TOOLS / 'evidence' / 'config_b_check.json').write_bytes(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8'))
    print(json.dumps({k: out[k] for k in ('ok', 'new', 'load_config', 'stopped_other_fields_unchanged', 'registration_problems', 'ruling_file_problems')}, ensure_ascii=False))
    print([(x['op'], x['path']) for x in d_base])
    print([(x['op'], x['path']) for x in d_draft])
    return 0 if out['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
