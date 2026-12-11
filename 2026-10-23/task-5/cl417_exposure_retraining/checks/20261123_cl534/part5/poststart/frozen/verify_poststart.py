"""SPEC_PART5 A.2: the check after M_Y's launch.  Input: the output of collect_poststart (mode my) from 241.  Local; contacts nothing.

Written before its first run.  References: pinned local files, the package and the blobs saved by v31 on 11-22; never M_Y's own files.
No tolerance except the 2 s clock margin of v31 (btime has 1 s resolution).  A check that compared 0 items fails.

Evaluated in this order:
  40 ERROR      no COLLECT_END, a damaged blob, an unparsable required line, not M_Y's collector output;
  30 HOLD       saved phase held or any ALERT* (an empty one counts); watch4 present with no live watcher and phase not launched;
                phase launched while M_Y's job is not alive or has a terminal record;
  20 NOT_READY  no watch4; phase not launched yet; no run record, no device event, no step-log row or no open H5 in the entry's tree;
  otherwise every check, then 0 PASS or 10 FAIL.
What exists and cannot be read or parsed (state.json; once launched also the run record, the events, the step log, the process lists)
never hides a hold and is never "not yet": with a hold sign 30, without one 40.
cl417_lib.py and the references are loaded only when the checks run, so neither can hide a hold; one that differs is then 40.

What is pinned how:
  - files by SHA-256; package.sha256 by the SHA of exactly its ten lines, each a pin typed here;
  - cl417_lib.py has NO pinned SHA-256.  It is loaded from source and its SHA is recorded.  Each constant, set and function result used from
    it is compared with what the pinned files give (the installer, the start script, the launch bytes, the job's own config rule, the saved
    v31 record, the pinned CL521 reader); a difference is 40.  Leaves, key sets and the keys read are computed here.
  - rebuild_01/B.stdout.txt has NO pinned SHA-256.  Its DIAG|my| line is read from it and compared with the start script's RB_WANT and CPU
    state, M_X v2's saved seeded event and its own DIAG|mx_v2| line.  Only that file holds the leaves mkl and torch_state_after_model.

usage: python -I -B verify_poststart.py COLLECTED.txt OUT.json"""
import base64, collections, copy, datetime, hashlib, json, os, re, sys, types

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
NO_BYTECODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'no_bytecode_is_read_from_here')
sys.pycache_prefix = NO_BYTECODE  # cl417_lib loads two modules by path: their source is compiled, no cached bytecode is read

T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
O = C + 'checks/20261122_cl526/'
P = O + 'records/package_build_01/package/'
LIB = O + 'cl417_lib.py'
PKG_LIST = O + 'records/rehearsal_01/package.sha256'
REBUILD = O + 'records/rebuild_01/B.stdout.txt'
UNPINNED = tuple(p.replace(T5, '') for p in (LIB, REBUILD))
CL128 = T5 + 'cl128_seed2_launch_241/'
CL117_MANIFEST = T5 + 'cl117_port_entry/DELIVERY_MANIFEST_CL117.sha256'
CL117_MANIFEST_SHA = 'aa431b9fb3e9ef9fb5d74d17d84798c40cc6aa3400bacce162802656798d7464'
SRC = T5 + 'cl117_port_entry/rev11/src/'
READER = C + 'checks/20261122_cl521/intersect_692_698.py'
READER_SHA = '46900a29ddf3d52573fa3e6ad3cb316f0a7d4e87aafbac839ee0fa1d9c5dc96b'
P1_RESULT = C + 'lists/P1_P2_RESULT.json'
P1_SHA = '3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d'
V31 = C + 'checks/20261122_supp09_s3/records/v31/collected.txt'
V31_SHA = '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8'
CL128_MANIFEST_SHA = 'bf5eeb3b1b5a9ee6285ffb1d0024ccac76fc41baa0c386a5a905f9d5d4b46e81'
STAT243_SHA = 'eb26eae393d6277ad0c44aebdfe6e6c7ae15db598376654587bdbced29a8afb3'
T8_SHA = '243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25'
PKG_LINES = (  # O records/rehearsal_01/package.sha256, every line in its order
    ('DIFF_start_my_to_cl526.diff', 'dec90bb3b44e557c8789b8670bf2c442f6c9b3ce529b0a391759f49b92682a05'),
    ('DIFF_watch_v3_to_v4.diff', '53e8a47378c38f5b6fd5665bedb97dd4fffe9482304f86a7955ea0fb95fb7e97'),
    ('SCRIPT_SHA256.json', 'ee8c0720a65ed23693b5c65d418eb8bc30975dec03530a840dd2ac3e016f8e64'),
    ('cpu_probe.py', '3454b2a147f80ef95103e78af9ea32d957f1bfaf9486a665eb28208a263e168d'),
    ('install_watch4_241.sh', 'cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d'),
    ('plain/cl417-my-smokeb2-s20261007-v1.start_241.plain.txt', '1e9bc0ed050d334e812eb25ed2a1543dd15d55d23af9d7f2928452666e74d436'),
    ('plain/cl417-my-smokeb3-s20261007-v1.start_241.plain.txt', 'aaee5554afacb363c07148e6dd1bd577c0c334c0a57a605c3955fd1236b4879f'),
    ('plain/start_241_my_cl526.plain.txt', '9c3e3bbe88731aefb4ba82f8d2f25ca79f2439e0785421950851de2bb81f5cab'),
    ('start_241_my_cl526.sh', 'fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119'),
    ('watch_241_v4.py', 'ce7cacdd8eadd7ac42b0068a1307ba52259c49751dac111862dff81515b87fb4'))
PKG = dict(PKG_LINES)
PKG_USED = ('install_watch4_241.sh', 'watch_241_v4.py', 'cpu_probe.py', 'SCRIPT_SHA256.json', 'start_241_my_cl526.sh')
SEAL_MY = '5ded86b5d8ce444a4f4bba4597ef45d7991f9422085ef4af8e66f8b232a1bbb1'
PARAM_FILE_SHA = '0906878a8abeab1df0dbb6e11f14273c9fa8478aa711417d68eec3fc0e9d6b46'
MY_CONFIG_SHA8 = '82bffb1a'  # SPEC_PART5 A.2 B1

CLOCK_MARGIN_S = 2.0
MIN_FREE = 16384
BUS = '00000000:04:00.0'
SEED = 20261007
OWNER = 'thsxw'
MY_ID = 'cl417-my-s20261007-v1'  # typed, so that a hold is found without cl417_lib.py
H = '/home/thsxw/cl417_exposure'
W = H + '/ctl/watch4'
A = H + '/my_r2'
DD, IN, PRE = A + '/code', A + '/inputs', A + '/prestart'
OUT_MY = C + 'launch/out_r2/241/00000000_04_00.0/%s/' % MY_ID
C2 = '/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007'
S2ID = 'formal-s20261007-v1'
EXIT = {'PASS': 0, 'FAIL': 10, 'NOT_READY': 20, 'HOLD': 30, 'ERROR': 40}
MISSING = '<not collected>'
TIME_KEYS = ('t', 't_ns', 'time_ns', 'perf_s', 'seq', 'time')
SEEDED = ('seed', 'python_state_sha256', 'numpy_state_sha256', 'torch_state_sha256')
AS_SEED2 = ('sampler_record', 'device', 'optimizer_resolved', 'trainer_resolved', 'gpu_bus_checked')
REFS = {}

sha = lambda b: hashlib.sha256(b).hexdigest()


class Damaged(Exception):
    def __init__(self, kind, why):
        super().__init__(why)
        self.kind, self.why = kind, why


class Reference(ValueError):
    pass


def observe(path):
    with open(path, 'rb') as f:
        data = f.read()
    REFS[path.replace(T5, '')] = sha(data)
    return data


def ref(path, want):
    data = observe(path)
    if sha(data) != want:
        raise Reference('reference %s is %s, not %s' % (path, sha(data), want))
    return data


def need(ok, what):
    if not ok:
        raise Reference('reference: ' + what)


def from_source(name, path, data):
    m = types.ModuleType(name)
    m.__file__ = path
    sys.modules[name] = m
    exec(compile(data, path, 'exec'), m.__dict__)
    return m


def load_lib():
    need(not os.path.exists(NO_BYTECODE), '%s exists' % NO_BYTECODE)
    L = from_source('cl417_lib', LIB, observe(LIB))
    reader, memo = L.keys_read_692_698, []

    def once():
        if not memo:
            memo.append(reader())
        return memo[0]

    L.keys_read_692_698 = once  # the same answer, parsed once
    return L


def canon(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, default=repr)


