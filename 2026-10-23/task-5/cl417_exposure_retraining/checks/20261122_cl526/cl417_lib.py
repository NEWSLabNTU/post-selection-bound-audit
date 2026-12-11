"""Shared helpers and the predeclared M_Y-against-M_X v2 difference sets for CL514 section 6.4 and CL526 section 2.

The sets and substitutions below are written before any step-4 check runs.  Loaded by path (scripts run with -I).
"""
import base64, copy, hashlib, importlib.util, json, re, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
D26 = C + 'checks/20261122_cl526/'
REBUILD = D26 + 'records/rebuild_01/'
OUT = C + 'launch/out_r2/241/00000000_04_00.0/'
H = '/home/thsxw/cl417_exposure'
EVO = '/mnt/evo/thsxw/cl417_exposure/h5_trainorder'
MY_ID, MX_ID = 'cl417-my-s20261007-v1', 'cl417-mx-s20261007-v2'
SMOKE_IDS = ('cl417-my-smokeb2-s20261007-v1', 'cl417-my-smokeb3-s20261007-v1')
MY_START = '7ece89f9e6b8370370a99364816fd0e8241cf5a361d61454051a81c56f94302c'
MY_PAYLOAD = 'b409de775348d752051ba3f8bc75b8a7191909f7b46d7a53561851e398a6f4e7'
MY_JOB = 'b773545972f7f7b24ff064731161eaa43b7203ab6854433c2a48c414ef552dec'
MY_CONFIG = '82bffb1a819308989416c0367c4308f9a57ea3d59ba1db1f5883b04af01704f7'
MX_CONFIG = '85251a6c4e5addbcd26f26d7ec65a5b199c6ea3f617300d8a65f30ed696d358e'
MX_PAYLOAD = '6ea5b9af75388eaff3bfc4f3cfbbe484ea955657405d7f18fdea13808a0f16e8'
JOB_SHA = 'a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533'
DIAG_SHA = '76178c94bd47d60ef4dd0a0ed381128a0b7295c3243a15ab56b9fcd0321fe930'
ADDENDUM = 'd847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6'
ENTRY_FILES = ['entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
               'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py']

# effective config, M_Y against M_X v2: exactly these keys differ (the 15 arm-specific keys)
CONFIG_KEYS = frozenset('.fields.%s' % k for k in (
    'cache_path.value', 'controlled_stop.value.control_path', 'exp_name.value', 'formal_run_application.value.path', 'formal_run_application.value.sha256',
    'frozen_h_manifest.value.path', 'frozen_h_manifest.value.sha256', 'frozen_root_record.value.path', 'frozen_root_record.value.sha256',
    'h5_path_map.value.to_prefix', 'output_dir.value', 'run_identity.value', 'train_roots.value[i].h5_dir', 'train_roots.value[i].h_count', 'write_domain.value'))
# job payload, M_Y against M_X v2: exactly these keys differ (the 17 arm-specific keys)
PAYLOAD_KEYS = frozenset((
    '.cl417.arm', '.cl417.filtered_frozen_h_manifest_sha256', '.cl417.inputs', '.common.cache_path', '.common.exp_name', '.common.h5_path_map.to_prefix',
    '.common.write_domain', '.deploy_dir', '.roots[i].basis.path', '.roots[i].file_list_sha256', '.roots[i].h5_dir', '.roots[i].h_count',
    '.runs[i].control_path', '.runs[i].id', '.samples', '.steps[i].id', '.write_domain'))
# of the differing config keys, lines 692-698 read exactly these two (CL526 section 2)
READ_AND_DIFFERENT = frozenset(('exp_name', 'cache_path'))

sha = lambda b: hashlib.sha256(b).hexdigest()


def rd(path, want=None):
    with open(path, 'rb') as f:
        data = f.read()
    if want is not None and sha(data) != want:
        raise ValueError('%s is %s, not %s' % (path, sha(data), want))
    return data


