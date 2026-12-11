# -*- coding: utf-8 -*-
"""CL v0.99: the T8 config and the formal config field by field, each made by its own tool's real rule (run_t8.base_fields + job_t8.run_config;
run_formal.base_fields + job_formal.run_config) over the same roots, entries and T1 bindings, and diffed.  The decisions the formal application
has not written appear as PENDING_IN_APPLICATION.  Local only; writes CONFIG_DIFF_T8_TO_FORMAL.json beside it.  usage: python -B make_config_diff.py"""
import ast
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
sys.path.insert(0, str(TOOLS))
sys.path.insert(1, str(HERE))
sys.dont_write_bytecode = True
import run_formal as F  # noqa: E402

MARK = 'PENDING_IN_APPLICATION'


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def run_config_of(job_path, payload, ddir, wd):
    tree = ast.parse(job_path.read_bytes().decode('utf-8'))
    ns = {'PAYLOAD': payload, 'DDIR': ddir, 'WD': wd, 'ROOTS': payload['roots'], 'json': json}
    exec(compile(ast.Module([n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'run_config'], []), 'rule', 'exec'), ns)
    return ns['run_config']


def main():
    t8 = module(TOOLS / 'tpack_t8r2' / 'run_t8.py', 'run_t8_rule')
    roots = json.loads((T5 / F.ROOTS_REL).read_bytes())['roots']
    t1 = json.loads((T5 / F.T1R2 / 'files' / 't1_config.json').read_bytes())
    entries = json.loads((T5 / F.ENTRIES_REL).read_bytes())
    t8_deploy = t8.deploy_files(T5 / t8.SRC_REL, b'job', b'readback')
    t8_payload = t8.job_payload(t8.PATHS, json.loads((T5 / t8.TEMPLATE_REL).read_bytes()), t1, entries, t8_deploy, roots)
    sha = {k: 'SHA_OF_' + k for k in ('test_application.json', 'frozen_h_manifest.jsonl', 'frozen_roots.json', 'segment_indices.json', 'formal_application.json')}
    t8_doc = run_config_of(TOOLS / 'tpack_t8r2' / 'job_t8.py', t8_payload, t8.PATHS['deploy_dir'], t8.PATHS['write_domain'])(dict(t8_payload['runs'][0]), {'frozen_sha': sha})
    decisions = {k: (MARK if v == F.PENDING else v) for k, v in F.DECISIONS.items()}
    f_deploy = F.deploy_files(T5 / F.SRC_REL, b'job')
    f_payload = F.job_payload(F.PATHS, json.loads((T5 / F.TEMPLATE_REL).read_bytes()), t1, entries, f_deploy, roots, decisions)
    f_doc = run_config_of(HERE / 'job_formal.py', f_payload, F.PATHS['deploy_dir'], F.PATHS['write_domain'])(dict(f_payload['runs'][0]), {'frozen_sha': sha})
    a = {k: v['value'] for k, v in t8_doc['fields'].items()}
    b = {k: v['value'] for k, v in f_doc['fields'].items()}
    rows = []
    for k in sorted(set(a) | set(b)):
        if a.get(k, '<absent>') != b.get(k, '<absent>'):
            rows.append({'field': k, 't8': a.get(k, '<absent: rev9 template has no such field>'), 'formal': b.get(k, '<absent>')})
    same = sorted(k for k in set(a) & set(b) if a[k] == b[k])
    out = {'schema': 'cl99-config-diff-v1', 'notice': 'made by each tool\'s own rule; %s marks a value only the formal application can write' % MARK, 'differs': rows, 'same_fields': same,
           'entry_code_sha256': 'differs by construction: rev9 bytes in T8, rev10 bytes here (listed per file in DIFF_rev9_to_rev10.diff)'}
    (HERE / 'CONFIG_DIFF_T8_TO_FORMAL.json').write_bytes((json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8'))
    for r in rows:
        print(r['field'], '|', json.dumps(r['t8'], ensure_ascii=False)[:90], '|', json.dumps(r['formal'], ensure_ascii=False)[:90])
    print('same fields:', len(same))


if __name__ == '__main__':
    main()