def config_bytes(doc):
    return (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')


# the methods of verify_31 and cl417_lib, computed here: no verdict rests on the copy in the library, which has no pinned SHA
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


def differing(want, got):
    a, b = leaves(want), leaves(got)
    keys = set(a) | set(b)
    return len(keys), sorted(k for k in keys if a.get(k) != b.get(k))


def keyset(keys):
    return frozenset(re.sub(r'\[\d+\]', '[i]', k) for k in keys)


def manifest(text):
    out = {}
    for ln in text.splitlines():
        if ln.strip():
            h, n = ln.split(None, 1)
            out[n.lstrip('*').strip()] = h
    return out


def here_doc(text, name):
    m = re.search(r"<<'%s'\n(.*?)^%s$" % (re.escape(name), re.escape(name)), text, re.S | re.M)
    need(m, 'no block ' + name)
    return m.group(1).splitlines()


def read_and_different(config_keys, read):
    hit = set()
    for key in config_keys:
        head, _, tail = key[len('.fields.'):].partition('.value')
        path = (head,) + tuple(p for p in re.split(r'\.|(?=\[i\])', tail) if p)
        if any(r[:len(path)] == path or path[:len(r)] == r for r in read):
            hit.add(head)
    return frozenset(hit)


def keys_read(train_entry):
    """Key paths read at train_entry.py:692-698, by the pinned CL521 reader, as cl417_lib does it."""
    M = from_source('cl417_reader_pinned', READER, ref(READER, READER_SHA))
    reader = M.Reader(M.ast.parse(train_entry))
    body = [s.test if isinstance(s, M.ast.If) else s for s in reader.funcs['run_inner'].body if 692 <= s.lineno <= 698]
    reader.scan('run_inner', body)
    need(reader.reads, 'the pinned reader found no key')
    return frozenset(reader.reads)


def job_rule_config(job_source, payload_path, payload_sha, job_path, job_sha):
    """The bytes the pinned job writes as the run's config; its main is not called."""
    path, keep = C + 'launch/job_formal_local.py', sys.argv
    sys.argv = [path, payload_path, payload_sha, job_path, job_sha]
    try:
        M = from_source('cl417_job_pinned', path, job_source)
    finally:
        sys.argv = keep
    return M.config_bytes(M.run_config(M.PAYLOAD['runs'][0], {'frozen_sha': M.JOB['frozen_sha']}))


def rows_jsonl(data):
    """Whole lines only: a line still being appended is not read."""
    rows = [json.loads(x) for x in data[:data.rfind(b'\n') + 1].decode('utf-8').split('\n') if x.strip()]
    if not all(isinstance(r, dict) for r in rows):
        raise ValueError('a row is not an object')
    return rows


def resolved(cfg):
    return {k: v['value'] for k, v in cfg['fields'].items() if isinstance(v, dict) and 'value' in v and v['value'] != '__PENDING_DECISION__'}


def cross_library(L, R):
    """Everything used from cl417_lib.py against the pinned files.  A difference ends the run with 40."""
    agree = lambda what, ok: need(ok, 'cl417_lib.%s differs from what the pinned files give' % what)
    probe = {'a': [], 'b': {}, 'c': [1, 1.0, True, None, {'d': '1'}]}
    for x in (probe, R.mx_cfg, R.cfg, R.mx_pl, R.pl):
        agree('leaves', L.leaves(x) == leaves(x))
    for want, got in ((R.mx_cfg, R.cfg), (R.mx_pl, R.pl)):
        agree('deep', L.deep(want, got) == differing(want, got))
    folded = ['.a[3].b', '.c[10][2]', '.d']
    agree('keyset', L.keyset(folded) == keyset(folded))
    agree('saved_blobs', L.saved_blobs() == R.SB)
    agree('entry_shas', L.entry_shas() == R.entry)
    agree('p1', L.p1()['M_Y'] == R.y)
    agree('keys_read_692_698', L.keys_read_692_698() == R.read)
    samples = [frozenset([k]) for k in sorted(keyset(leaves(R.cfg))) if k.startswith('.fields.')]
    samples += [R.config_keys, R.config_keys - {'.fields.exp_name.value'}, frozenset()]
    for keys in samples:
        agree('read_and_different', L.read_and_different(keys) == read_and_different(keys, R.read))

    agree('H', L.H == H)
    agree('MX_ID', L.MX_ID == R.mx_pl['runs'][0]['id'])
    agree('SMOKE_IDS', tuple(L.SMOKE_IDS) == tuple(R.smoke))
    agree('ENTRY_FILES', sorted(L.ENTRY_FILES) == R.names)
    agree('MX_PAYLOAD', L.MX_PAYLOAD == sha(R.SB['v2.payload']))
    agree('MX_CONFIG', L.MX_CONFIG == sha(R.SB['v2.config']))
    agree('MY_PAYLOAD', L.MY_PAYLOAD == R.deploy['job/job_payload.json'])
    agree('MY_JOB', L.MY_JOB == R.deploy['job/job.json'])
    agree('JOB_SHA', L.JOB_SHA == R.deploy['job_formal_local.py'])
    agree('ADDENDUM', L.ADDENDUM == R.deploy['frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'])
    agree('MY_CONFIG', L.MY_CONFIG == sha(R.cfg_bytes) and L.MY_CONFIG.startswith(MY_CONFIG_SHA8))
    agree('EVO', R.links == {'%s/data/h5_trainorder/%s/0.h5' % (IN, r): '%s/%s/0.h5' % (L.EVO, r) for r in R.y['roots']})
    agree('CONFIG_KEYS', L.CONFIG_KEYS == R.config_keys and len(R.config_keys) == 15)
    agree('PAYLOAD_KEYS', L.PAYLOAD_KEYS == R.payload_keys and len(R.payload_keys) == 17)
    two = frozenset(('exp_name', 'cache_path'))
    agree('READ_AND_DIFFERENT', L.READ_AND_DIFFERENT == two and read_and_different(R.config_keys, R.read) == two)


def references(L):
    R = types.SimpleNamespace()
    saved = ref(V31, V31_SHA).decode('utf-8', 'replace').splitlines()
    SB = R.SB = {}
    for ln in saved:
        if ln.startswith('BLOB|'):
            tag, digest, body = ln.split('|')[1:]
            SB[tag] = base64.b64decode(body)
            need(sha(SB[tag]) == digest, 'v31 blob ' + tag)
    sj = lambda tag: json.loads(SB[tag].decode('utf-8'))
    got = [ln.split('|', 1)[1] for ln in saved if ln.startswith('INTERP|')]
    need(len(got) == 1, 'v31 INTERP')
    R.interp = got[0]
    R.pyc = {p: (h, c) for h, c, p in (ln.split('|')[1:] for ln in saved if ln.startswith('PYC|'))}
    need(len(R.pyc) == 16, 'v31 has not 16 pyc')

    # the package
    ref(PKG_LIST, sha(''.join('%s *./%s\n' % (h, n) for n, h in PKG_LINES).encode('ascii')))
    pkg = {name: ref(P + name, PKG[name]) for name in PKG_USED}
    R.scripts = json.loads(pkg['SCRIPT_SHA256.json'].decode('utf-8'))
    R.arm_rel = '00000000_04_00.0/%s/start_241.sh' % MY_ID
    need(len(R.scripts) == 3 and R.scripts.get(R.arm_rel) == PKG['start_241_my_cl526.sh'], "the watcher's script pins")
    R.smoke = sorted(rel.split('/')[1] for rel in R.scripts if rel != R.arm_rel)
    R.installed = {n: PKG[n] for n in ('watch_241_v4.py', 'cpu_probe.py', 'SCRIPT_SHA256.json')}
    R.installed.update({'scripts/' + rel: h for rel, h in R.scripts.items()})
    block = here_doc(pkg['install_watch4_241.sh'].decode('utf-8'), 'INSTALLED_SHA_EOF')
    need({n: h for h, n in (ln.split(None, 1) for ln in block)} == R.installed, "the installer's six SHAs")
    watcher = pkg['watch_241_v4.py'].decode('utf-8')
    R.smoke_steps = int(re.search(r'^SMOKE_STEPS, SMOKE_TIMEOUT_S = (\d+),', watcher, re.M).group(1))
    need(int(re.search(r'^MIN_FREE = (\d+)', watcher, re.M).group(1)) == MIN_FREE, "the watcher's threshold")

    arm = pkg['start_241_my_cl526.sh'].decode('utf-8')
    block = re.search(r"DEPLOY_WANT=\$\(cat <<'SHA_EOF'\n(.*?)SHA_EOF", arm, re.S).group(1)
    R.deploy = {n: h for h, n in (ln.split(None, 1) for ln in block.splitlines())}
    R.members = [(n, sha(base64.b64decode(b))) for n, b in re.findall(r'base64 -d > "\$DDIR/([^"]+)" <<\'B64_EOF\'\n(.*?)B64_EOF', arm, re.S)]
    need(sorted(n for n, _ in R.members) == sorted(set(R.deploy) - {'frozen/frozen_h_manifest.jsonl'}), 'members of the start script')
    R.links = dict(ln.split() for ln in here_doc(arm, 'LINK_EOF') if ln.strip())
    need(len(R.links) == 20, 'links of the start script')
    R.rb_want = re.search(r'^RB_WANT="([^"]+)"$', arm, re.M).group(1)
    R.variant = re.search(r'"\$PRE/rebuild" (\w+) < /dev/null', arm).group(1)
    R.cpu_prefix = re.search(r'case "\$CPU" in "([^"]+)"\*\)', arm).group(1)
    need(R.cpu_prefix == 'ATEN_CPU_CAPABILITY=unset MKL_CBWR=unset cpu_capability=AVX2 torch=2.11.0+cu128 ', 'CPU state of the start script')

    # code
    R.names = sorted(n for n in R.deploy if n.endswith('.py') and n != 'job_formal_local.py')
    need(len(R.names) == 13, 'entry files of the start script')
    delivered = manifest(ref(CL117_MANIFEST, CL117_MANIFEST_SHA).decode('utf-8'))
    R.entry = {n: delivered['rev11/src/' + n] for n in R.names}
    need(all(R.deploy[n] == h for n, h in R.entry.items()), "CL117's manifest and the start script")
    R.code = dict(R.entry)
    R.code['job_formal_local.py'] = R.deploy['job_formal_local.py']
    job_source = ref(C + 'launch/job_formal_local.py', R.code['job_formal_local.py'])
    text = job_source.decode('utf-8')
    for n in R.names:
        data = ref(SRC + n, R.entry[n]).decode('utf-8')
        text += data
        if n == 'train_entry.py':
            train = data
    R.code_text = text
    lines = train.split('\n')
    m = re.fullmatch(r"BASE_DATASET_SHA256 = '([0-9a-f]{64})'", lines[63].strip())
    need(m, 'train_entry.py:64')
    need(lines[266].strip() == "shas = {'base_dataset.py': BASE_DATASET_SHA256}", 'train_entry.py:267')
    R.read = keys_read(train)

    # seed 2
    R.cl128 = manifest(ref(CL128 + 'SHA256SUMS_CL128.txt', CL128_MANIFEST_SHA).decode('utf-8'))
    rel = 'formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json'
    R.s2p = json.loads(ref(CL128 + rel, R.cl128[rel]).decode('utf-8'))
    c = R.s2p['common']
    pl_dir = c['site_pth_bindings']['purelib'] + '/'
    pairs = [(e['real_path'], e['sha256']) for e in c['approved_environment_exceptions']]
    pairs += [(c[k]['path'], c[k]['sha256']) for k in ('method_yaml', 'upstream_config_yaml')]
    pairs += [(pl_dir + n, h) for n, h in c['site_pth_bindings']['files'].items()]
    pairs += [(c['unitraj_root'] + '/' + n, h) for n, h in c['bound_source_sha256'].items()]
    pairs += [(pl_dir + n, h) for n, h in c['bound_import_sha256'].items()]
    R.bound = pairs
    R.source_want = dict(c['bound_source_sha256'])
    R.source_want['base_dataset.py'] = m.group(1)
    need(len(R.source_want) == 17, 'the source map has not 17 keys')

    # seed 2's start threshold, as pyc_gate.py derives it
    record = json.loads(ref(CL128 + 'evidence/start/run_record.json', R.cl128['evidence/start/run_record.json']).decode('utf-8'))
    need(record['stdout_sha256'] == R.cl128['evidence/start/stdout.txt'], 'seed-2 start record and manifest')
    out = ref(CL128 + 'evidence/start/stdout.txt', R.cl128['evidence/start/stdout.txt']).decode('utf-8', 'replace')
    dates = re.findall(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00)$', out, re.M)
    t_ns = [int(x) for x in re.findall(r'"t_ns": ?(\d+)', out)]
    need(dates and t_ns, 'no seed-2 server start evidence')
    epoch = lambda s: datetime.datetime.fromisoformat(s).timestamp()
    R.starts = {'send_time_lower_bound_pc': epoch(record['start']), 'start_script_date_241': epoch(dates[0]), 'job_earliest_t_ns_241': min(t_ns) / 1e9}
    R.threshold = min(R.starts.values())

    # list and data
    y = R.y = json.loads(ref(P1_RESULT, P1_SHA).decode('utf-8'))['arms']['M_Y']
    R.inputs = {'data/h5_trainorder/%s/file_list.pkl' % r: f['file_list_sha256'] for r, f in y['roots'].items()}
    R.inputs['frozen/frozen_h_manifest.jsonl'] = y['frozen_manifest_sha256']
    need(len(y['roots']) == 20 and R.deploy['frozen/frozen_h_manifest.jsonl'] == y['frozen_manifest_sha256'], "P1's M_Y arm and the start script")
    R.stat = {}
    for ln in ref(C + 'launch/h5_stat_243.txt', STAT243_SHA).decode('utf-8').splitlines():
        s, t, name = ln.split()
        R.stat[name.split('/')[0]] = (s, t)
    R.t8 = {x['root_id']: x['artifact_sha256'] for x in json.loads(ref(T5 + 'cl107_formal_v3/T8_ROOTS_V3.json', T8_SHA).decode('utf-8'))['roots']}

    # expected configuration, from M_X v2's saved one; the pinned launch bytes and the job's rule must give the same
    R.mx_cfg, R.mx_pl = sj('v2.config'), sj('v2.payload')
    R.app_sha, R.roots_sha = R.deploy['frozen/formal_application.json'], R.deploy['frozen/frozen_roots.json']
    R.cfg = L.my_config_expected(R.mx_cfg, y, R.app_sha, R.roots_sha)
    R.pl = L.my_payload_expected(R.mx_pl, y)
    launched = ref(OUT_MY + 'job_payload.json', R.deploy['job/job_payload.json'])
    ref(OUT_MY + 'job.json', R.deploy['job/job.json'])
    need(canon(R.pl) == canon(json.loads(launched.decode('utf-8'))), 'cl417_lib.my_payload_expected differs from the pinned launch payload')
    R.cfg_bytes = job_rule_config(job_source, OUT_MY + 'job_payload.json', R.deploy['job/job_payload.json'],
                                  OUT_MY + 'job.json', R.deploy['job/job.json'])
    need(config_bytes(R.cfg) == R.cfg_bytes, "cl417_lib.my_config_expected differs from the pinned job's rule")
    need(R.pl['corun']['min_free_mib'] == MIN_FREE and R.pl['corun']['bus_order'][0] == BUS, "the payload's threshold and card")
    R.config_keys = keyset(differing(R.mx_cfg, R.cfg)[1])
    R.payload_keys = keyset(differing(R.mx_pl, R.pl)[1])
    cross_library(L, R)
    R.s2_record = sj('s2.run_record')
    R.s2_absent = sorted(k for k in resolved(sj('s2.config')) if k not in R.s2_record['values'])

    def saved_events(tag):
        d = collections.defaultdict(list)
        for e in rows_jsonl(SB[tag]):
            d[e.get('kind')].append(e)
        return d

    R.s2_events, R.mx_events = saved_events('s2.events'), saved_events('v2.events')
    need(all(R.s2_events[k] for k in AS_SEED2 + ('trainer_kwargs', 'shuffle_trace')), "seed 2's saved events")
    need(len(R.mx_events['seeded']) == 1, "M_X v2's saved seeded event")
    R.mx_seeded = R.mx_events['seeded'][0]

    # 11-22's rebuild: read from the record, which has no pinned SHA; compared with what is pinned
    lines = observe(REBUILD).decode('utf-8').splitlines()

    def rebuilt(tag, run):
        got = [ln.split('|', 2)[2] for ln in lines if ln.startswith('%s|%s|' % (tag, run))]
        need(len(got) == 1, '%s|%s| lines of B.stdout.txt' % (tag, run))
        return got[0]

    for tag in ('DIAG', 'STATE_FILE', 'PARAM_FILE'):
        need(rebuilt(tag, 'my') == rebuilt(tag, 'mx_v2'), '%s of the two rebuilds in B.stdout.txt' % tag)
    R.diag = json.loads(rebuilt('DIAG', 'my'))
    R.state_file, R.param_file = rebuilt('STATE_FILE', 'my'), rebuilt('PARAM_FILE', 'my')
    rb = dict(x.split('=', 1) for x in R.rb_want.split(' '))
    need(R.state_file == rb['file_sha256'] and R.param_file == PARAM_FILE_SHA, "11-22 rebuild's files")
    for k in ('param_bytes_sha256', 'initial_model_state_sha256', 'cpu_capability', 'torch', 'num_threads'):
        need(str(R.diag.get(k, MISSING)) == rb[k], '11-22 rebuild and RB_WANT: ' + k)
    need(canon(R.diag.get('seeded')) == canon({k: R.mx_seeded[k] for k in SEEDED}), "11-22 rebuild and M_X v2's saved seeded event")
    need(R.diag['seeded']['torch_state_sha256'] == rb['seeded_torch_state_sha256'], '11-22 rebuild and RB_WANT: seeded torch state')
    need(R.diag.get('ATEN_CPU_CAPABILITY', MISSING) is None, '11-22 rebuild and the CPU state of the start script')
    need(R.diag.get('variant') == R.variant, "11-22 rebuild and the start script's variant")
    return R


# ---------------------------------------------------------------- the collector's output
FIELDS = {'HOST': 4, 'INTERP': 1, 'CARD': None, 'ARM': 2, 'WATCH': 3, 'JOB': 2, 'ENTRY': 1, 'PROC': 7, 'ENV_READ': 2, 'ENV': 2, 'OPENH5': 3,
          'ENT': 2, 'WENT': 2, 'PENT': 2, 'FILE': 6, 'LINK': 7, 'PYC': 3, 'PYC_CODE': 1, 'RUNS': 2, 'STEPS': 1, 'MANIFEST': 4, 'BLOB': 3,
          'HEAD': 3, 'ABSENT': 3, 'COLLECT_END': 1}
ONCE = ('HOST', 'INTERP', 'ARM', 'WATCH', 'JOB', 'PYC_CODE', 'RUNS', 'STEPS', 'COLLECT_END')
TAGS = ('state', 'watch.log', 'watch.err', 'watch.pid', 'watch.start_out', 'job.pid', 'terminal', 'mx.terminal', 'mx.seeded', 'config', 'payload', 'job',
        'application', 'frozen_roots', 'run_record', 'events', 'seal', 'start_gpu', 'cpu_probe', 'rebuild_out', 'lineage', 'jobout',
        's2.config', 's2.run_record', 's2.events')
HEX = re.compile(r'[0-9a-f]{64}')
NUM = re.compile(r'[0-9]+(\.[0-9]+)?')
INT = re.compile(r'[0-9]+')


def parse(raw):
    lines = [ln.rstrip('\r') for ln in raw.decode('utf-8', 'replace').split('\n')]
    if not any(ln.startswith('COLLECT_END|') for ln in lines):
        raise Damaged('incomplete', 'no COLLECT_END')
    S = types.SimpleNamespace(files={}, links={}, procs={}, vanished=[], envs=collections.defaultdict(dict), envread={}, openh5=[], ents=[],
                              wents=[], pents=[], cards=[], pycs={}, mans={}, blobs={}, absent_blob={}, absent=[], entries=[], one={})
    started = ended = False
    for i, line in enumerate(lines, 1):
        def bad(why):
            raise Damaged('unparsable', 'line %d: %s: %r' % (i, why, line[:200]))

        def put(table, key, value):
            if key in table:
                bad('a second line for %s' % key)
            table[key] = value

        m = re.match(r'([A-Z][A-Z0-9_]*)\|', line)
        if not m:
            if started and not ended and line:
                bad('no tag')
            continue
        tag, rest = m.group(1), line[m.end():]
        if ended:
            bad('after COLLECT_END')
        if tag not in FIELDS:
            bad('unknown tag')
        if not started and tag != 'HOST':
            bad('before HOST')
        started = True
        count = FIELDS[tag]
        p = rest.split('|') if count is None else rest.split('|', count - 1)
        if count is not None and len(p) != count:
            bad('%d fields, not %d' % (len(p), count))
        if tag in ONCE:
            put(S.one, tag, p)

        if tag == 'HOST':
            if not (INT.fullmatch(p[2]) and INT.fullmatch(p[3]) and int(p[3]) > 0):
                bad('btime or clk_tck')
        elif tag == 'CARD':
            S.cards.append(p)
        elif tag == 'WATCH':
            if p[0] not in ('absent', 'present') or p[2] not in ('alive', 'gone', 'no_pid', 'unreadable', 'absent'):
                bad('watcher state')
        elif tag == 'JOB':
            if p[1] not in ('alive', 'gone', 'unreadable', 'absent'):
                bad('job state')
        elif tag == 'ENTRY':
            if not INT.fullmatch(p[0]):
                bad('entry PID')
            S.entries.append(p[0])
        elif tag == 'PROC':
            if not INT.fullmatch(p[0]) or (p[3] and not INT.fullmatch(p[3])):
                bad('PID or start')
            row = {'owner': p[1], 'ppid': p[2], 'start': p[3], 'nice': p[4], 'exe': p[5], 'argv': p[6].rstrip('\t').split('\t')}
            if not p[1] or not p[3] or (not p[5] and not p[6].strip('\t')):
                S.vanished.append(dict(row, pid=p[0]))  # ended while it was being read
            else:
                put(S.procs, p[0], row)
        elif tag == 'ENV_READ':
            if p[1] not in ('read', 'unreadable'):
                bad('environment state')
            S.envread[p[0]] = p[1]
        elif tag == 'ENV':
            k, sep, v = p[1].partition('=')
            if not sep:
                bad('no =')
            S.envs[p[0]][k] = v
        elif tag == 'OPENH5':
            S.openh5.append(p)
        elif tag in ('ENT', 'WENT', 'PENT'):
            {'ENT': S.ents, 'WENT': S.wents, 'PENT': S.pents}[tag].append(tuple(p))
        elif tag == 'FILE':
            if not (HEX.fullmatch(p[0]) and INT.fullmatch(p[1]) and NUM.fullmatch(p[2]) and NUM.fullmatch(p[3])):
                bad('SHA, size or time')
            put(S.files, p[5], {'sha': p[0], 'size': int(p[1]), 'mtime': float(p[2]), 'ctime': float(p[3]), 'mode': p[4]})
        elif tag == 'LINK':
            if not (NUM.fullmatch(p[1]) and NUM.fullmatch(p[4])):
                bad('link time')
            put(S.links, p[6], {'target': p[0], 'lctime': float(p[1]), 'size': p[2], 'mtime': p[3], 'ctime': float(p[4]), 'ino': p[5]})
        elif tag == 'PYC':
            if not (HEX.fullmatch(p[0]) and NUM.fullmatch(p[1])):
                bad('SHA or time')
            put(S.pycs, p[2], (p[0], p[1]))
        elif tag == 'PYC_CODE':
            if p[0] != 'absent' and not INT.fullmatch(p[0].strip()):
                bad('count')
        elif tag == 'RUNS':
            if not (INT.fullmatch(p[0]) and INT.fullmatch(p[1])):
                bad('counts')
        elif tag == 'STEPS':
            if p[0] not in ('absent', 'unreadable') and not INT.fullmatch(p[0]):
                bad('count')
        elif tag == 'MANIFEST':
            if p[0] not in ('run', 'frozen'):
                bad('manifest name')
            put(S.mans, p[0], p[1:])
        elif tag in ('BLOB', 'HEAD'):
            try:
                data = base64.b64decode(p[2], validate=True)
            except ValueError:
                raise Damaged('damaged_blob', '%s: not base64' % p[0])
            if sha(data) != p[1]:
                raise Damaged('damaged_blob', '%s: SHA differs' % p[0])
            put(S.blobs, p[0], data)
        elif tag == 'ABSENT':
            if p[1] not in ('absent', 'unreadable'):
                bad('absence state')
            S.absent.append(p)
            what, _, name = p[0].partition(':')
            if what == 'event' and (name, p[1]) != ('mx.seeded', 'absent'):
                bad('absent event')
            if what in ('blob', 'event'):
                put(S.absent_blob, name, p[1])
        elif tag == 'COLLECT_END':
            ended = True

    lost = [t for t in ONCE if t not in S.one] + ['blob:' + t for t in TAGS if (t in S.blobs) == (t in S.absent_blob)]
    if lost:
        raise Damaged('unparsable', 'required lines missing or contradictory: %s' % lost)
    if S.one['ARM'] != [A, MY_ID]:
        raise Damaged('other_arm', "not M_Y's collector output: %r (mx-shape output gets no verdict)" % (S.one['ARM'],))

    pid, state = S.one['JOB']
    job = S.procs.get(pid)
    S.job = pid
    S.job_alive = bool(state == 'alive' and job and job['owner'] == OWNER and DD + '/job_formal_local.py' in job['argv'])
    S.entries = [e for e in S.entries if e in S.procs]
    S.entry = S.entries[0] if len(S.entries) == 1 else None
    S.kids = [p for p, v in S.procs.items() if v['ppid'] in S.entries]
    S.tree = set(S.entries) | set(S.kids)
    return S


def classify(S):
    """(HOLD or NOT_READY or None, [{kind, why}]).  Needs neither the library nor a reference."""
    phase, saved, broken = 'none', {}, None
    if 'state' in S.blobs:
        try:
            saved = json.loads(S.blobs['state'].decode('utf-8'))['my']
            phase = saved['phase']
            if not isinstance(phase, str):
                raise ValueError('phase is %r' % (phase,))
        except (ValueError, KeyError, TypeError) as exc:
            phase, saved, broken = 'unreadable', {}, repr(exc)
    elif S.absent_blob['state'] == 'unreadable':
        phase, broken = 'unreadable', 'state.json cannot be read'
    S.phase, S.saved = phase, saved

    holds = []
    add = lambda kind, why: holds.append({'kind': kind, 'why': why})
    if phase == 'held':
        add('phase_held', str(saved.get('why', 'no why saved')))
    alerts = {rel for _, rel in S.wents if rel.startswith('ALERT') and '/' not in rel}
    alerts |= {t[len('watch.alert.'):] for t in list(S.blobs) + list(S.absent_blob) if t.startswith('watch.alert.')}
    for name in sorted(alerts):
        body = S.blobs.get('watch.alert.' + name)
        add('alert', '%s: %s' % (name, '<not read>' if body is None else (body.decode('utf-8', 'replace').strip() or '<empty>')))
    there, pid, live = S.one['WATCH']
    if there == 'present' and live != 'alive' and phase != 'launched':
        err = S.blobs.get('watch.err', b'').decode('utf-8', 'replace').strip()[-400:]
        why = 'the watcher died or the install failed: pid %s %s, saved phase %s%s; watch.err: %s' % (
            pid, live, phase, ' (%s)' % broken if broken else '', err or '<empty or absent>')
        add('watcher_not_alive', why)
    if phase == 'launched':
        if not S.job_alive:
            add('job_not_alive', "phase launched, M_Y's job pid %s is %s" % tuple(S.one['JOB']))
        if 'terminal' in S.blobs or S.absent_blob.get('terminal') == 'unreadable' or any(rel == 'job/terminal.json' for _, rel in S.ents):
            body = S.blobs.get('terminal')
            add('arm_terminal', "phase launched, M_Y's job has a terminal record: %s" % ('<not read>' if body is None else body.decode('utf-8', 'replace').strip()[:600]))
    if holds:
        return 'HOLD', holds
    if broken:
        raise Damaged('state_unreadable', 'saved state unparsable: %s' % broken)

    if there == 'absent':
        return 'NOT_READY', [{'kind': 'watcher_not_installed', 'why': '%s is absent' % W}]
    if phase != 'launched':
        return 'NOT_READY', [{'kind': 'not_launched', 'why': 'saved phase %s, watcher %s' % (phase, live)}]

    # what exists and cannot be read is not "not yet"
    for tag in ('run_record', 'events'):
        if S.absent_blob.get(tag) == 'unreadable':
            raise Damaged(tag + '_unreadable', '%s exists and cannot be read' % tag)
    steps = S.one['STEPS'][0]
    if steps == 'unreadable':
        raise Damaged('step_log_unreadable', 'the step log exists and cannot be read')
    failed = sorted({p[0] for p in S.absent if p[1] == 'unreadable' and p[0] in ('entry', 'workers')})
    if failed:
        raise Damaged('process_list_unreadable', 'the process search failed for: %s' % failed)

    waiting = []
    wait = lambda kind, why: waiting.append({'kind': kind, 'why': why})
    if 'run_record' not in S.blobs:
        wait('no_run_record', 'no run record')
    try:
        events = rows_jsonl(S.blobs.get('events', b''))
    except ValueError as exc:
        raise Damaged('events_unparsable', 'run events unparsable: %r' % (exc,))
    if not any(e.get('kind') == 'device' for e in events):
        wait('no_device_event', 'no device event')
    if steps == 'absent' or int(steps) < 1:
        wait('no_step_row', 'step-log rows: %s' % steps)
    if not any(p[0] in S.tree for p in S.openh5):
        wait('no_open_h5', "no open H5 in the entry's tree")
    return ('NOT_READY', waiting) if waiting else (None, [])


# ---------------------------------------------------------------- checks
class Report:
    def __init__(self):
        self.results = []

    def check(self, cid, title, scope, fn):
        error = None
        try:
            n, bad = fn()
        except Exception as exc:
            n, bad, error = 0, [{'check_error': repr(exc)}], repr(exc)
        if n == 0 and not bad:
            bad = [{'compared': 'nothing'}]
        ok = not bad and n > 0
        self.results.append({'id': cid, 'title': title, 'pass': ok, 'compared': n, 'mismatches': bad, 'scope': scope, 'error': error})
        print('%s %-5s compared=%-5d mismatches=%-3d %s' % ('PASS' if ok else 'FAIL', cid, n, len(bad), title))
        print('      scope: %s' % scope)
        for b in bad:
            print('      ! %s' % json.dumps(b, ensure_ascii=False, sort_keys=True, default=repr))

    def info(self, cid, title, fn):
        try:
            data = fn()
        except Exception as exc:
            data = 'not shown: %r' % (exc,)
        self.results.append({'id': cid, 'title': title, 'pass': None, 'data': data})
        print('INFO %-5s %s: %s' % (cid, title, json.dumps(data, ensure_ascii=False, default=repr)))


def same(pairs):
    """Type-strict; a value that was not collected equals nothing, also not another one that was not collected."""
    bad = [{'item': n, 'expected': w, 'found': g} for n, w, g in pairs if w == MISSING or g == MISSING or canon(w) != canon(g)]
    return len(pairs), bad


def run_checks(L, R, S, rep):
    Y = MY_ID
    roots = [r['root_id'] for r in R.pl['roots']]
    btime, hz = int(S.one['HOST'][2]), int(S.one['HOST'][3])
    pstart = lambda pid: btime + int(S.procs[pid]['start']) / hz
    cfg_path = DD + '/configs/%s.json' % Y

    def fsha(path):
        return S.files.get(path, {}).get('sha', MISSING)

    def bsha(tag):
        return sha(S.blobs[tag]) if tag in S.blobs else MISSING

    def blob(tag):
        if tag not in S.blobs:
            raise KeyError('%s was not collected (%s)' % (tag, S.absent_blob.get(tag)))
        return S.blobs[tag]

    def J(tag):
        return json.loads(blob(tag).decode('utf-8'))

    def saved(tag):
        return json.loads(R.SB[tag].decode('utf-8'))

    def deep(want, got, **more):
        a, b = leaves(want), leaves(got)
        keys = set(a) | set(b)
        return len(keys), [dict(more, key=k, expected=a.get(k, '<absent>'), found=b.get(k, '<absent>')) for k in sorted(keys) if a.get(k) != b.get(k)]

    def both(*parts):
        return sum(n for n, _ in parts), [x for _, bad in parts for x in bad]

    def events():
        d = collections.defaultdict(list)
        for e in rows_jsonl(blob('events')):
            d[e.get('kind')].append(e)
        return d

    def keys_equal(want, found):
        return len(want | found), [{'key': k, 'expected': k in want, 'found': k in found} for k in sorted(want ^ found)]

    print('== P. package, watcher, M_X now')

    def p1():
        files = set(R.installed) | {'watch.out', 'watch.err', 'watch.pid', 'watch.log', 'state.json', 'state.json.tmp'}
        files |= {'start_%s.out' % r for r in [Y] + R.smoke}
        dirs = {'scripts', 'scripts/00000000_04_00.0'} | {'scripts/00000000_04_00.0/%s' % r for r in [Y] + R.smoke}
        n, bad = same([(rel, h, fsha(W + '/' + rel)) for rel, h in sorted(R.installed.items())])
        bad += [{'unexpected_in_watch4': rel, 'type': t} for t, rel in S.wents if not (t == 'f' and rel in files or t == 'd' and rel in dirs)]
        return n + len(S.wents), bad

    rep.check('P1', 'the installed files = the package, nothing unexpected', 'six SHAs and every entry under watch4', p1)

    def p2():
        rows = rows_jsonl(blob('watch.log'))
        at = lambda kind, **kv: [i for i, r in enumerate(rows) if r.get('event') == kind and all(r.get(k) == v for k, v in kv.items())]
        row = lambda idx: rows[idx[0]] if idx else {}
        i_start, i_ended, i_passed = at('watch_start'), at('mx_ended'), at('smoke_passed')
        i_arm, i_done = at('start_script', run_id=Y), at('arm_launched')
        start, ended, passed, arm, done = row(i_start), row(i_ended), row(i_passed), row(i_arm), row(i_done)
        stops = [r for r in rows if r.get('event') == 'smoke_stopped']
        peak, steps = passed.get('peak_used_mib'), passed.get('steps')
        order = [x[0] if x else -1 for x in (i_start, i_ended, i_passed, i_arm, i_done)]
        out = blob('watch.start_out').decode('utf-8').split('\n--- stderr\n')[0].splitlines()
        st = J('state')['my']
        return same([
            ('watch_start records', 1, len(i_start)), ('version', 'v4', start.get('version')),
            ('watcher pid = watch.pid', blob('watch.pid').decode('ascii').strip(), str(start.get('pid'))),
            ('mx_ended records', 1, len(i_ended)), ('mx_ended state', 'completed_finished', ended.get('state')),
            ('smoke_passed records', 1, len(i_passed)), ('smoke arm', 'my', passed.get('arm')), ('smoke bus', BUS, passed.get('bus')),
            ('smoke steps %r >= %d' % (steps, R.smoke_steps), True, type(steps) is int and steps >= R.smoke_steps),
            ('smoke peak %r <= %d' % (peak, MIN_FREE), True, type(peak) is int and peak <= MIN_FREE),
            ('smoke processes left', [], stops[-1].get('left') if stops else MISSING), ('smoke stopped clean', True, st.get('smoke_stopped_clean')),
            ('arm start_script records', 1, len(i_arm)), ('arm start rc', 0, arm.get('rc')), ('arm start stops', [], arm.get('stops')),
            ('arm start script', R.arm_rel, arm.get('script')), ('arm start bus', BUS, arm.get('bus')),
            ('arm start pid = job.pid', S.job, str(arm.get('job_pid'))),
            ('arm_launched records', 1, len(i_done)), ('arm_launched arm', 'my', done.get('arm')), ('arm_launched bus', BUS, done.get('bus')),
            ('arm_launched pid = job.pid', S.job, str(done.get('job_pid'))), ('job.pid', blob('job.pid').decode('ascii').strip(), S.job),
            ('saved job pid = job.pid', S.job, str(st.get('job_pid'))), ('saved run id', Y, st.get('run_id')),
            ('start output job_pid', [S.job], [x.split('=', 1)[1] for x in out if x.startswith('job_pid=')]),
            ('start output stops', [], [x for x in out if x.startswith('STOP')]),
            ('order: start, mx_ended, smoke_passed, start script, launched', True, -1 not in order and order == sorted(order)),
            ('hold records', 0, len(at('mx_not_successful')))])

    rep.check('P2', 'watcher v4: M_X finished, smoke passed, the arm started and launched as logged', "watch.log, the saved state and the start script's output", p2)

    def p3():
        now, was = J('mx.terminal'), J('state')['my'].get('mx_terminal')
        result = now.get('result') if isinstance(now.get('result'), dict) else {}
        return both(same([('state', 'completed_finished', now.get('state')), ('result.terminal_state', 'finished', result.get('terminal_state'))]),
                    deep(was, now))

    rep.check('P3', "M_X's terminal record now = successful, and the one the watcher saw", 'every leaf', p3)

    print('== A. code')
    rep.check('A1', 'deployed entry files = CL117 delivered rev11', 'the 13 files by SHA',
              lambda: same([(n, R.entry[n], fsha(DD + '/' + n)) for n in R.names]))
    rep.check('A2', 'deployed entry files = entry_code_sha256 of the seed-2 payload', 'the 13 files by SHA',
              lambda: same([(n, R.s2p['common']['entry_code_sha256'].get(n), fsha(DD + '/' + n)) for n in R.names]))
    rep.check('A3', 'deployed entry + job files = the files seed 2 has on 241', '14 named files on both sides',
              lambda: same([(n, fsha(C2 + '/' + n), fsha(DD + '/' + n)) for n in R.names + ['job_formal_local.py']]))
    rep.check('A4', 'job wrapper = CL128 manifest; addendum = signed SHA', 'two files', lambda: same([
        ('job vs manifest', R.cl128['formal_241_corun/job_formal_local.py'], fsha(DD + '/job_formal_local.py')),
        ('job vs reported', L.JOB_SHA, fsha(DD + '/job_formal_local.py')),
        ('addendum', L.ADDENDUM, fsha(DD + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'))]))
    rep.check('A5', "deployed files = bytes and SHA list inside the package's start script fd95500e", 'embedded members and DEPLOY_WANT',
              lambda: same([(n, h, fsha(DD + '/' + n)) for n, h in R.members] + [('DEPLOY_WANT ' + n, h, fsha(DD + '/' + n)) for n, h in sorted(R.deploy.items())]))

    def a6():
        py_want = sorted(R.names + ['job_formal_local.py'])
        files = set(R.deploy) | {'job/job.out', 'job/job.err', 'job/job.pid', 'job/start_gpu.txt', 'configs/%s.json' % Y, 'logs/%s.stdout' % Y, 'logs/%s.stderr' % Y}
        dirs = {'configs', 'control', 'frozen', 'job', 'logs'}
        bad = [{'entry': [t, rel]} for t, rel in S.ents if t not in ('f', 'd') or rel.endswith('.pyc')]
        bad += [{'control_not_empty': rel} for t, rel in S.ents if rel.startswith('control/')]
        bad += [{'unexpected': [t, rel]} for t, rel in S.ents if t == 'f' and rel not in files or t == 'd' and rel not in dirs]
        have = set(S.ents)
        bad += [{'missing': [t, rel]} for t, rel in sorted([('f', x) for x in files] + [('d', x) for x in dirs]) if (t, rel) not in have]
        got = sorted(rel for _, rel in S.ents if rel.endswith('.py'))
        if got != py_want:
            bad.append({'py_files': got, 'expected': py_want})
        if S.one['PYC_CODE'][0].strip() != '0':
            bad.append({'pyc_in_deploy_dir': S.one['PYC_CODE'][0]})
        return len(S.ents), bad

    rep.check('A6', 'deploy directory holds nothing else; the control folder is empty', 'every entry of the deploy directory', a6)
    out = 'formal_241_corun/out/formal-s20261007-v1/'
    rep.check('A7', 'seed 2 on 241 still holds its delivered artifacts', 'five named files', lambda: same([
        ('payload', R.cl128[out + 'job_payload.00000000_04_00.0.json'], fsha(C2 + '/job/job_payload.json')),
        ('job.json', R.cl128[out + 'job.00000000_04_00.0.json'], fsha(C2 + '/job/job.json')),
        ('application', R.cl128[out + 'formal_application.json'], fsha(C2 + '/frozen/formal_application.json')),
        ('frozen_roots', R.cl128[out + 'frozen_roots.json'], fsha(C2 + '/frozen/frozen_roots.json')),
        ('config', sha(R.SB['s2.config']), fsha(C2 + '/configs/%s.json' % S2ID))]))
    rep.check('A8', 'UniTraj source, yaml, bound imports, pth, exceptions = seed-2 SHAs', 'the bound paths by name',
              lambda: same([(p, h, fsha(p)) for p, h in R.bound]))

    print('== B. configuration')

    def found_config_keys():
        return keyset(differing(R.mx_cfg, J('config'))[1])

    rep.check('B1', "effective config = M_X v2's + the arm substitutions, every leaf; file = 82bffb1a", "reference: v31's saved M_X v2 config", lambda: both(
        deep(R.cfg, J('config')), same([('config file', L.MY_CONFIG, fsha(cfg_path)), ('config blob', L.MY_CONFIG, bsha('config'))])))
    rep.check('B1k', 'config keys that differ from M_X v2 = the 15 listed', 'key sets, indices folded', lambda: keys_equal(L.CONFIG_KEYS, found_config_keys()))

    def b1r():
        keys = frozenset(k for k in found_config_keys() if k.startswith('.fields.'))
        own, lib = read_and_different(keys, R.read), L.read_and_different(keys)
        bad = keys_equal(L.READ_AND_DIFFERENT, own)[1]
        if own != lib:
            bad.append({'cl417_lib_disagrees': sorted(lib), 'pinned_reader': sorted(own)})
        return len(R.read), bad

    rep.check('B1r', 'differing config keys read at lines 692-698 = exp_name, cache_path',
              'the pinned CL521 reader on train_entry.py, also through L.read_and_different; compared = key paths read', b1r)
    rep.check('B2', "job payload = M_X v2's + the arm substitutions, every leaf", "reference: v31's saved M_X v2 payload", lambda: deep(R.pl, J('payload')))
    rep.check('B2k', 'payload keys that differ from M_X v2 = the 17 listed', 'key sets, indices folded',
              lambda: keys_equal(L.PAYLOAD_KEYS, keyset(differing(R.mx_pl, J('payload'))[1])))

    def b3():
        a = saved('v2.application')
        a['runs'][0].update(run_identity=Y, output_dir=A + '/runtime/' + Y)
        a['runs'][0]['controlled_stop']['control_path'] = DD + '/control/%s.stop_request.json' % Y
        return deep(a, J('application'))

    rep.check('B3', "formal application = M_X v2's + identity and paths", 'every leaf', b3)

    def b4():
        fr = saved('v2.frozen_roots')
        for r in fr['roots']:
            r['file_list_sha256'] = R.y['roots'][r['root_id']]['file_list_sha256']
            r['acceptance']['basis']['path'] = DD + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'
        return deep(fr, J('frozen_roots'))

    rep.check('B4', "frozen root record = M_X v2's + filtered list SHAs and path", 'every leaf', b4)

    def b5():
        jj = saved('v2.job')
        jj['job_payload_sha256'] = L.MY_PAYLOAD
        jj['frozen_sha'] = {'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': L.ADDENDUM, 'formal_application.json': R.app_sha,
                            'frozen_h_manifest.jsonl': R.y['frozen_manifest_sha256'], 'frozen_roots.json': R.roots_sha}
        return deep(jj, J('job'))

    rep.check('B5', "job.json binds exactly M_Y's files", "M_X v2's + the arm substitutions, every leaf", b5)
    toks = ["'bus_order'", "'fallback_bus'", "'gpu_bus_allowed'", "'local_budget_basis'", "'rulings'", "'start_record'", "'cl417'", "['corun']['ruling']"]
    rep.check('B7', 'record/wording payload keys are read by neither the job nor the entry', 'literal key search in 14 pinned files, which are the deployed ones by SHA',
              lambda: same([(t, 0, R.code_text.count(t)) for t in toks] + [('searched = deployed ' + n, h, fsha(DD + '/' + n)) for n, h in sorted(R.code.items())]))
    rep.check('B8', 'payload and job.json SHAs as pinned', 'file and transferred bytes', lambda: same([
        ('payload file', L.MY_PAYLOAD, fsha(DD + '/job/job_payload.json')), ('payload blob', L.MY_PAYLOAD, bsha('payload')),
        ('job.json file', L.MY_JOB, fsha(DD + '/job/job.json')), ('job.json blob', L.MY_JOB, bsha('job'))]))

    print('== C. training list and data')

    def c1():
        pairs = [(rid, f['file_list_sha256'], fsha('%s/data/h5_trainorder/%s/file_list.pkl' % (IN, rid))) for rid, f in sorted(R.y['roots'].items())]
        pairs += [('inputs manifest', R.y['frozen_manifest_sha256'], fsha(IN + '/frozen/frozen_h_manifest.jsonl')),
                  ('deployed manifest', R.y['frozen_manifest_sha256'], fsha(DD + '/frozen/frozen_h_manifest.jsonl')),
                  ('seal blob', SEAL_MY, bsha('seal')), ('seal file', SEAL_MY, fsha(H + '/ctl/SEAL_my_inputs.sha256'))]
        return same(pairs)

    rep.check('C1', "20 filtered lists + manifest = P1/P2 sealed result, M_Y; seal as registered", 'SHA of each file', c1)

    def c2():
        got = {'./' + p[len(IN) + 1:]: v['sha'] for p, v in S.files.items() if p.startswith(IN + '/')}
        seal = manifest(blob('seal').decode('utf-8'))
        return same([(k, seal.get(k, '<not in seal>'), got.get(k, MISSING)) for k in sorted(set(seal) | set(got))])

    rep.check('C2', 'input files = stage A seal, no file more or less', 'every regular file under the inputs', c2)

    def c3():
        pairs = []
        for rid in sorted(R.y['roots']):
            path = '%s/data/h5_trainorder/%s/0.h5' % (IN, rid)
            ln = S.links.get(path, {})
            pairs += [(rid + ' target', R.links[path], ln.get('target', MISSING)), (rid + ' size', R.stat[rid][0], ln.get('size', MISSING)),
                      (rid + ' mtime', R.stat[rid][1], ln.get('mtime', MISSING))]
        pairs.append(('link count', 20, len(S.links)))
        return same(pairs)

    rep.check('C3', '20 links point at evo; size + mtime = 243 originals', 'stat through each link', c3)

    def c4():
        got = J('config')['fields']['train_roots']['value']
        return same([(r['root_id'], R.t8.get(r['root_id']), r['artifact_sha256']) for r in got] + [('root ids', roots, [r['root_id'] for r in got])])

    rep.check('C4', 'root artifact SHAs in the config = formal root table', 'the 481 GB were hashed by the entry at start; not hashed again now, see D3', c4)

    def c5():
        wanted = {'%s/data/h5_trainorder/%s/0.h5' % (IN, rid) for rid in roots}
        ino = {v['ino'] for p, v in S.links.items() if p in wanted}
        return len(S.openh5), [{'pid': p[0], 'ino': p[1], 'opened': p[2]} for p in S.openh5 if p[1] not in ino]

    rep.check('C5', 'every .h5 open in an M_Y process is one of the 20 bound files (device:inode)', 'one snapshot of the job, the entry and the loader workers', c5)

    print('== D. the running processes')

    def d1():
        jp = S.procs[S.job]
        ep = S.procs[S.entry] if S.entry else {}
        py = R.pl['interpreter']
        return same([
            ('entry processes', 1, len(S.entries)),
            ('job argv', [py, '-B', '-I', '-S', DD + '/job_formal_local.py', DD + '/job/job_payload.json', L.MY_PAYLOAD, DD + '/job/job.json', L.MY_JOB], jp['argv']),
            ('entry argv', [py, '-B', DD + '/train_entry.py', '--mode', 'train', '--config', cfg_path, '--config-sha256', L.MY_CONFIG], ep.get('argv', MISSING)),
            ('config file sha', L.MY_CONFIG, fsha(cfg_path)), ('interpreter link', R.interp, S.one['INTERP'][0]),
            ('job exe', R.interp, jp['exe']), ('entry exe', R.interp, ep.get('exe', MISSING)), ('entry parent', S.job, ep.get('ppid', MISSING)),
            ('owners', [OWNER, OWNER], [jp['owner'], ep.get('owner')]), ('nice', ['0', '0'], [jp['nice'], ep.get('nice')])])

    rep.check('D1', 'job and entry: command lines, executable, parentage, priority 0 bind these bytes', 'one snapshot', d1)

    def d2():
        want = dict(R.s2p['runs'][0]['env'])
        cpu = ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')
        for k in cpu:
            want[k] = None
        pids = S.entries + S.kids
        pairs = [('loader workers compared > 0', True, len(S.kids) > 0)]
        pairs += [('%s environ' % p, 'read', S.envread.get(p, MISSING)) for p in [S.job] + pids]
        pairs += [('%s %s' % (p, k), v, S.envs[p].get(k)) for p in pids for k, v in sorted(want.items())]
        pairs += [('job %s' % k, None, S.envs[S.job].get(k)) for k in cpu]
        return same(pairs)

    rep.check('D2', 'environment of entry and loader workers = seed-2 bound; the job has both CPU variables unset',
              'only the bound variables were read; one snapshot, which must hold at least one loader worker', d2)

    job_start = pstart(S.job) if S.job in S.procs else None
    entry_start = pstart(S.entry) if S.entry else None

    def d3():
        limit = job_start + CLOCK_MARGIN_S
        bound = {p for p, _ in R.bound}
        watch = bound | {DD + '/' + n for n in R.deploy} | {IN + '/' + n for n in R.inputs} | {W + '/scripts/' + R.arm_rel, W + '/cpu_probe.py'}
        watch |= {p for p in S.files if p.startswith(IN + '/') or p.startswith(DD + '/') and (p.endswith('.py') or p.startswith(DD + '/frozen/'))}
        bad = []
        for p in sorted(watch):
            if p not in S.files:
                bad.append({'not_collected': p})
            elif S.files[p]['ctime'] > limit:
                bad.append({'file': p, 'ctime': S.files[p]['ctime'], 'limit': limit})
        links = set(R.links) | set(S.links)
        for p in sorted(links):
            v = S.links.get(p)
            if not v:
                bad.append({'link_not_collected': p})
            elif v['lctime'] > limit or v['ctime'] > limit:
                bad.append({'link_or_target_changed_after_start': p, 'ctime': max(v['lctime'], v['ctime']), 'limit': limit})
        for p in sorted(R.pyc):
            if p not in S.pycs:
                bad.append({'pyc_not_collected': p})
            elif float(S.pycs[p][1]) > limit:
                bad.append({'pyc': p, 'ctime': S.pycs[p][1], 'limit': limit})
        cf = S.files.get(cfg_path)
        if not cf or entry_start is None or cf['ctime'] > entry_start + CLOCK_MARGIN_S:
            bad.append({'config_changed_after_entry_start': cf, 'entry_start': entry_start})
        return len(watch) + 2 * len(links) + len(R.pyc) + 1, bad

    rep.check('D3', 'code, config, lists, bound sources, links, H5, installed arm script and probe, 16 pyc unchanged since the start (ctime)',
              'ctime <= start + %.0f s; job start epoch %r, entry start epoch %r' % (CLOCK_MARGIN_S, job_start, entry_start), d3)

    def d4():
        rec, lin = J('run_record'), J('lineage')
        got = rec['source_sha256']
        pairs = [('config_file_sha256', L.MY_CONFIG, rec['config_file_sha256']), ('seed', SEED, rec['seed']), ('run_identity', Y, rec['run_identity'])]
        pairs += [('source_sha256 ' + k, R.source_want.get(k, '<not registered>'), got.get(k, MISSING)) for k in sorted(set(R.source_want) | set(got))]
        pairs += [('source_sha256 keys', 17, len(got)), ('lineage kind', 'run_start', lin['kind']), ('lineage root', Y, lin['root_id']),
                  ('lineage binding', rec['binding_config_sha256'], lin['binding_config_sha256'])]
        return same(pairs)

    rep.check('D4', "the entry's own run record binds the same config, sources and lineage",
              "reference: seed-2 bound sources + train_entry.py:64's constant, 17 keys (train_entry.py:267)", d4)

    def d5():
        values = J('run_record')['values']
        filled = resolved(R.cfg)
        pairs = [(k, v, values[k]) for k, v in sorted(filled.items()) if k in values]
        pairs.append(('fields not resolved, same set as seed 2', R.s2_absent, sorted(k for k in filled if k not in values)))
        return same(pairs)

    rep.check('D5', 'values the running entry resolved = the expected config, field by field', 'every filled field', d5)

    def d6():
        rec = J('run_record')
        parts = [deep(R.s2_record[k], rec[k], part=k) for k in ('packages', 'python_version', 'interpreter', 'env_whitelist', 'source_sha256', 'platform')]
        parts.append(same([('seed-2 run record on 241 = saved 11-22', sha(R.SB['s2.run_record']), bsha('s2.run_record'))]))
        return both(*parts)

    rep.check('D6', 'software seen by the entry = seed-2 run record (packages, Python, interpreter, env, sources, platform)', "reference: v31's saved seed-2 record", d6)
    bare = lambda e: {k: v for k, v in e.items() if k not in TIME_KEYS}

    def kwargs(e):
        d = copy.deepcopy(bare(e))
        d['kwargs'].pop('default_root_dir', None)
        return d

    def d7():
        ev = events()
        parts = [deep([bare(e) for e in R.s2_events[k]], [bare(e) for e in ev[k]], event=k) for k in AS_SEED2]
        parts.append(deep([kwargs(e) for e in R.s2_events['trainer_kwargs']], [kwargs(e) for e in ev['trainer_kwargs']], event='trainer_kwargs'))
        parts.append(same([('seed-2 events on 241 = saved 11-22', sha(R.SB['s2.events']), bsha('s2.events'))]))
        return both(*parts)

    rep.check('D7', 'sampler, device, optimizer, trainer as resolved = seed 2', 'all keys except times and the trainer output dir; seeded is D7s', d7)

    def d7s():
        got = events()['seeded']
        first = got[0] if got else {}
        pairs = [('seeded events', 1, len(got))]
        pairs += [(k, R.mx_seeded[k], first.get(k, MISSING)) for k in SEEDED]
        pairs.append(('registered seed', SEED, first.get('seed', MISSING)))
        now = J('mx.seeded') if 'mx.seeded' in S.blobs else {}
        pairs.append(('M_X present seeded event collected', True, 'mx.seeded' in S.blobs))
        return both(same(pairs), deep(R.mx_seeded, now, event='M_X present seeded'))

    rep.check('D7s', "seeded: seed and three state digests = M_X v2's", "reference: v31's saved event; M_X's present event is compared to it", d7s)

    def d8():
        ev, lin = events(), J('lineage')
        trace = ev['shuffle_trace'][0] if ev['shuffle_trace'] else {}
        built = ev['dataset_built'][0] if ev['dataset_built'] else {}
        seeded = ev['seeded'][0] if ev['seeded'] else {}
        run, frozen = S.mans.get('run', [MISSING] * 3), S.mans.get('frozen', [MISSING] * 3)
        digest = lambda v: v if HEX.fullmatch(v) else MISSING
        N, before = str(R.y['N']), trace.get('numpy_state_before_build', MISSING)
        return same([
            ('samples', R.y['N'], built.get('samples', MISSING)), ('trace problems', [], trace.get('problems', MISSING)),
            ('lengths per root, in root order', [R.y['roots'][r]['h_count'] for r in roots], [x.get('length') for x in trace.get('calls') or []]),
            ('seed', SEED, seeded.get('seed', MISSING)), ('numpy state before build', seeded.get('numpy_state_sha256', MISSING), before),
            ('same numpy state as seed 2', R.s2_events['shuffle_trace'][0]['numpy_state_before_build'], before),
            ('no reseed', 0, len(ev['data_order_seeded'])), ('no exception or failure event', 0, len(ev['exception']) + len(ev['run_failed'])),
            ('manifest sha event = file', built.get('manifest_sha256', MISSING), digest(run[0])),
            ('manifest sha lineage = file', lin.get('manifest_sha256', MISSING), digest(run[0])),
            ('frozen manifest = P1', R.y['frozen_manifest_sha256'], digest(frozen[0])),
            ('loaded lines', N, run[1]), ('frozen lines', N, frozen[1]),
            ('loaded set = frozen set (sorted SHA)', digest(frozen[2]), digest(run[2])), ('run records found', ['1', '1'], S.one['RUNS'])])

    rep.check('D8', 'the set of samples really loaded = the filtered list; seed and numpy state as registered', 'a set and a count, not an order', d8)

    line1 = re.compile(r'min_free_mib=(\d+) gpu1 bus=(\S+) used_mib=(\d+) total_mib=(\d+) free_mib=(-?\d+) compute_apps=(\d+) mps=(\d+) picked_bus=(\S+) reason=(\S+)')
    line2 = re.compile(r'cl526_cpu inherited_ATEN_CPU_CAPABILITY=(unset|set:.*?) inherited_MKL_CBWR=(unset|set:.*?) at_entry: (.*)')

    def d9():
        text = blob('start_gpu').decode('utf-8')
        lines = text.split('\n')
        pairs = [('ends with a newline', True, text.endswith('\n'))]
        lines = lines[:-1] if text.endswith('\n') else lines
        pairs.append(('lines', 3, len(lines)))
        lines += [''] * (3 - len(lines))
        m = line1.fullmatch(lines[0])
        pairs.append(('line 1 form', True, bool(m)))
        if m:
            threshold, seen, used, total, free, _, mps, picked, reason = m.groups()
            qualified = int(total) - int(used) >= MIN_FREE and int(mps) == 0
            pairs += [('threshold', str(MIN_FREE), threshold), ('bus', BUS, seen),
                      ('picked bus', BUS, picked), ('free = total - used', str(int(total) - int(used)), free),
                      ('reason by the v3 rule', 'qualified' if qualified else 'none_qualified_bound_first_card_job_waits', reason)]
        pairs.append(('collected payload min_free_mib', MIN_FREE, (J('payload').get('corun') or {}).get('min_free_mib', MISSING)))
        m = line2.fullmatch(lines[1])
        pairs += [('line 2 form', True, bool(m)), ('state at entry', R.cpu_prefix + 'interpreter=' + R.interp, m.group(3) if m else MISSING),
                  ('line 3', 'cl526_rebuild ' + R.rb_want, lines[2]),
                  ('cpu_probe.txt = line 2', lines[1] + '\n', blob('cpu_probe').decode('utf-8'))]
        first = json.loads(blob('jobout').decode('utf-8').split('\n')[0])
        pairs += [('job.out first section', 'job_start', first.get('section')), ('job.out pid', S.job, str(first.get('pid'))),
                  ('job_start.start_gpu = the file', text, first.get('start_gpu', MISSING))]
        return same(pairs)

    rep.check('D9', 'start record: card, CPU dispatch state and rebuild, recorded before the entry', 'three lines, job.out, the collected payload and prestart/cpu_probe.txt', d9)

    def d10():
        found = [ln[5:] for ln in blob('rebuild_out').decode('utf-8', 'replace').split('\n') if ln.startswith('DIAG ')]
        parts = [same([('DIAG lines', 1, len(found)),
                       ('state file', R.state_file, fsha(PRE + '/rebuild/nocuda/initial_model_state.pt')),
                       ('param_sha file', R.param_file, fsha(PRE + '/rebuild/nocuda/param_sha.json'))])]
        parts.append(deep(R.diag, json.loads(found[0]) if found else {}))
        return both(*parts)

    rep.check('D10', "pre-start rebuild = 11-22's",
              "every leaf of the DIAG object; two files by SHA; B.stdout.txt has no pinned SHA, so mkl and torch_state_after_model rest on that file alone", d10)

    def d11():
        pairs = []
        for p in sorted(set(R.pyc) | set(S.pycs)):
            want, got = R.pyc.get(p, (MISSING, MISSING)), S.pycs.get(p, (MISSING, MISSING))
            earlier = float(got[1]) < R.threshold if got[1] != MISSING else MISSING
            pairs += [(p + ' sha', want[0], got[0]), (p + ' ctime', want[1], got[1]), (p + " earlier than seed 2's start", True, earlier)]
        return same(pairs)

    rep.check('D11', "the 16 pyc: SHA and ctime as saved 11-22, each earlier than seed 2's start",
              'named paths; files added to those directories since are not visible (no directory search); threshold epoch %.3f' % R.threshold, d11)

    print('== INFO, no verdict')

    def start_record():
        lines = blob('start_gpu').decode('utf-8').split('\n')
        a, b = line1.fullmatch(lines[0]), line2.fullmatch(lines[1]) if len(lines) > 1 else None
        return {'reason': a.group(9) if a else None, 'inherited_ATEN_CPU_CAPABILITY': b.group(1) if b else None,
                'inherited_MKL_CBWR': b.group(2) if b else None, 'lines': lines}

    def record_parts():
        rec = J('run_record')
        return {k: len(differing(R.s2_record.get(k), rec.get(k))[1]) for k in ('launch_record', 'startup', 'import_report', 'reservation')}

    rep.info('I1', 'cards and driver now', lambda: S.cards)
    rep.info('I2', 'start record: reason and inherited CPU variables', start_record)
    rep.info('I3', "the watcher's saved state, without M_X's record", lambda: {k: v for k, v in S.saved.items() if k != 'mx_terminal'})
    rep.info('I4', 'watch.err', lambda: S.blobs.get('watch.err', b'<absent>').decode('utf-8', 'replace')[-1000:])
    rep.info('I5', 'config keys that differ from M_X v2', lambda: sorted(found_config_keys()))
    rep.info('I6', 'run record parts not under a verdict (leaves that differ from seed 2)', record_parts)
    rep.info('I7', "seed 2's start evidence, epochs", lambda: R.starts)
    rep.info('I8', 'ended while being read; unreadable', lambda: {'vanished': S.vanished, 'unreadable': [p for p in S.absent if p[1] == 'unreadable']})
    rep.info('I9', 'loader workers, step-log rows', lambda: {'workers': len(S.kids), 'steps': S.one['STEPS'][0]})
    rep.info('I10', 'references without a pinned SHA-256, as observed', lambda: {p: REFS.get(p) for p in UNPINNED})


def main():
    status, reasons, rep, collected = 'ERROR', [], Report(), None
    out = sys.argv[2] if len(sys.argv) == 3 else None
    try:
        if out is None:
            raise Damaged('usage', 'usage: python -I -B verify_poststart.py COLLECTED.txt OUT.json')
        if os.path.exists(out):
            path, out = out, None  # nothing is written over it
            raise Damaged('output_exists', '%s exists' % path)
        with open(sys.argv[1], 'rb') as f:
            raw = f.read()
        collected = sha(raw)
        S = parse(raw)
        print('collected', S.one['HOST'][1], 'to', S.one['COLLECT_END'][0], 'host', S.one['HOST'][0], 'sha', collected)
        outcome, reasons = classify(S)
        if outcome:
            status = outcome
        else:
            L = load_lib()
            need(L.MY_ID == MY_ID, 'cl417_lib.MY_ID differs from the run id of the spec')
            R = references(L)
            run_checks(L, R, S, rep)
            for path, digest in sorted(REFS.items()):
                print('input', digest, path, '(no pinned SHA)' if path in UNPINNED else '')
            status = 'FAIL' if any(r['pass'] is False for r in rep.results) else 'PASS'
    except Damaged as exc:
        status, reasons = 'ERROR', [{'kind': exc.kind, 'why': exc.why}]
    except Reference as exc:
        status, reasons = 'ERROR', [{'kind': 'reference', 'why': str(exc)}]
    except (Exception, SystemExit) as exc:
        status, reasons = 'ERROR', [{'kind': 'error', 'why': repr(exc)}]
    for r in reasons:
        print('%s %s: %s' % (status, r['kind'], r['why']))

    verdicts = [r for r in rep.results if r['pass'] is not None]
    failed = [r['id'] for r in verdicts if not r['pass']]
    items = sum(r['compared'] for r in verdicts)
    if out is not None:
        try:
            with open(__file__, 'rb') as f:
                me = sha(f.read())
            doc = {'script_sha256': me, 'collected_sha256': collected, 'references_sha256': REFS, 'references_without_pinned_sha256': UNPINNED,
                   'result': status, 'exit': EXIT[status], 'reasons': reasons, 'checks': len(verdicts), 'items_compared': items, 'failed': failed,
                   'results': rep.results}
            with open(out, 'x', encoding='utf-8', errors='backslashreplace', newline='\n') as f:
                f.write(json.dumps(doc, ensure_ascii=False, indent=1, default=repr) + '\n')
        except Exception as exc:
            status = 'ERROR'
            print('ERROR output_not_written: %r' % (exc,))
    print('RESULT %s checks=%d failed=%d items_compared=%d' % (status, len(verdicts), len(failed), items))
    return EXIT[status]


if __name__ == '__main__':
    sys.exit(main())