def jload(path, want=None):
    return json.loads(rd(path, want).decode('utf-8'))


def manifest(text):
    out = {}
    for ln in text.splitlines():
        if ln.strip():
            h, n = ln.split(None, 1)
            out[n.lstrip('*').strip()] = h
    return out


def entry_shas():
    m = manifest(rd(T5 + 'cl117_port_entry/DELIVERY_MANIFEST_CL117.sha256', 'aa431b9fb3e9ef9fb5d74d17d84798c40cc6aa3400bacce162802656798d7464').decode('utf-8'))
    return {n: m['rev11/src/' + n] for n in ENTRY_FILES}


def p1():
    return jload(C + 'lists/P1_P2_RESULT.json', '3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d')['arms']


def saved_blobs():
    out = {}
    text = rd(C + 'checks/20261122_supp09_s3/records/v31/collected.txt', '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8').decode('utf-8', 'replace')
    for ln in text.splitlines():
        if ln.startswith('BLOB|'):
            tag, digest, body = ln.split('|')[1:]
            out[tag] = base64.b64decode(body)
            if sha(out[tag]) != digest:
                raise ValueError('damaged blob ' + tag)
    return out


def block(text, name):
    """Lines of the quoted here-document NAME in a start script."""
    m = re.search(r"<<'%s'\n(.*?)^%s$" % (re.escape(name), re.escape(name)), text, re.S | re.M)
    if not m:
        raise ValueError('no block ' + name)
    return m.group(1).splitlines()


def run_config(payload_path, job_path):
    """The bytes the job itself writes as the run's config (job_formal_local.py run_config; main is not called)."""
    path = C + 'launch/job_formal_local.py'
    rd(path, JOB_SHA)
    keep = sys.argv
    sys.argv = [path, payload_path, sha(rd(payload_path)), job_path, sha(rd(job_path))]
    try:
        spec = importlib.util.spec_from_file_location('cl417_job', path)
        job = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(job)
    finally:
        sys.argv = keep
    return job.config_bytes(job.run_config(job.PAYLOAD['runs'][0], {'frozen_sha': job.JOB['frozen_sha']}))


def leaves(x, p='', out=None):
    """Strict to scalars: every list is indexed; empty containers are leaves."""
    out = {} if out is None else out
    if isinstance(x, dict) and x:
        for k, v in x.items():
            leaves(v, p + '.' + str(k), out)
    elif isinstance(x, list) and x:
        for i, v in enumerate(x):
            leaves(v, '%s[%d]' % (p, i), out)
    else:
        out[p] = json.dumps(x, sort_keys=True, ensure_ascii=False)
    return out


def deep(want, got):
    a, b = leaves(want), leaves(got)
    keys = set(a) | set(b)
    return len(keys), sorted(k for k in keys if a.get(k) != b.get(k))


def keyset(keys):
    return frozenset(re.sub(r'\[\d+\]', '[i]', k) for k in keys)


def my_payload_expected(mx, y):
    """M_X v2's payload with exactly the arm-specific substitutions."""
    d = copy.deepcopy(mx)
    code, wd, inputs = H + '/my_r2/code', H + '/my_r2/runtime', H + '/my_r2/inputs'
    d['common'].update(exp_name=MY_ID, write_domain=wd, cache_path=inputs + '/data')
    d['common']['h5_path_map']['to_prefix'] = inputs
    for r in d['roots']:
        f = y['roots'][r['root_id']]
        r.update(h5_dir=inputs + '/data/h5_trainorder/' + r['root_id'], h_count=f['h_count'], file_list_sha256=f['file_list_sha256'])
        r['basis']['path'] = code + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'
    d.update(samples=y['N'], deploy_dir=code, write_domain=wd)
    d['runs'][0].update(id=MY_ID, control_path=code + '/control/%s.stop_request.json' % MY_ID)
    d['steps'][0]['id'] = MY_ID
    d['cl417'].update(arm='M_Y', inputs=inputs, filtered_frozen_h_manifest_sha256=y['frozen_manifest_sha256'])
    return d


def my_config_expected(mx, y, app_sha, roots_sha):
    """M_X v2's effective config with exactly the arm-specific substitutions."""
    d = copy.deepcopy(mx)
    code, wd, inputs = H + '/my_r2/code', H + '/my_r2/runtime', H + '/my_r2/inputs'
    f = d['fields']
    f['exp_name']['value'] = f['run_identity']['value'] = MY_ID
    f['write_domain']['value'] = wd
    f['output_dir']['value'] = wd + '/' + MY_ID
    f['cache_path']['value'] = inputs + '/data'
    f['controlled_stop']['value'] = {'control_path': code + '/control/%s.stop_request.json' % MY_ID}
    f['formal_run_application']['value'] = {'path': code + '/frozen/formal_application.json', 'sha256': app_sha}
    f['frozen_h_manifest']['value'] = {'path': code + '/frozen/frozen_h_manifest.jsonl', 'sha256': y['frozen_manifest_sha256']}
    f['frozen_root_record']['value'] = {'path': code + '/frozen/frozen_roots.json', 'sha256': roots_sha}
    f['h5_path_map']['value']['to_prefix'] = inputs
    for r in f['train_roots']['value']:
        r['h5_dir'] = inputs + '/data/h5_trainorder/' + r['root_id']
        r['h_count'] = y['roots'][r['root_id']]['h_count']
    return d


def keys_read_692_698():
    """Top-level keys, by the frozen CL521 reader (intersect_692_698.py 46900a29...)."""
    path = C + 'checks/20261122_cl521/intersect_692_698.py'
    rd(path, '46900a29ddf3d52573fa3e6ad3cb316f0a7d4e87aafbac839ee0fa1d9c5dc96b')
    spec = importlib.util.spec_from_file_location('cl417_reader', path)
    R = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R)
    src = rd(T5 + 'cl117_port_entry/rev11/src/train_entry.py', entry_shas()['train_entry.py']).decode('utf-8')
    tree = R.ast.parse(src)
    reader = R.Reader(tree)
    body = [s.test if isinstance(s, R.ast.If) else s for s in reader.funcs['run_inner'].body if 692 <= s.lineno <= 698]
    reader.scan('run_inner', body)
    if not reader.reads:
        raise ValueError('the reader found no key')
    return frozenset(reader.reads)


def read_and_different(config_keys):
    """Differing config keys that lines 692-698 read, by prefix of the full path."""
    hit = set()
    for key in config_keys:
        head, _, tail = key[len('.fields.'):].partition('.value')
        path = (head,) + tuple(p for p in re.split(r'\.|(?=\[i\])', tail) if p)
        for r in keys_read_692_698():
            if r[:len(path)] == path or path[:len(r)] == r:
                hit.add(head)
    return frozenset(hit)


class Report:
    def __init__(self):
        self.n = self.failed = self.items = 0
        self.lines = []

    def check(self, cid, title, compared, bad, scope=''):
        ok = not bad and compared > 0
        self.n += 1
        self.failed += not ok
        self.items += compared
        print('%s %-4s compared=%-5d mismatches=%-3d %s%s' % ('PASS' if ok else 'FAIL', cid, compared, len(bad), title, ' [%s]' % scope if scope else ''))
        for b in bad:
            print('      ! %s' % (json.dumps(b, ensure_ascii=False, sort_keys=True),))

    def same(self, cid, title, pairs, scope=''):
        self.check(cid, title, len(pairs), [{'item': n, 'expected': w, 'found': g} for n, w, g in pairs if w != g], scope)

    def end(self):
        print('RESULT %s checks=%d failed=%d items_compared=%d' % ('FAIL' if self.failed else 'PASS', self.n, self.failed, self.items))
        return 10 if self.failed else 0
