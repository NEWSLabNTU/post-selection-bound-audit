"""SPEC_PART5 A.3: rehearsal of verify_poststart.py on a SYNTHETIC post-start collector output for M_Y.  Local; contacts nothing.

The synthetic output is built from: the formats and blobs saved by v31 with M_Y's substitutions, the package's and the pinned launch bytes,
P1, seed 2's payload and the spec.  It is a stand-in and evidence of nothing on 241:
  - source_sha256 is built from the registered reference (seed-2 payload + train_entry.py:64), not copied from M_X's record;
  - bytes that exist only on 241 appear as FILE lines with their registered SHA; their sizes are not compared and are written as 1 or kept;
  - no registered value exists for M_Y's run manifest, its sorted SHA, its binding SHA, logs and smoke output: SHA of a 'SYNTHETIC ...' label;
  - M_Y's seal is restated from P1 in the format of M_X's saved seal and must give the registered SHA 5ded86b5 (else the saved real
    collector output, if given, supplies it; else the rehearsal stops).

The expected outcome of every case is written in case_list() below, before any run, and saved as EXPECTED.json before the first child runs.
  rc 0: every one of the 38 checks PASS.  rc 10: the named id FAILs, by a comparison and not by an error, and at the named item.
  20, 30, 40: exactly the named kinds.
Altered-copy cases: the child reads an altered copy, saved in the work folder, in place of one named reference; the verifier's bytes and the
reference itself are untouched.  cl417_lib.py has no pinned SHA, so these cases show that an altered copy whose used results differ is
refused; a copy altered in bytes only is not refused.
With COLLECTED_MY_NOW the saved real output must also hold the registered seal, the 21 input files, the 20 links and this stand-in's lines
for what is absent before deployment.

usage: python -I -B rehearse_verify_poststart.py VERIFIER NEW_WORK_DIR [COLLECTED_MY_NOW]"""
import base64, datetime, hashlib, json, os, re, subprocess, sys, traceback, types

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
NO_BYTECODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'no_bytecode_is_read_from_here')
sys.pycache_prefix = NO_BYTECODE

T5 = 'D:/Codex/2026-10-23/task-5/'
C417 = T5 + 'cl417_exposure_retraining/'
O = C417 + 'checks/20261122_cl526/'
P = O + 'records/package_build_01/package/'
LIB = O + 'cl417_lib.py'  # the three paths are spelled as in verify_poststart.py
PKG_LIST = O + 'records/rehearsal_01/package.sha256'
REBUILD = O + 'records/rebuild_01/B.stdout.txt'
CL128 = T5 + 'cl128_seed2_launch_241/'
P1_RESULT = C417 + 'lists/P1_P2_RESULT.json'
P1_SHA = '3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d'
V31 = C417 + 'checks/20261122_supp09_s3/records/v31/collected.txt'
V31_SHA = '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8'
CL128_MANIFEST_SHA = 'bf5eeb3b1b5a9ee6285ffb1d0024ccac76fc41baa0c386a5a905f9d5d4b46e81'
PKG = {'watch_241_v4.py': 'ce7cacdd8eadd7ac42b0068a1307ba52259c49751dac111862dff81515b87fb4',
       'cpu_probe.py': '3454b2a147f80ef95103e78af9ea32d957f1bfaf9486a665eb28208a263e168d',
       'SCRIPT_SHA256.json': 'ee8c0720a65ed23693b5c65d418eb8bc30975dec03530a840dd2ac3e016f8e64',
       'start_241_my_cl526.sh': 'fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119'}
SEAL_MY = '5ded86b5d8ce444a4f4bba4597ef45d7991f9422085ef4af8e66f8b232a1bbb1'
PARAM_FILE_SHA = '0906878a8abeab1df0dbb6e11f14273c9fa8478aa711417d68eec3fc0e9d6b46'

IDS = ('P1 P2 P3 A1 A2 A3 A4 A5 A6 A7 A8 B1 B1k B1r B2 B2k B3 B4 B5 B7 B8 C1 C2 C3 C4 C5 '
       'D1 D2 D3 D4 D5 D6 D7 D7s D8 D9 D10 D11').split()
WORD = {0: 'PASS', 10: 'FAIL', 20: 'NOT_READY', 30: 'HOLD', 40: 'ERROR'}

H = '/home/thsxw/cl417_exposure'
W = H + '/ctl/watch4'
A = H + '/my_r2'
DD, IN, PRE = A + '/code', A + '/inputs', A + '/prestart'
X = H + '/mx_r2'
C2 = '/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007'
R2D = '/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1/runs/32f9d9371c094e85893cb4d83f001c13'
MY, MX, S2ID = 'cl417-my-s20261007-v1', 'cl417-mx-s20261007-v2', 'formal-s20261007-v1'
BUS = '00000000:04:00.0'
RD = '%s/runtime/%s/runs/*' % (A, MY)
STEP_LOG = RD + '/step_log_rank0.jsonl'
PATHS = {  # the collector's tags and the paths it names
    'state': W + '/state.json', 'watch.log': W + '/watch.log', 'watch.err': W + '/watch.err', 'watch.pid': W + '/watch.pid',
    'watch.start_out': '%s/start_%s.out' % (W, MY), 'job.pid': DD + '/job/job.pid', 'terminal': DD + '/job/terminal.json',
    'mx.terminal': X + '/code/job/terminal.json', 'mx.seeded': X + '/runtime/*/runs/*/run_events.jsonl',
    'config': '%s/configs/%s.json' % (DD, MY), 'payload': DD + '/job/job_payload.json', 'job': DD + '/job/job.json',
    'application': DD + '/frozen/formal_application.json', 'frozen_roots': DD + '/frozen/frozen_roots.json', 'run_record': RD + '/run_record.json',
    'events': RD + '/run_events.jsonl', 'seal': H + '/ctl/SEAL_my_inputs.sha256', 'start_gpu': DD + '/job/start_gpu.txt',
    'cpu_probe': PRE + '/cpu_probe.txt', 'rebuild_out': PRE + '/rebuild.out', 'lineage': '%s/runtime/%s/RUN_LINEAGE.jsonl' % (A, MY),
    'jobout': DD + '/job/job.out', 's2.config': '%s/configs/%s.json' % (C2, S2ID), 's2.run_record': R2D + '/run_record.json', 's2.events': R2D + '/run_events.jsonl'}
HEADS = ('mx.seeded', 'lineage', 'jobout')
BEFORE_DEPLOYMENT = ('ARM|', 'WATCH|', 'JOB|', 'ENTRY|', 'PYC_CODE|', 'RUNS|', 'STEPS|', 'ENT|', 'WENT|', 'PENT|', 'MANIFEST|', 'ABSENT|')
ITEM_FIELDS = ('item', 'key', 'file', 'pyc', 'part', 'event', 'not_collected')
BAD = 'f' * 64
SIZE_NOT_COMPARED = 1
WATCH_PID, JOB_PID, ENTRY_PID = '4000001', '4000101', '4000201'
JOB_TICKS, ENTRY_TICKS = 620000000, 620000300
INSTALLED_T = 1795800000.0
SWAP_SHIM = ("import builtins, runpy, sys; real = builtins.open; named, altered = sys.argv[1], sys.argv[2]; "
             "builtins.open = lambda f, *a, **k: real(altered if f == named else f, *a, **k); "
             "sys.argv = sys.argv[3:]; runpy.run_path(sys.argv[0], run_name='__main__')")

sha = lambda b: hashlib.sha256(b).hexdigest()
stand_in = lambda label: sha(('SYNTHETIC ' + label).encode())
jbytes = lambda obj: (json.dumps(obj, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')
compact = lambda obj: json.dumps(obj, ensure_ascii=False, separators=(',', ':'))


def to_my(text):
    return text.replace(MX, MY).replace(X, A)


def ref(path, want):
    with open(path, 'rb') as f:
        data = f.read()
    if sha(data) != want:
        raise ValueError('reference %s is %s, not %s' % (path, sha(data), want))
    return data


def need(ok, what):
    if not ok:
        raise ValueError('synthetic input: ' + what)


def write_new(path, data):
    with open(path, 'xb') as f:
        f.write(data)


def load_lib():
    need(not os.path.exists(NO_BYTECODE), '%s exists' % NO_BYTECODE)
    with open(LIB, 'rb') as f:
        raw = f.read()
    print('input', sha(raw), 'cl417_lib.py (loaded from source; no pinned SHA)')
    L = types.ModuleType('cl417_lib')
    L.__file__ = LIB
    sys.modules['cl417_lib'] = L
    exec(compile(raw, LIB, 'exec'), L.__dict__)
    return L, sha(raw)


def blob_line(tag, data):
    return '%s|%s|%s|%s' % ('HEAD' if tag in HEADS else 'BLOB', tag, sha(data), base64.b64encode(data).decode('ascii'))


def absent_line(tag, state='absent'):
    return 'ABSENT|blob:%s|%s|%s' % (tag, state, PATHS[tag])


def no_entry_lines(state='absent'):
    return ['ABSENT|%s|%s|%s/train_entry.py' % (what, state, DD) for what in ('entry', 'workers')]


def file_line(path, digest, size, ctime, mode='444'):
    return 'FILE|%s|%d|%.9f|%.9f|%s|%s' % (digest, size, ctime, ctime, mode, path)


class Doc:
    """A collector output as lines.  Fields are numbered as line.split('|'), so 0 is the tag."""

    def __init__(self, lines):
        self.lines = list(lines)

    def copy(self):
        return Doc(self.lines)

    def render(self):
        return ('\n'.join(self.lines) + '\n').encode('utf-8')

    def index(self, test, what):
        found = [i for i, ln in enumerate(self.lines) if test(ln)]
        need(len(found) == 1, '%d lines for %s' % (len(found), what))
        return found[0]

    def only(self, prefix):
        return self.index(lambda ln: ln.startswith(prefix), prefix)

    def first(self, prefix):
        return next(i for i, ln in enumerate(self.lines) if ln.startswith(prefix))

    def set_at(self, i, k, value):
        parts = self.lines[i].split('|')
        parts[k] = value(parts[k]) if callable(value) else value
        self.lines[i] = '|'.join(parts)

    def put(self, prefix, line):
        self.lines[self.only(prefix)] = line

    def file_at(self, path):
        return self.index(lambda ln: ln.startswith('FILE|') and ln.endswith('|' + path), path)

    def drop(self, prefix):
        left = [ln for ln in self.lines if not ln.startswith(prefix)]
        need(len(left) < len(self.lines), 'nothing to drop for %r' % (prefix,))
        self.lines = left

    def drop_at(self, i):
        del self.lines[i]

    def remove(self, line):
        self.drop_at(self.index(lambda ln: ln == line, line))

    def add(self, *lines):
        i = self.only('COLLECT_END|')
        self.lines[i:i] = lines

    def tag_at(self, tag):
        heads = ('BLOB|%s|' % tag, 'HEAD|%s|' % tag, 'ABSENT|blob:%s|' % tag, 'ABSENT|event:%s|' % tag)
        return self.index(lambda ln: ln.startswith(heads), 'tag ' + tag)

    def get(self, tag):
        kind, _, _, body = self.lines[self.tag_at(tag)].split('|', 3)
        need(kind in ('BLOB', 'HEAD'), tag + ' is absent')
        return base64.b64decode(body)

    def set(self, tag, data):
        self.lines[self.tag_at(tag)] = blob_line(tag, data)

    def gone(self, tag, state='absent'):
        self.lines[self.tag_at(tag)] = absent_line(tag, state)


# ---------------------------------------------------------------- the stand-in
def context(L, lib_sha, real):
    G = types.SimpleNamespace()
    need(L.MY_ID == MY and L.MX_ID == MX, 'run ids')
    G.v31 = ref(V31, V31_SHA).decode('utf-8', 'replace').splitlines()
    SB = G.SB = {}
    G.heads = {}
    for ln in G.v31:
        if ln.startswith(('BLOB|', 'HEAD|')):
            kind, tag, digest, body = ln.split('|')
            data = base64.b64decode(body)
            need(sha(data) == digest, 'v31 ' + tag)
            (SB if kind == 'BLOB' else G.heads)[tag] = data
    line = lambda tag: next(ln for ln in G.v31 if ln.startswith(tag + '|'))
    G.interp = line('INTERP').split('|', 1)[1]
    host = line('HOST').split('|')
    G.host, G.btime, G.hz = host[1], int(host[3]), int(host[4])

    G.pkg = {n: ref(P + n, h) for n, h in PKG.items()}
    G.scripts = json.loads(G.pkg['SCRIPT_SHA256.json'].decode('utf-8'))
    G.arm_rel = '00000000_04_00.0/%s/start_241.sh' % MY
    G.smoke = sorted(rel.split('/')[1] for rel in G.scripts if rel != G.arm_rel)
    need(tuple(L.SMOKE_IDS) == tuple(G.smoke), 'smoke run ids')
    arm = G.pkg['start_241_my_cl526.sh'].decode('utf-8')
    block = re.search(r"DEPLOY_WANT=\$\(cat <<'SHA_EOF'\n(.*?)SHA_EOF", arm, re.S).group(1)
    G.deploy = {n: h for h, n in (x.split(None, 1) for x in block.splitlines())}
    G.members = {n: base64.b64decode(b) for n, b in re.findall(r'base64 -d > "\$DDIR/([^"]+)" <<\'B64_EOF\'\n(.*?)B64_EOF', arm, re.S)}
    need(all(sha(b) == G.deploy[n] for n, b in G.members.items()) and len(G.members) == len(G.deploy) - 1, 'embedded members')
    block = re.search(r"<<'LINK_EOF'\n(.*?)^LINK_EOF$", arm, re.S | re.M).group(1)
    G.links = dict(x.split() for x in block.splitlines() if x.strip())
    G.rb_want = re.search(r'^RB_WANT="([^"]+)"$', arm, re.M).group(1)
    G.cpu_prefix = re.search(r'case "\$CPU" in "([^"]+)"\*\)', arm).group(1)
    G.names = sorted(n for n in G.deploy if n.endswith('.py') and n != 'job_formal_local.py')
    need(sorted(L.ENTRY_FILES) == G.names and L.MY_PAYLOAD == G.deploy['job/job_payload.json'] and L.MY_JOB == G.deploy['job/job.json'],
         'cl417_lib and the start script')

    G.out = C417 + 'launch/out_r2/241/00000000_04_00.0/%s/' % MY
    G.launch = {tag: ref(G.out + name, G.deploy[rel]) for tag, name, rel in (
        ('payload', 'job_payload.json', 'job/job_payload.json'), ('job', 'job.json', 'job/job.json'),
        ('application', 'formal_application.json', 'frozen/formal_application.json'), ('frozen_roots', 'frozen_roots.json', 'frozen/frozen_roots.json'))}
    G.pl = json.loads(G.launch['payload'].decode('utf-8'))
    G.config = L.run_config(G.out + 'job_payload.json', G.out + 'job.json')  # the bytes the job itself writes
    need(sha(G.config) == L.MY_CONFIG, 'effective config')

    src = ref(T5 + 'cl117_port_entry/rev11/src/train_entry.py', G.deploy['train_entry.py']).decode('utf-8').split('\n')
    G.base_const = re.fullmatch(r"BASE_DATASET_SHA256 = '([0-9a-f]{64})'", src[63].strip()).group(1)
    cl128 = L.manifest(ref(CL128 + 'SHA256SUMS_CL128.txt', CL128_MANIFEST_SHA).decode('utf-8'))
    rel = 'formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json'
    G.s2p = json.loads(ref(CL128 + rel, cl128[rel]).decode('utf-8'))
    c = G.s2p['common']
    pl_dir = c['site_pth_bindings']['purelib'] + '/'
    bound = [e['real_path'] for e in c['approved_environment_exceptions']] + [c['method_yaml']['path'], c['upstream_config_yaml']['path']]
    bound += [pl_dir + n for n in c['site_pth_bindings']['files']] + [c['unitraj_root'] + '/' + r for r in c['bound_source_sha256']]
    bound += [pl_dir + r for r in c['bound_import_sha256']]
    G.bound = sorted(set(bound))
    G.base_dataset_path = c['unitraj_root'] + '/unitraj/datasets/base_dataset.py'
    G.source_map = dict(c['bound_source_sha256'])
    G.source_map['base_dataset.py'] = G.base_const

    with open(REBUILD, 'rb') as f:
        raw = f.read()
    G.unpinned = {LIB.replace(T5, ''): lib_sha, REBUILD.replace(T5, ''): sha(raw)}
    lines = raw.decode('utf-8').splitlines()
    one = lambda t: next(ln for ln in lines if ln.startswith(t + '|my|')).split('|', 2)[2]
    G.diag_text, G.state_file, G.param_file = one('DIAG'), one('STATE_FILE'), one('PARAM_FILE')
    rb = dict(x.split('=', 1) for x in G.rb_want.split(' '))
    need(G.state_file == rb['file_sha256'] and G.param_file == PARAM_FILE_SHA
         and json.loads(G.diag_text)['param_bytes_sha256'] == rb['param_bytes_sha256'], '11-22 rebuild lines')

    G.y = json.loads(ref(P1_RESULT, P1_SHA).decode('utf-8'))['arms']['M_Y']
    G.inputs = {'data/h5_trainorder/%s/file_list.pkl' % r: f['file_list_sha256'] for r, f in G.y['roots'].items()}
    G.inputs['frozen/frozen_h_manifest.jsonl'] = G.y['frozen_manifest_sha256']
    seal = []
    for ln in SB['seal'].decode('utf-8').splitlines(True):
        name = ln[64:].strip().lstrip('*')
        need(name.startswith('./') and name[2:] in G.inputs, 'seal line ' + name)
        seal.append(G.inputs[name[2:]] + ln[64:])
    G.seal = ''.join(seal).encode('utf-8')
    G.seal_origin = 'restated from P1 in the format of the saved M_X seal'
    if sha(G.seal) != SEAL_MY:
        G.seal = None
        for ln in (real or b'').decode('utf-8', 'replace').split('\n'):
            p = ln.rstrip('\r').split('|')
            if p[:2] == ['BLOB', 'seal'] and len(p) == 4 and sha(base64.b64decode(p[3])) == SEAL_MY:
                G.seal, G.seal_origin = base64.b64decode(p[3]), 'the saved real collector output given'
        need(G.seal is not None, "M_Y's seal cannot be restated with the registered SHA 5ded86b5; give COLLECTED_MY_NOW")

    G.job_t = G.btime + JOB_TICKS / G.hz
    G.entry_t = G.btime + ENTRY_TICKS / G.hz
    return G


def mx_terminal():
    return {'state': 'completed_finished', 'reason': 'SYNTHETIC: the run ended finished and its records pass the checks',
            'result': {'terminal_state': 'finished', 'completed_epochs': 100, 'disturbed': False, 'affected_epochs': {}, 'others_policy': 'continue_disclose',
                       'last_complete_checkpoint': {'epoch': 100, 'checkpoint_sha256': stand_in('M_X last checkpoint')}},
            'started_runs': [MX], 'gate_counts': {'free_enough': 1}, 'elapsed_s': 560000.0, 'time_ns': 1795830000000000000}


def build(L, G):
    SB, y = G.SB, G.y
    filled = {k: v['value'] for k, v in json.loads(G.config.decode('utf-8'))['fields'].items()
              if isinstance(v, dict) and 'value' in v and v['value'] != '__PENDING_DECISION__'}
    run_manifest, sorted_sha, binding = stand_in('M_Y run manifest'), stand_in('M_Y sorted manifest lines'), stand_in('M_Y binding config')
    run_id = stand_in('M_Y run id')[:32]
    old = G.v31
    files31 = {ln.split('|', 6)[6]: ln for ln in old if ln.startswith('FILE|')}
    py = G.pl['interpreter']
    job_argv = [py, '-B', '-I', '-S', DD + '/job_formal_local.py', DD + '/job/job_payload.json', L.MY_PAYLOAD, DD + '/job/job.json', L.MY_JOB]
    entry_argv = [py, '-B', DD + '/train_entry.py', '--mode', 'train', '--config', PATHS['config'], '--config-sha256', L.MY_CONFIG]
    stamp = lambda t: datetime.datetime.fromtimestamp(t, datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')

    # the records the watcher and the start script write
    blobs = {}
    term = mx_terminal()
    blobs['mx.terminal'] = (json.dumps(term, sort_keys=True, ensure_ascii=True) + '\n').encode()
    card = {'free': 30000, 'own': [], 'others': [4100001], 'mps': 0, 'qualifies': True}
    blobs['state'] = json.dumps({'cards': {BUS: card}, 'cards_t': stamp(G.job_t - 20), 'my': {
        'phase': 'launched', 'bus': BUS, 'run_id': MY, 'job_pid': JOB_PID, 'launched_at': stamp(G.job_t + 130), 'mx_checked': stamp(G.job_t - 4000),
        'mx_terminal': term, 'smoke_bus': BUS, 'smoke_run': G.smoke[0], 'smoke_tag': 'b2', 'smoke_steps': 52, 'smoke_stopped_clean': True,
        'smoke_peak_used_mib': 10258, 'smoke_step_median_s': 0.51, 'smoke_timing_rows': 52, 'smoke_minutes': 9.5,
        'smoke_start': stamp(G.job_t - 900)}}, indent=1, sort_keys=True).encode()
    smoke_rel = '00000000_04_00.0/%s/start_241.sh' % G.smoke[0]
    log = [dict(event='watch_start', pid=int(WATCH_PID), version='v4'),
           dict(event='mx_ended', state='completed_finished'),
           dict(event='start_script', run_id=G.smoke[0], bus=BUS, rc=0, job_pid='4000051', stops=[], script=smoke_rel),
           dict(event='smoke_term', pid=4000061, what='entry'), dict(event='smoke_term', pid=4000051, what='job'),
           dict(event='smoke_stopped', left=[]),
           dict(event='smoke_passed', arm='my', bus=BUS, steps=52, peak_used_mib=10258, step_median_s=0.51),
           dict(event='start_script', run_id=MY, bus=BUS, rc=0, job_pid=JOB_PID, stops=[], script=G.arm_rel),
           dict(event='arm_launched', arm='my', bus=BUS, job_pid=JOB_PID),
           dict(event='watch_end', my='launched')]
    blobs['watch.log'] = ''.join(json.dumps(dict(r, t=stamp(G.job_t - 1000 + i)), sort_keys=True) + '\n' for i, r in enumerate(log)).encode()
    blobs['watch.err'] = b''
    blobs['watch.pid'] = (WATCH_PID + '\n').encode()
    blobs['watch.start_out'] = ('=== host\n%s\njob_pid=%s\n=== end\n\n--- stderr\n' % (G.host, JOB_PID)).encode()
    blobs['job.pid'] = (JOB_PID + '\n').encode()
    cpu = 'cl526_cpu inherited_ATEN_CPU_CAPABILITY=unset inherited_MKL_CBWR=unset at_entry: %sinterpreter=%s' % (G.cpu_prefix, G.interp)
    start_text = SB['v2.start_gpu'].decode('utf-8') + cpu + '\n' + 'cl526_rebuild ' + G.rb_want + '\n'
    blobs['start_gpu'] = start_text.encode('utf-8')
    blobs['cpu_probe'] = (cpu + '\n').encode('utf-8')
    blobs['rebuild_out'] = ('DIAG ' + G.diag_text + '\n').encode('utf-8')
    blobs.update(G.launch)
    blobs['config'] = G.config
    blobs['seal'] = G.seal
    for tag in ('s2.config', 's2.run_record', 's2.events'):
        blobs[tag] = SB[tag]

    # the entry's records: M_X v2's saved ones with M_Y's substitutions
    rec = json.loads(to_my(SB['v2.run_record'].decode('utf-8')))
    rec.update(run_identity=MY, config_file_sha256=L.MY_CONFIG, binding_config_sha256=binding, source_sha256=G.source_map)
    for k in list(rec['values']):
        if k in filled:
            rec['values'][k] = filled[k]
    blobs['run_record'] = jbytes(rec)
    rows = []
    for ln in SB['v2.events'].decode('utf-8').split('\n'):
        if not ln.strip():
            continue
        e = json.loads(to_my(ln))
        if e.get('kind') == 'seeded':
            blobs['mx.seeded'] = (ln + '\n').encode('utf-8')
        if e.get('kind') == 'dataset_built':
            e.update(samples=y['N'], manifest_sha256=run_manifest)
        if e.get('kind') == 'shuffle_trace':
            need(len(e['calls']) == len(G.pl['roots']), 'shuffle calls')
            for call, r in zip(e['calls'], G.pl['roots']):
                call['length'] = y['roots'][r['root_id']]['h_count']
        if e.get('kind') == 'controlled_stop_bound':
            e.update(run_id=run_id, branch_id='b' + run_id[:16])
        rows.append(e)
    blobs['events'] = ''.join(compact(e) + '\n' for e in rows).encode('utf-8')
    lin = json.loads(to_my(G.heads['v2.lineage'].decode('utf-8')))
    lin.update(root_id=MY, binding_config_sha256=binding, manifest_sha256=run_manifest, run_id=run_id, branch_id='b' + run_id[:16])
    blobs['lineage'] = (compact(lin) + '\n').encode('utf-8')
    head = [json.loads(to_my(x)) for x in G.heads['v2.jobout'].decode('utf-8').split('\n') if x.strip()]
    need(head[0].get('section') == 'job_start', 'saved job.out head')
    head[0].update(pid=int(JOB_PID), start_gpu=start_text, samples=y['N'], argv=job_argv[4:])
    blobs['jobout'] = ''.join(json.dumps(x, sort_keys=True, ensure_ascii=True) + '\n' for x in head).encode('utf-8')

    # the lines, in the collector's order
    out = [ln for ln in old[:2] if not re.match(r'[A-Z]', ln)]
    out += ['HOST|%s|%s|%d|%d' % (G.host, stamp(G.job_t + 1800), G.btime, G.hz), 'INTERP|' + G.interp]
    out += [ln for ln in old if ln.startswith('CARD|')]
    out += ['ARM|%s|%s' % (A, MY), 'WATCH|present|%s|gone' % WATCH_PID]
    out += [blob_line(t, blobs[t]) for t in ('state', 'watch.log', 'watch.err', 'watch.pid', 'watch.start_out')]
    install_t = G.job_t - 90000
    bus_dir = 'scripts/00000000_04_00.0'
    out += ['WENT|d|scripts', 'WENT|d|' + bus_dir] + ['WENT|d|%s/%s' % (bus_dir, r) for r in [MY] + G.smoke]
    watch4 = {n: (PKG[n], len(G.pkg[n]), install_t, '444') for n in ('watch_241_v4.py', 'cpu_probe.py', 'SCRIPT_SHA256.json')}
    for rel, digest in G.scripts.items():
        watch4['scripts/' + rel] = (digest, len(G.pkg['start_241_my_cl526.sh']) if rel == G.arm_rel else SIZE_NOT_COMPARED, install_t, '444')
    written = {'watch.out': b'', 'watch.err': b'', 'watch.pid': blobs['watch.pid'], 'watch.log': blobs['watch.log'], 'state.json': blobs['state'],
               'start_%s.out' % MY: blobs['watch.start_out'], 'start_%s.out' % G.smoke[0]: b'SYNTHETIC smoke start output\n'}
    for rel, data in written.items():
        watch4[rel] = (sha(data), len(data), G.job_t + 100, '644')
    out += ['WENT|f|' + rel for rel in sorted(watch4)]
    out += [file_line(W + '/' + rel, *watch4[rel]) for rel in sorted(watch4)]

    out += ['JOB|%s|alive' % JOB_PID]
    proc = lambda pid, parent, ticks, argv: ['PROC|%s|thsxw|%s|%d|0|%s|%s\t' % (pid, parent, ticks, G.interp, '\t'.join(argv)), 'ENV_READ|%s|read' % pid]
    env = ['%s=%s' % (k, v) for k, v in sorted(G.s2p['runs'][0]['env'].items()) if v is not None]
    out += proc(JOB_PID, '1', JOB_TICKS, job_argv)
    out += ['ENTRY|' + ENTRY_PID] + proc(ENTRY_PID, JOB_PID, ENTRY_TICKS, entry_argv) + ['ENV|%s|%s' % (ENTRY_PID, e) for e in env]
    procs31 = [ln.split('|', 7) for ln in old if ln.startswith('PROC|')]
    job31 = next(p[1] for p in procs31 if '/job_formal_local.py' in p[7])
    entry31 = next(p[1] for p in procs31 if p[3] == job31)
    kids31 = [p[1] for p in procs31 if p[3] == entry31]
    need(len(kids31) == 4, 'v31 loader workers')
    G.workers = []
    for i, k31 in enumerate(kids31):
        pid = str(4000301 + i)
        G.workers.append(pid)
        out += proc(pid, ENTRY_PID, ENTRY_TICKS + 20000 + i, entry_argv) + ['ENV|%s|%s' % (pid, e) for e in env]
        out += ['OPENH5|%s|%s' % (pid, ln.split('|', 2)[2]) for ln in old if ln.startswith('OPENH5|%s|' % k31)]
    out += [blob_line('job.pid', blobs['job.pid']), absent_line('terminal'), blob_line('mx.terminal', blobs['mx.terminal']), blob_line('mx.seeded', blobs['mx.seeded'])]

    known = dict(G.members)
    known.update({'configs/%s.json' % MY: G.config, 'job/job.pid': blobs['job.pid'], 'job/job.err': b'', 'job/start_gpu.txt': blobs['start_gpu']})
    by_job = ['job/job.out', 'job/job.err', 'job/job.pid', 'job/start_gpu.txt', 'configs/%s.json' % MY, 'logs/%s.stdout' % MY, 'logs/%s.stderr' % MY]
    deployed = sorted(set(G.deploy) | set(by_job))
    out += ['ENT|d|' + d for d in ('configs', 'control', 'frozen', 'job', 'logs')]
    out += ['ENT|f|' + rel for rel in deployed]
    for rel in deployed:
        if rel == 'job/job.out':
            continue
        digest = G.deploy.get(rel) or (sha(known[rel]) if rel in known else stand_in(rel))
        size = len(known[rel]) if rel in known else SIZE_NOT_COMPARED
        ctime = G.job_t - 0.5 if rel in G.deploy or rel == 'job/start_gpu.txt' else G.entry_t - 0.2 if rel.startswith('configs/') else G.job_t
        out.append(file_line(DD + '/' + rel, digest, size, ctime, '444' if rel in G.deploy or rel.startswith('configs/') else '644'))
    out.append('PYC_CODE|0')
    out += ['PENT|d|rebuild', 'PENT|d|rebuild/nocuda']
    pre = {'cpu_probe.txt': (sha(blobs['cpu_probe']), len(blobs['cpu_probe'])), 'cpu_probe.err': (sha(b''), 0), 'rebuild.err': (sha(b''), 0),
           'rebuild.out': (sha(blobs['rebuild_out']), len(blobs['rebuild_out'])),
           'rebuild/nocuda/initial_model_state.pt': (G.state_file, SIZE_NOT_COMPARED), 'rebuild/nocuda/param_sha.json': (G.param_file, SIZE_NOT_COMPARED)}
    out += ['PENT|f|' + rel for rel in sorted(pre)]
    out += [file_line(PRE + '/' + rel, pre[rel][0], pre[rel][1], G.job_t - 5, '644') for rel in sorted(pre)]

    for rel, digest in sorted(G.inputs.items()):
        p = files31['%s/inputs/%s' % (X, rel)].split('|')
        p[1], p[6] = digest, IN + '/' + rel
        out.append('|'.join(p))
    links = [to_my(ln) for ln in old if ln.startswith('LINK|')]
    need(len(links) == 20, 'v31 links')
    out += links
    out.append(file_line(PATHS['seal'], SEAL_MY, len(G.seal), 1795170312.690300526))
    names = G.names + ['job_formal_local.py', 'job/job_payload.json', 'job/job.json', 'frozen/formal_application.json', 'frozen/frozen_roots.json',
                       'configs/%s.json' % S2ID]
    out += [files31[C2 + '/' + n] for n in names]
    out += [files31[p] for p in G.bound]
    out += sorted((ln for ln in old if ln.startswith('PYC|')), key=lambda ln: ln.split('|')[3])
    out += ['RUNS|1|1', 'STEPS|64']
    for tag in ('config', 'payload', 'job', 'application', 'frozen_roots', 'run_record', 'events', 'seal', 'start_gpu', 'cpu_probe', 'rebuild_out',
                'lineage', 'jobout', 's2.config', 's2.run_record', 's2.events'):
        out.append(blob_line(tag, blobs[tag]))
    out += ['MANIFEST|run|%s|%d|%s' % (run_manifest, y['N'], sorted_sha),
            'MANIFEST|frozen|%s|%d|%s' % (y['frozen_manifest_sha256'], y['N'], sorted_sha),
            'COLLECT_END|%s' % stamp(G.job_t + 1812)]
    return Doc(out)


# ---------------------------------------------------------------- changes to the stand-in
def seq(*fns):
    def change(d):
        for fn in fns:
            fn(d)
    return change


def field(prefix, k, value):
    return lambda d: d.set_at(d.only(prefix), k, value)


def first(prefix, k, value):
    return lambda d: d.set_at(d.first(prefix), k, value)


def filef(path, k, value):
    return lambda d: d.set_at(d.file_at(path), k, value)


def walk(obj, keys, value):
    for k in keys[:-1]:
        obj = obj[k]
    obj[keys[-1]] = value(obj[keys[-1]]) if callable(value) else value


def edit(tag, keys, value):
    def change(d):
        obj = json.loads(d.get(tag).decode('utf-8'))
        walk(obj, keys, value)
        d.set(tag, (compact(obj) + '\n').encode('utf-8') if tag in HEADS else jbytes(obj))
    return change


def jedit(tag, fn):
    def change(d):
        obj = json.loads(d.get(tag).decode('utf-8'))
        fn(obj)
        d.set(tag, jbytes(obj))
    return change


def rowsedit(tag, fn):
    def change(d):
        rows = [json.loads(x) for x in d.get(tag).decode('utf-8').split('\n') if x.strip()]
        fn(rows)
        d.set(tag, ''.join(compact(r) + '\n' for r in rows).encode('utf-8'))
    return change


def event(kind, keys, value):
    return rowsedit('events', lambda rows: walk(next(r for r in rows if r.get('kind') == kind), keys, value))


def logrow(kind, key, value, **match):
    def fn(rows):
        next(r for r in rows if r.get('event') == kind and all(r.get(k) == v for k, v in match.items()))[key] = value
    return rowsedit('watch.log', fn)


def without(tag, kind):
    def fn(rows):
        rows[:] = [r for r in rows if r.get('kind') != kind]
    return rowsedit(tag, fn)


def append_bytes(tag, data):
    return lambda d: d.set(tag, d.get(tag) + data)


def unreadable(tag):
    return lambda d: d.gone(tag, 'unreadable')


def appended(text):
    return lambda b: b + text


def replaced(old, new):
    def change(b):
        need(old in b, '%r in the reference' % old)
        return b.replace(old, new)
    return change


def replaced_last(old, new):
    def change(b):
        need(old in b, '%r in the reference' % old)
        head, _, tail = b.rpartition(old)
        return head + new + tail
    return change


def sync_jobout(d, text):
    lines = d.get('jobout').decode('utf-8').split('\n')
    head = json.loads(lines[0])
    head['start_gpu'] = text
    lines[0] = json.dumps(head, sort_keys=True, ensure_ascii=True)
    d.set('jobout', '\n'.join(lines).encode('utf-8'))


def start_lines(fn):
    """Change the start record and, consistently, job.out's copy and cpu_probe.txt: the references must still catch it."""
    def change(d):
        lines = fn(d.get('start_gpu').decode('utf-8').split('\n')[:-1])
        text = '\n'.join(lines) + '\n'
        d.set('start_gpu', text.encode('utf-8'))
        sync_jobout(d, text)
        if len(lines) > 1:
            d.set('cpu_probe', (lines[1] + '\n').encode('utf-8'))
    return change


def forged_payload(L):
    def change(d):
        pl = json.loads(d.get('payload').decode('utf-8'))
        pl['samples'] += 1
        new = jbytes(pl)
        job = json.loads(d.get('job').decode('utf-8'))
        job['job_payload_sha256'] = sha(new)
        new_job = jbytes(job)
        d.set('payload', new)
        d.set('job', new_job)
        d.set_at(d.file_at(PATHS['payload']), 1, sha(new))
        d.set_at(d.file_at(PATHS['job']), 1, sha(new_job))
        d.set_at(d.only('PROC|%s|' % JOB_PID), 7, lambda s: s.replace(L.MY_PAYLOAD, sha(new)).replace(L.MY_JOB, sha(new_job)))
    return change


def forged_config(L):
    def change(d):
        cfg = json.loads(d.get('config').decode('utf-8'))
        cfg['fields']['seed']['value'] = 1
        new = jbytes(cfg)
        d.set('config', new)
        d.set_at(d.file_at(PATHS['config']), 1, sha(new))
        d.set_at(d.only('PROC|%s|' % ENTRY_PID), 7, lambda s: s.replace(L.MY_CONFIG, sha(new)))
        edit('run_record', ['config_file_sha256'], sha(new))(d)
    return change


def other_interpreter(d):
    old = d.lines[d.only('INTERP|')].split('|', 1)[1]
    d.put('INTERP|', 'INTERP|/usr/bin/python3.10')
    for i, ln in enumerate(d.lines):
        if ln.startswith('PROC|'):
            d.lines[i] = ln.replace('|%s|' % old, '|/usr/bin/python3.10|')


def mx_not_successful(d):
    edit('mx.terminal', ['state'], 'completed_controlled_stopped')(d)
    edit('state', ['my', 'mx_terminal', 'state'], 'completed_controlled_stopped')(d)


def process_gone(d):
    for tag in ('PROC|', 'ENV|', 'ENV_READ|', 'OPENH5|', 'ENTRY|'):
        d.drop(tag)
    d.put('JOB|', 'JOB|%s|gone' % JOB_PID)
    d.add(*no_entry_lines())


def without_processes(d, pids):
    d.drop(tuple('%s|%s|' % (tag, pid) for pid in pids for tag in ('PROC', 'ENV_READ', 'ENV', 'OPENH5')))


def workers_gone(workers, h5_to_entry=False, state='absent'):
    def change(d):
        if h5_to_entry:
            for i, ln in enumerate(d.lines):
                if ln.startswith('OPENH5|') and ln.split('|')[1] in workers:
                    d.set_at(i, 1, ENTRY_PID)
        without_processes(d, workers)
        d.add('ABSENT|workers|%s|/proc/%s' % (state, ENTRY_PID))
    return change


def entry_not_found(workers, state='absent'):
    def change(d):
        without_processes(d, [ENTRY_PID] + workers)
        d.drop('ENTRY|')
        d.add(*no_entry_lines(state))
    return change


def before_run_record(workers):
    """Launched, the entry still before its first write: every line as the collector prints it then."""
    def change(d):
        workers_gone(workers)(d)
        for tag in ('run_record', 'events', 'lineage'):
            d.gone(tag)
        d.put('RUNS|', 'RUNS|0|1')
        d.put('STEPS|', 'STEPS|absent')
        d.add('ABSENT|file|absent|' + STEP_LOG)
        d.put('MANIFEST|run|', 'ABSENT|manifest:run|absent|%s/sample_manifest.jsonl' % RD)
    return change


def undeployed(base):
    """The collector's output with nothing of M_Y deployed, built from the stand-in.  The names the collector looks for one by one are the
    stand-in's files of watch4 (without the start_*.out), of the deploy directory and of prestart."""
    keep, lines, named = ('seal', 's2.config', 's2.run_record', 's2.events', 'mx.seeded'), [], []
    where = {'WENT': W, 'ENT': DD, 'PENT': PRE}
    for ln in base.lines:
        m = re.match(r'([A-Z][A-Z0-9_]*)\|', ln)
        tag = m.group(1) if m else None
        if tag is None or tag in ('HOST', 'INTERP', 'CARD', 'ARM', 'LINK', 'PYC', 'COLLECT_END'):
            lines.append(ln)
        elif tag == 'FILE' and not ln.split('|', 6)[6].startswith((W + '/', DD + '/', PRE + '/')):
            lines.append(ln)
        elif tag in ('BLOB', 'HEAD') and ln.split('|', 2)[1] in keep:
            lines.append(ln)
        elif tag in where:
            kind, rel = ln.split('|', 2)[1:]
            if kind == 'f' and not (tag == 'WENT' and rel.startswith('start_')):
                named.append('ABSENT|file|absent|%s/%s' % (where[tag], rel))
    d = Doc(lines)
    d.add('WATCH|absent|-|absent', 'JOB|-|absent', 'PYC_CODE|absent', 'RUNS|0|1', 'STEPS|absent', 'ABSENT|file|absent|' + STEP_LOG,
          'ABSENT|dir|absent|' + W, 'ABSENT|dir|absent|' + DD, 'ABSENT|dir|absent|' + PRE,
          'ABSENT|manifest:run|absent|%s/sample_manifest.jsonl' % RD, 'ABSENT|manifest:frozen|absent|%s/frozen/frozen_h_manifest.jsonl' % DD,
          *(no_entry_lines() + named + [absent_line(t) for t in PATHS if t not in keep]))
    return d


def installed(phase=None, live='alive', alert=None, state=None, why=None):
    """watch4 installed, M_Y not deployed."""
    def change(base):
        d = undeployed(base)
        d.put('WATCH|', 'WATCH|present|%s|%s' % ('-' if live in ('no_pid', 'unreadable') else WATCH_PID, live))
        d.remove('ABSENT|dir|absent|' + W)
        six = ('watch_241_v4.py', 'cpu_probe.py', 'SCRIPT_SHA256.json', 'scripts')
        for ln in base.lines:
            if ln.startswith('WENT|') and ln.split('|', 2)[2].startswith(six):
                d.add(ln)
                if ln.startswith('WENT|f|'):
                    d.remove('ABSENT|file|absent|%s/%s' % (W, ln.split('|', 2)[2]))
            elif ln.startswith('FILE|') and ln.split('|', 6)[6].startswith(tuple(W + '/' + s for s in six)):
                d.add(ln)

        def present(rel, body, tag=None):
            d.remove('ABSENT|file|absent|%s/%s' % (W, rel))
            d.add('WENT|f|' + rel, file_line(W + '/' + rel, sha(body), len(body), INSTALLED_T, '644'))
            if tag:
                d.set(tag, body)

        if live != 'no_pid':
            present('watch.pid', b'x\n' if live == 'unreadable' else (WATCH_PID + '\n').encode(), 'watch.pid')
            present('watch.out', b'')
            present('watch.err', b'', 'watch.err')
        data = state
        if phase is not None:
            my = {'phase': phase}
            if why:
                my['why'] = why
            data = json.dumps({'my': my}, indent=1, sort_keys=True).encode()
        if data is not None:
            present('watch.log', b'{"event": "watch_start", "version": "v4"}\n', 'watch.log')
            present('state.json', data, 'state')
        if alert is not None:
            name = 'ALERT_mx_not_successful'
            d.add('WENT|f|' + name, file_line(W + '/' + name, sha(alert), len(alert), INSTALLED_T, '644'), blob_line('watch.alert.' + name, alert))
        return d
    return change


# ---------------------------------------------------------------- expected outcomes, written before any run
def case_list(L, G):
    cases = []

    def case(name, rc, expect=None, fn=None, raw=None, preexist=False, must=None, swap=None):
        cases.append({'name': name, 'rc': rc, 'expect': expect, 'fn': fn, 'raw': raw, 'preexist': preexist, 'must': must, 'swap': swap})

    late = '%.9f' % (G.job_t + 10)
    worker = G.workers[0]
    cfg_file = PATHS['config']
    root = G.pl['roots'][0]['root_id']

    case('base', 0)
    case('ok_crlf_and_ssh_log_trailer', 0, raw=lambda b: (b + b'\n[ssh_log] #1 host=10.4.42.241 rc=0\n').replace(b'\n', b'\r\n'))
    case('ok_watcher_not_yet_ended', 0, fn=field('WATCH|', 3, 'alive'))
    case('ok_peak_at_threshold', 0, fn=logrow('smoke_passed', 'peak_used_mib', 16384))
    case('ok_last_event_line_being_written', 0, fn=append_bytes('events', b'{"kind":"checkpoint_com'))
    case('ok_worker_ended_while_read', 0, fn=lambda d: d.add('PROC|4000399||||||', 'ENV_READ|4000399|unreadable'))
    case('ok_card_none_qualified_job_waits', 0, fn=start_lines(lambda s: [
        re.sub(r'free_mib=\d+ compute', 'free_mib=2607 compute', re.sub(r'used_mib=\d+', 'used_mib=30000', s[0])).replace(
            'reason=qualified', 'reason=none_qualified_bound_first_card_job_waits'), s[1], s[2]]))
    case('ok_inherited_state_recorded', 0, fn=start_lines(lambda s: [
        s[0], s[1].replace('inherited_MKL_CBWR=unset', 'inherited_MKL_CBWR=set:COMPATIBLE'), s[2]]))
    case('ok_ctime_within_margin', 0, fn=filef(DD + '/train_entry.py', 4, '%.9f' % (G.job_t + 1.9)))

    case('P1_probe_sha', 10, 'P1', filef(W + '/cpu_probe.py', 1, BAD), must='cpu_probe.py')
    case('P1_extra_script', 10, 'P1', lambda d: d.add('WENT|f|scripts/extra.sh'), must='unexpected_in_watch4')
    case('P1_link_for_file', 10, 'P1', lambda d: d.put('WENT|f|cpu_probe.py', 'WENT|l|cpu_probe.py'), must='unexpected_in_watch4')
    case('P1_file_not_collected', 10, 'P1', lambda d: d.drop_at(d.file_at(W + '/watch_241_v4.py')), must='watch_241_v4.py')
    case('P2_version', 10, 'P2', logrow('watch_start', 'version', 'v3'), must='version')
    case('P2_mx_state', 10, 'P2', logrow('mx_ended', 'state', 'completed_controlled_stopped'), must='mx_ended state')
    case('P2_peak', 10, 'P2', logrow('smoke_passed', 'peak_used_mib', 16385), must=' <= 16384')
    case('P2_peak_unknown', 10, 'P2', logrow('smoke_passed', 'peak_used_mib', None), must=' <= 16384')
    case('P2_steps', 10, 'P2', logrow('smoke_passed', 'steps', 49), must=' >= 50')
    case('P2_smoke_left', 10, 'P2', logrow('smoke_stopped', 'left', [4000061]), must='smoke processes left')
    case('P2_arm_rc', 10, 'P2', logrow('start_script', 'rc', 3, run_id=MY), must='arm start rc')
    case('P2_arm_stop', 10, 'P2', logrow('start_script', 'stops', ['STOP: space'], run_id=MY), must='arm start stops')
    case('P2_launched_pid', 10, 'P2', logrow('arm_launched', 'job_pid', '4000999'), must='arm_launched pid = job.pid')
    case('P2_order', 10, 'P2', rowsedit('watch.log', lambda rows: rows.insert(0, rows.pop(next(i for i, r in enumerate(rows) if r['event'] == 'arm_launched')))),
         must='order: start, mx_ended, smoke_passed, start script, launched')
    case('P3_leaf', 10, 'P3', edit('mx.terminal', ['result', 'completed_epochs'], 99), must='.result.completed_epochs')
    case('P3_leaf_type', 10, 'P3', edit('mx.terminal', ['elapsed_s'], 560000), must='.elapsed_s')
    case('P3_not_successful_on_both_sides', 10, 'P3', mx_not_successful, must='state')

    case('A1_entry_file', 10, 'A1', filef(DD + '/train_entry.py', 1, BAD), must='train_entry.py')
    case('A2_entry_file', 10, 'A2', filef(DD + '/entry_budget.py', 1, BAD), must='entry_budget.py')
    case('A3_seed2_file', 10, 'A3', filef(C2 + '/entry_samples.py', 1, BAD), must='entry_samples.py')
    case('A3_missing_on_both_sides', 10, 'A3', seq(lambda d: d.drop_at(d.file_at(C2 + '/entry_stop.py')),
                                                  lambda d: d.drop_at(d.file_at(DD + '/entry_stop.py'))), must='entry_stop.py')
    case('A4_addendum', 10, 'A4', filef(DD + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md', 1, BAD), must='addendum')
    case('A4_job_wrapper', 10, 'A4', filef(DD + '/job_formal_local.py', 1, BAD), must='job vs manifest')
    case('A5_deployed_member', 10, 'A5', filef(PATHS['frozen_roots'], 1, BAD), must='frozen/frozen_roots.json')
    case('A6_stop_request', 10, 'A6', lambda d: d.add('ENT|f|control/%s.stop_request.json' % MY), must='control_not_empty')
    case('A6_extra_module', 10, 'A6', lambda d: d.add('ENT|f|extra.py'), must='py_files')
    case('A6_pyc_count', 10, 'A6', field('PYC_CODE|', 1, '1'), must='pyc_in_deploy_dir')
    case('A6_no_control_folder', 10, 'A6', lambda d: d.drop('ENT|d|control'), must='missing')
    case('A7_seed2_job', 10, 'A7', filef(C2 + '/job/job.json', 1, BAD), must='job.json')
    case('A8_bound_source', 10, 'A8', filef(G.base_dataset_path, 1, BAD), must=G.base_dataset_path)

    case('B1_leaf', 10, 'B1', edit('config', ['fields', 'seed', 'value'], 1), must='.fields.seed.value')
    case('B1_bytes_only', 10, 'B1', append_bytes('config', b'\n'), must='config blob')
    case('B1_forged_consistently', 10, 'B1', forged_config(L), must='config file')
    case('B1k_key_more', 10, 'B1k', edit('config', ['fields', 'seed', 'value'], 1), must='.fields.seed.value')
    case('B1k_key_less', 10, 'B1k', edit('config', ['fields', 'exp_name', 'value'], MX), must='.fields.exp_name.value')
    case('B1r_read_key_less', 10, 'B1r', edit('config', ['fields', 'exp_name', 'value'], MX), must='exp_name')
    case('B1r_read_key_more', 10, 'B1r', edit('config', ['fields', 'load_num_workers', 'value'], 5), must='load_num_workers')
    case('B2_leaf', 10, 'B2', edit('payload', ['samples'], lambda v: v + 1), must='.samples')
    case('B2k_key_more', 10, 'B2k', edit('payload', ['batch'], 64), must='.batch')
    case('B2k_key_less', 10, 'B2k', edit('payload', ['cl417', 'arm'], 'M_X'), must='.cl417.arm')
    case('B3_decision', 10, 'B3', edit('application', ['decisions', 'load_num_workers'], 5), must='.decisions.load_num_workers')
    case('B4_file_list', 10, 'B4', edit('frozen_roots', ['roots', 0, 'file_list_sha256'], BAD), must='.roots[0].file_list_sha256')
    case('B5_binding', 10, 'B5', edit('job', ['frozen_sha', 'frozen_roots.json'], BAD), must='.frozen_sha.frozen_roots.json')
    case('B7_searched_is_not_deployed', 10, 'B7', filef(DD + '/entry_config.py', 1, BAD), must='searched = deployed entry_config.py')
    case('B8_payload_bytes', 10, 'B8', append_bytes('payload', b'\n'), must='payload blob')
    case('B8_forged_consistently', 10, 'B8', forged_payload(L), must='payload file')

    case('C1_list', 10, 'C1', filef('%s/data/h5_trainorder/%s/file_list.pkl' % (IN, root), 1, BAD), must=root)
    case('C1_seal', 10, 'C1', append_bytes('seal', b'\n'), must='seal blob')
    case('C1_seal_file', 10, 'C1', filef(PATHS['seal'], 1, BAD), must='seal file')
    case('C2_file_more', 10, 'C2', lambda d: d.add(file_line(IN + '/extra.bin', BAD, 1, 1795196163.0)), must='./extra.bin')
    case('C2_file_less', 10, 'C2', lambda d: d.drop_at(d.file_at(IN + '/frozen/frozen_h_manifest.jsonl')), must='./frozen/frozen_h_manifest.jsonl')
    case('C3_target', 10, 'C3', first('LINK|', 1, '/mnt/evo/thsxw/elsewhere/0.h5'), must=' target')
    case('C3_size', 10, 'C3', first('LINK|', 3, '1'), must=' size')
    case('C3_link_less', 10, 'C3', lambda d: d.drop_at(d.first('LINK|')), must='link count')
    case('C4_artifact', 10, 'C4', edit('config', ['fields', 'train_roots', 'value', 0, 'artifact_sha256'], BAD), must=root)
    case('C5_unbound_h5', 10, 'C5', lambda d: d.add('OPENH5|%s|1:1|/mnt/evo/thsxw/elsewhere/0.h5' % worker), must='ino')

    case('D1_nice', 10, 'D1', field('PROC|%s|' % JOB_PID, 5, '10'), must='nice')
    case('D1_parent', 10, 'D1', field('PROC|%s|' % ENTRY_PID, 3, '1'), must='entry parent')
    case('D1_owner', 10, 'D1', field('PROC|%s|' % ENTRY_PID, 2, 'root'), must='owners')
    case('D1_two_entries', 10, 'D1', lambda d: d.add('ENTRY|' + worker), must='entry processes')
    case('D1_interpreter_everywhere', 10, 'D1', other_interpreter, must='interpreter link')
    case('D1_forged_payload', 10, 'D1', forged_payload(L), must='job argv')
    case('D2_job_cpu_variable', 10, 'D2', lambda d: d.add('ENV|%s|MKL_CBWR=COMPATIBLE' % JOB_PID), must='job MKL_CBWR')
    case('D2_worker_variable_less', 10, 'D2', lambda d: d.drop('ENV|%s|PYTHONHASHSEED=' % worker), must='%s PYTHONHASHSEED' % worker)
    case('D2_job_environ_unreadable', 10, 'D2', field('ENV_READ|%s|' % JOB_PID, 2, 'unreadable'), must='%s environ' % JOB_PID)
    case('D2_no_worker_h5_in_entry', 10, 'D2', workers_gone(G.workers, h5_to_entry=True), must='loader workers compared > 0')
    case('D3_code_after_margin', 10, 'D3', filef(DD + '/train_entry.py', 4, '%.9f' % (G.job_t + 2.1)), must=DD + '/train_entry.py')
    case('D3_bound_source', 10, 'D3', filef(G.base_dataset_path, 4, late), must=G.base_dataset_path)
    case('D3_installed_script', 10, 'D3', filef('%s/scripts/%s' % (W, G.arm_rel), 4, late), must='%s/scripts/%s' % (W, G.arm_rel))
    case('D3_installed_probe', 10, 'D3', filef(W + '/cpu_probe.py', 4, late), must=W + '/cpu_probe.py')
    case('D3_pyc', 10, 'D3', first('PYC|', 2, late), must='pyc')
    case('D3_link', 10, 'D3', first('LINK|', 2, late), must='link_or_target_changed_after_start')
    case('D3_link_target', 10, 'D3', first('LINK|', 5, late), must='link_or_target_changed_after_start')
    case('D3_config_after_entry', 10, 'D3', filef(cfg_file, 4, '%.9f' % (G.entry_t + 2.5)), must='config_changed_after_entry_start')
    case('D4_sixteen_keys', 10, 'D4', jedit('run_record', lambda o: o['source_sha256'].pop('base_dataset.py')), must='source_sha256 base_dataset.py')
    case('D4_eighteen_keys', 10, 'D4', jedit('run_record', lambda o: o['source_sha256'].update({'extra.py': BAD})), must='source_sha256 keys')
    case('D4_constant', 10, 'D4', edit('run_record', ['source_sha256', 'base_dataset.py'], BAD), must='source_sha256 base_dataset.py')
    case('D4_lineage', 10, 'D4', edit('lineage', ['root_id'], MX), must='lineage root')
    case('D5_value', 10, 'D5', edit('run_record', ['values', 'exp_name'], MX), must='exp_name')
    case('D6_python', 10, 'D6', edit('run_record', ['python_version'], '0'), must='python_version')
    case('D6_seed2_record_changed', 10, 'D6', append_bytes('s2.run_record', b'\n'), must='seed-2 run record on 241 = saved 11-22')
    case('D7_sampler', 10, 'D7', event('sampler_record', ['batch_size'], 64), must='.batch_size')
    case('D7_trainer_kwargs', 10, 'D7', event('trainer_kwargs', ['kwargs', 'max_epochs'], '99'), must='.kwargs.max_epochs')
    case('D7_event_less', 10, 'D7', without('events', 'optimizer_resolved'), must='optimizer_resolved')
    case('D7_seed2_events_changed', 10, 'D7', append_bytes('s2.events', b'\n'), must='seed-2 events on 241 = saved 11-22')
    case('D7s_torch_state', 10, 'D7s', event('seeded', ['torch_state_sha256'], BAD), must='torch_state_sha256')
    case('D7s_seed', 10, 'D7s', event('seeded', ['seed'], 20261008), must='registered seed')
    case('D7s_event_less', 10, 'D7s', without('events', 'seeded'), must='seeded events')
    case('D7s_mx_present_changed', 10, 'D7s', edit('mx.seeded', ['python_state_sha256'], BAD), must='.python_state_sha256')
    case('D7s_mx_present_absent', 10, 'D7s', lambda d: d.gone('mx.seeded'), must='M_X present seeded event collected')
    case('D7s_mx_present_no_event', 10, 'D7s', lambda d: d.put('HEAD|mx.seeded|', 'ABSENT|event:mx.seeded|absent|' + PATHS['mx.seeded']),
         must='M_X present seeded event collected')
    case('D7s_mx_present_unreadable', 10, 'D7s', unreadable('mx.seeded'), must='M_X present seeded event collected')
    case('D8_set', 10, 'D8', field('MANIFEST|run|', 4, BAD), must='loaded set = frozen set (sorted SHA)')
    case('D8_count', 10, 'D8', field('MANIFEST|run|', 3, '1'), must='loaded lines')
    case('D8_sort_failed_on_both', 10, 'D8', seq(field('MANIFEST|run|', 4, 'sort_failed'), field('MANIFEST|frozen|', 4, 'sort_failed')),
         must='loaded set = frozen set (sorted SHA)')
    case('D8_lineage_manifest', 10, 'D8', edit('lineage', ['manifest_sha256'], BAD), must='manifest sha lineage = file')
    case('D8_failure_event', 10, 'D8', rowsedit('events', lambda rows: rows.append({'kind': 'run_failed', 'type': 'X', 'message': 'synthetic'})),
         must='no exception or failure event')
    case('D8_reseed', 10, 'D8', rowsedit('events', lambda rows: rows.append({'kind': 'data_order_seeded', 'data_order_seed': 20261007})), must='no reseed')
    case('D8_two_run_records', 10, 'D8', field('RUNS|', 1, '2'), must='run records found')
    case('D9_two_lines', 10, 'D9', start_lines(lambda s: s[:2]), must='lines')
    case('D9_four_lines', 10, 'D9', start_lines(lambda s: s + ['extra']), must='lines')
    case('D9_threshold', 10, 'D9', start_lines(lambda s: [s[0].replace('min_free_mib=16384', 'min_free_mib=8192'), s[1], s[2]]), must='threshold')
    case('D9_payload_threshold', 10, 'D9', edit('payload', ['corun', 'min_free_mib'], 8192), must='collected payload min_free_mib')
    case('D9_reason', 10, 'D9', start_lines(lambda s: [s[0].replace('reason=qualified', 'reason=none_qualified_bound_first_card_job_waits'), s[1], s[2]]),
         must='reason by the v3 rule')
    case('D9_capability', 10, 'D9', start_lines(lambda s: [s[0], s[1].replace('cpu_capability=AVX2', 'cpu_capability=AVX512'), s[2]]), must='state at entry')
    case('D9_rebuild_line', 10, 'D9', start_lines(lambda s: [s[0], s[1], s[2].replace('num_threads=24', 'num_threads=12')]), must='line 3')
    case('D9_probe_file', 10, 'D9', append_bytes('cpu_probe', b'x\n'), must='cpu_probe.txt = line 2')
    case('D9_job_out_copy', 10, 'D9', lambda d: sync_jobout(d, 'other\n'), must='job_start.start_gpu = the file')
    case('D10_diag_leaf', 10, 'D10', lambda d: d.set('rebuild_out', d.get('rebuild_out').replace(b'"mkl": true', b'"mkl": false')), must='.mkl')
    case('D10_param_file', 10, 'D10', filef(PRE + '/rebuild/nocuda/param_sha.json', 1, BAD), must='param_sha file')
    case('D10_state_file', 10, 'D10', filef(PRE + '/rebuild/nocuda/initial_model_state.pt', 1, BAD), must='state file')
    case('D11_sha', 10, 'D11', first('PYC|', 1, BAD), must='.pyc sha')
    case('D11_ctime_string', 10, 'D11', first('PYC|', 2, lambda s: s[:-1] + ('1' if s[-1] == '0' else '0')), must='.pyc ctime')
    case('D11_after_seed2_start', 10, 'D11', first('PYC|', 2, '1795000000.000000000'), must=" earlier than seed 2's start")
    case('D11_pyc_less', 10, 'D11', lambda d: d.drop_at(d.first('PYC|')), must='.pyc sha')

    case('H_phase_held', 30, ['phase_held', 'watcher_not_alive'], installed('held', 'gone', why='smoke processes left or peak 17000 above 16384'))
    case('H_phase_held_still_alive', 30, ['phase_held'], installed('held', 'alive', why='arm job ended at start: stopped_card'))
    case('H_held_by_the_gate', 30, ['alert', 'phase_held', 'watcher_not_alive'],
         installed('held', 'gone', alert=b'2026-11-28T10:00:00+0800 M_X ended failed\n', why="M_X ended 'run_failed', not 'completed_finished'"))
    case('H_alert_only', 30, ['alert'], installed('waiting_mx_end', 'alive', alert=b'2026-11-28T10:00:00+0800 gate\n'))
    case('H_alert_empty', 30, ['alert'], installed('waiting_mx_end', 'alive', alert=b''))
    case('H_alert_before_launched_checks', 30, ['alert'], seq(filef(W + '/cpu_probe.py', 1, BAD),
                                                             lambda d: d.add('WENT|f|ALERT_mx_not_successful')))
    for phase in ('waiting_mx_end', 'waiting_card', 'smoke', 'waiting_card_for_launch', 'launching'):
        case('H_watcher_dead_in_' + phase, 30, ['watcher_not_alive'], installed(phase, 'gone'))
    case('H_install_without_pid', 30, ['watcher_not_alive'], installed(None, 'no_pid'))
    case('H_watch_pid_unreadable', 30, ['watcher_not_alive'], installed('waiting_mx_end', 'unreadable'))
    case('H_dead_before_first_save', 30, ['watcher_not_alive'], installed(None, 'gone'))
    case('H_dead_with_torn_state', 30, ['watcher_not_alive'], installed(None, 'gone', state=b'{"my": {'))
    case('H_alert_with_torn_state', 30, ['alert'], installed(None, 'alive', alert=b'held\n', state=b'{"my": {'))
    case('H_dead_while_launching_deployed', 30, ['watcher_not_alive'], edit('state', ['my', 'phase'], 'launching'))
    case('H_launched_job_gone', 30, ['job_not_alive'], process_gone)
    case('H_launched_pid_of_another', 30, ['job_not_alive'], field('PROC|%s|' % JOB_PID, 7, lambda s: s.replace('/job_formal_local.py', '/other.py')))
    case('H_launched_no_pid_file', 30, ['job_not_alive'], seq(process_gone, lambda d: d.put('JOB|', 'JOB|-|absent'), lambda d: d.gone('job.pid')))
    case('H_launched_terminal', 30, ['arm_terminal'], seq(lambda d: d.set('terminal', b'{"reason":"own_process","state":"stopped_card"}\n'),
                                                         lambda d: d.add('ENT|f|job/terminal.json')))
    case('H_launched_gone_with_terminal', 30, ['arm_terminal', 'job_not_alive'],
         seq(process_gone, lambda d: d.set('terminal', b'{"state":"run_failed"}\n')))
    case('H_launched_terminal_unreadable', 30, ['arm_terminal'], unreadable('terminal'))
    case('H_terminal_with_unreadable_run_record', 30, ['arm_terminal'],
         seq(unreadable('run_record'), lambda d: d.set('terminal', b'{"state":"run_failed"}\n')))
    case('H_held_with_unusable_library', 30, ['phase_held'], installed('held', 'alive', why='synthetic hold'),
         swap=(LIB, appended(b"\nraise RuntimeError('altered copy')\n")))
    case('H_alert_with_altered_package_list', 30, ['alert'], installed('waiting_mx_end', 'alive', alert=b'gate\n'),
         swap=(PKG_LIST, replaced(b'dec90bb3', b'dec90bb4')))

    case('N_not_deployed', 20, ['watcher_not_installed'], undeployed)
    for phase in ('waiting_mx_end', 'waiting_card', 'smoke', 'waiting_card_for_launch', 'launching'):
        case('N_still_' + phase, 20, ['not_launched'], installed(phase, 'alive'))
    case('N_installed_no_state_yet', 20, ['not_launched'], installed(None, 'alive'))
    case('N_run_record_alone_absent', 20, ['no_run_record'], lambda d: d.gone('run_record'))
    case('N_launched_without_run_record', 20, ['no_device_event', 'no_open_h5', 'no_run_record', 'no_step_row'], before_run_record(G.workers))
    case('N_no_device_event', 20, ['no_device_event'], without('events', 'device'))
    case('N_no_step_row', 20, ['no_step_row'], field('STEPS|', 1, '0'))
    case('N_no_step_log', 20, ['no_step_row'], seq(field('STEPS|', 1, 'absent'), lambda d: d.add('ABSENT|file|absent|' + STEP_LOG)))
    case('N_no_open_h5', 20, ['no_open_h5'], lambda d: d.drop('OPENH5|'))
    case('N_no_workers', 20, ['no_open_h5'], workers_gone(G.workers))
    case('N_no_entry', 20, ['no_open_h5'], entry_not_found(G.workers))

    case('E_no_collect_end', 40, ['incomplete'], lambda d: d.drop('COLLECT_END|'))
    case('E_no_collect_end_though_held', 40, ['incomplete'], seq(edit('state', ['my', 'phase'], 'held'), lambda d: d.drop('COLLECT_END|')))
    case('E_cut_in_the_middle', 40, ['incomplete'], raw=lambda b: b[:len(b) // 2])
    case('E_empty', 40, ['incomplete'], raw=lambda b: b'')
    case('E_damaged_blob', 40, ['damaged_blob'], field('BLOB|payload|', 2, '0' * 64))
    case('E_blob_not_base64', 40, ['damaged_blob'], field('BLOB|config|', 3, lambda s: '!' + s[1:]))
    case('E_file_line_short', 40, ['unparsable'], lambda d: d.add('FILE|abc'))
    case('E_file_time', 40, ['unparsable'], filef(DD + '/train_entry.py', 4, ''))
    case('E_line_without_tag', 40, ['unparsable'], lambda d: d.add('bash: line 1: something'))
    case('E_unknown_tag', 40, ['unparsable'], lambda d: d.add('OTHER|x'))
    case('E_absent_event_of_another_tag', 40, ['unparsable'], lambda d: d.add('ABSENT|event:events|absent|' + PATHS['events']))
    case('E_required_line_missing', 40, ['unparsable'], lambda d: d.drop('WATCH|'))
    case('E_tag_not_accounted', 40, ['unparsable'], lambda d: d.drop('BLOB|start_gpu|'))
    case('E_two_outputs', 40, ['unparsable'], raw=lambda b: b + b)
    case('E_mx_shape_gets_no_verdict', 40, ['other_arm'], lambda d: d.put('ARM|', 'ARM|%s|%s' % (X, MX)))
    case('E_torn_state_watcher_alive', 40, ['state_unreadable'], installed(None, 'alive', state=b'{"my": {'))
    case('E_state_unreadable_watcher_alive', 40, ['state_unreadable'], seq(field('WATCH|', 3, 'alive'), unreadable('state')))
    case('E_run_record_unreadable', 40, ['run_record_unreadable'], unreadable('run_record'))
    case('E_events_unreadable', 40, ['events_unreadable'], unreadable('events'))
    case('E_events_unparsable', 40, ['events_unparsable'], append_bytes('events', b'{"kind":\n'))
    case('E_step_log_unreadable', 40, ['step_log_unreadable'],
         seq(field('STEPS|', 1, 'unreadable'), lambda d: d.add('ABSENT|file|unreadable|' + STEP_LOG)))
    case('E_entry_search_failed', 40, ['process_list_unreadable'], entry_not_found(G.workers, 'unreadable'))
    case('E_worker_search_failed', 40, ['process_list_unreadable'], workers_gone(G.workers, state='unreadable'))
    case('E_library_unusable', 40, ['error'], swap=(LIB, appended(b"\nraise RuntimeError('altered copy')\n")))
    case('E_library_leaves_collapsed', 40, ['reference'], swap=(LIB, appended(b"\n\ndef leaves(x, p='', out=None):\n    return {}\n")))
    case('E_library_read_and_different_constant', 40, ['reference'],
         swap=(LIB, appended(b"\n\ndef read_and_different(config_keys):\n    return READ_AND_DIFFERENT\n")))
    case('E_library_config_keys', 40, ['reference'], swap=(LIB, appended(b"\nCONFIG_KEYS = CONFIG_KEYS | {'.fields.seed.value'}\n")))
    case('E_library_run_id', 40, ['reference'], swap=(LIB, appended(b"\nMY_ID = 'another-run'\n")))
    case('E_package_list_altered', 40, ['reference'], swap=(PKG_LIST, replaced(b'dec90bb3', b'dec90bb4')))
    case('E_rebuild_record_one_run_altered', 40, ['reference'], swap=(REBUILD, replaced_last(b'"mkl": true', b'"mkl": false')))
    case('E_rebuild_record_both_runs_altered', 40, ['reference'], swap=(REBUILD, replaced(b'"num_threads": 24', b'"num_threads": 12')))
    case('E_output_exists', 40, ['output_exists'], preexist=True)
    return cases


def real_metas(real, G, base):
    """The saved real collector output from before deployment against what is registered and against this stand-in."""
    lines = [ln.rstrip('\r') for ln in real.decode('utf-8', 'replace').split('\n')]
    files = [ln.split('|', 6) for ln in lines if ln.startswith('FILE|') and ln.count('|') >= 6]
    inputs = {p[6][len(IN) + 1:]: p[1] for p in files if p[6].startswith(IN + '/')}
    links = [ln.split('|') for ln in lines if ln.startswith('LINK|') and ln.count('|') == 7]

    def before(seq_of_lines):
        return sorted(ln for ln in seq_of_lines if ln.startswith(BEFORE_DEPLOYMENT) and not ln.startswith(('ABSENT|blob:mx.', 'ABSENT|event:mx.')))

    got, want = before(lines), before(undeployed(base).lines)
    return [
        ('real: the seal blob is 5ded86b5', lines.count(blob_line('seal', G.seal)) == 1, ''),
        ('real: the seal file at its inferred path is 5ded86b5', [p[1] for p in files if p[6] == PATHS['seal']] == [SEAL_MY], PATHS['seal']),
        ('real: the 21 input files with P1 SHAs', len(G.inputs) == 21 and inputs == G.inputs, '%d found' % len(inputs)),
        ('real: the 20 links with their targets', len(links) == 20 and {p[7]: p[1] for p in links} == G.links, '%d found' % len(links)),
        ("real: states and absence lines = the stand-in's", got == want, 'differ: %s' % sorted(set(got) ^ set(want)) if got != want else '')]


# ---------------------------------------------------------------- running them
def run_case(verifier, work, n, case, data):
    stem = os.path.join(work, '%03d_%s' % (n, re.sub(r'[^A-Za-z0-9_]', '_', case['name'])))
    given, out = stem + '.collected.txt', stem + '.result.json'
    write_new(given, data)
    if case['preexist']:
        write_new(out, b'PRESENT\n')
    cmd, swapped = [sys.executable, '-I', '-B'], None
    if case['swap']:
        path, change = case['swap']
        with open(path, 'rb') as f:
            original = f.read()
        altered = change(original)
        need(altered != original, 'the altered copy changes nothing')
        copy_path = stem + '.altered_copy'
        write_new(copy_path, altered)
        cmd += ['-c', SWAP_SHIM, path, copy_path]
        swapped = {'in_place_of': path, 'original_sha256': sha(original), 'altered_sha256': sha(altered)}
    cmd += [verifier, given, out]
    try:
        p = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, timeout=600, cwd=work)
        rc, so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, so, se = 'timeout', e.stdout or b'', e.stderr or b''
    write_new(stem + '.stdout.txt', so)
    write_new(stem + '.stderr.txt', se)
    write_new(stem + '.cmd.json', jbytes({'cmd': cmd, 'rc': rc, 'input_sha256': sha(data), 'altered_copy': swapped}))
    return rc, so.decode('utf-8', 'replace'), se.decode('utf-8', 'replace'), out


def names_in(mismatch):
    """What a mismatch names: its own keys, and the item, key, file or part it holds."""
    return list(mismatch) + [str(mismatch[k]) for k in ITEM_FIELDS if k in mismatch]


def judge(case, rc, stdout, stderr, out):
    want, expect, bad, note = case['rc'], case['expect'], [], ''
    if rc != want:
        bad.append('rc %r, expected %r' % (rc, want))
    if 'Traceback' in stderr:
        bad.append('traceback on stderr')
    lines = [ln.rstrip('\r') for ln in stdout.split('\n') if ln.strip()]
    last = re.fullmatch(r'RESULT (\w+) checks=(\d+) failed=(\d+) items_compared=(\d+)', lines[-1]) if lines else None
    if not last or last.group(1) != WORD[want]:
        bad.append('last line %r' % (lines[-1] if lines else ''))
    if case['preexist']:
        with open(out, 'rb') as f:
            if f.read() != b'PRESENT\n':
                bad.append('the existing output was written over')
        if not any(ln.startswith('ERROR %s:' % expect[0]) for ln in lines):
            bad.append('no %s line' % expect[0])
        return bad, note
    try:
        with open(out, 'rb') as f:
            doc = json.loads(f.read().decode('utf-8'))
    except (OSError, ValueError) as exc:
        return bad + ['no result JSON: %r' % (exc,)], note
    if doc['result'] != WORD[want] or doc['exit'] != want:
        bad.append('JSON says %s %s' % (doc['result'], doc['exit']))
    if last and (int(last.group(2)), int(last.group(3)), int(last.group(4))) != (doc['checks'], len(doc['failed']), doc['items_compared']):
        bad.append('the last line and the JSON differ')
    verdicts = {r['id']: r for r in doc['results'] if r['pass'] is not None}
    if want in (0, 10):
        if sorted(verdicts) != sorted(IDS) or doc['checks'] != len(IDS):
            bad.append('check ids: %s' % sorted(set(verdicts) ^ set(IDS)))
        silent = [i for i in verdicts if not re.search(r'^(PASS|FAIL) %s +compared=' % i, stdout, re.M) or not verdicts[i]['scope']]
        if silent:
            bad.append('checks without a line or a scope: %s' % silent)
        note = 'failed=%s' % (','.join(doc['failed']) or 'none')
    if want == 0:
        wrong = [i for i, r in verdicts.items() if not r['pass'] or r['compared'] <= 0]
        if doc['failed'] or wrong:
            bad.append('not PASS: %s' % wrong)
            bad += ['%s: %s' % (i, json.dumps(verdicts[i]['mismatches'][:3], ensure_ascii=False)[:600]) for i in wrong]
    elif want == 10:
        hit = verdicts.get(expect)
        if not hit or hit['pass']:
            bad.append('%s did not fail' % expect)
        elif hit['error']:
            bad.append('%s failed by an error, not by a comparison: %s' % (expect, hit['error']))
        elif case['must'] and not any(name.endswith(case['must']) for m in hit['mismatches'] for name in names_in(m)):
            bad.append('%s failed, but not at %r: %s' % (expect, case['must'], json.dumps(hit['mismatches'][:3], ensure_ascii=False)[:600]))
    else:
        kinds = sorted(r['kind'] for r in doc['reasons'])
        note = 'kinds=%s' % ','.join(kinds)
        if kinds != sorted(expect):
            bad.append('kinds %s, expected %s; %s' % (kinds, sorted(expect), [r['why'][:300] for r in doc['reasons']]))
        if not all(r['why'] for r in doc['reasons']):
            bad.append('a reason without a why')
        if doc['checks'] != 0:
            bad.append('checks ran')
    return bad, note


def main():
    if len(sys.argv) not in (3, 4):
        print('usage: python -I -B rehearse_verify_poststart.py VERIFIER NEW_WORK_DIR [COLLECTED_MY_NOW]')
        print('REHEARSAL cases=0 failed=1')
        return 2
    n = failed = 0
    try:
        verifier, work = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
        need(os.path.isfile(verifier), 'no verifier at ' + verifier)
        need(not os.path.exists(work), '%s exists' % work)
        real = None
        if len(sys.argv) == 4:
            with open(sys.argv[3], 'rb') as f:
                real = f.read()
        os.mkdir(work)
        with open(verifier, 'rb') as f:
            verifier_sha = sha(f.read())
        print('verifier', verifier_sha, verifier)
        L, lib_sha = load_lib()
        G = context(L, lib_sha, real)
        base = build(L, G)
        cases = case_list(L, G)
        if real is not None:
            cases.append({'name': 'real_collector_before_deployment', 'rc': 20, 'expect': ['watcher_not_installed'], 'fn': None,
                          'raw': lambda b: real, 'preexist': False, 'must': None, 'swap': None})

        uncovered = sorted(set(IDS) ^ {c['expect'] for c in cases if c['rc'] == 10})
        unnamed = sorted(c['name'] for c in cases if c['rc'] == 10 and not c['must'])
        metas = [('case coverage: a mutation for each of the %d check ids' % len(IDS), not uncovered, str(uncovered or '')),
                 ('case names are unique', len({c['name'] for c in cases}) == len(cases), str(len(cases))),
                 ('every mutation names the item it must hit', not unnamed, str(unnamed or ''))]
        if real is not None:
            metas += real_metas(real, G, base)

        with open(os.path.abspath(__file__), 'rb') as f:
            me = sha(f.read())
        plan = {'rehearsal_sha256': me, 'verifier_sha256': verifier_sha, 'check_ids': IDS, 'seal_origin': G.seal_origin,
                'inputs_without_pinned_sha256': G.unpinned,
                'stand_in': 'synthetic; formats, blobs and sizes from v31; registered SHAs; SYNTHETIC label digests where nothing is registered',
                'meta': [{'name': name, 'expect': 'PASS'} for name, _, _ in metas],
                'cases': [{'name': c['name'], 'rc': c['rc'], 'expect': c['expect'], 'must': c['must'],
                           'altered_copy_of': c['swap'][0] if c['swap'] else None} for c in cases]}
        write_new(os.path.join(work, 'EXPECTED.json'), jbytes(plan))
        print('seal:', G.seal_origin)
        for path, digest in sorted(G.unpinned.items()):
            print('no pinned SHA:', digest, path)

        for name, ok, detail in metas:
            n += 1
            failed += not ok
            print('%s meta %s %s' % ('PASS' if ok else 'FAIL', name, detail))

        for i, c in enumerate(cases, 1):
            n += 1
            try:
                d = base.copy()
                if c['fn']:
                    changed = c['fn'](d)
                    d = changed if isinstance(changed, Doc) else d
                data = d.render()
                if c['raw']:
                    data = c['raw'](data)
                elif c['fn'] and data == base.render():
                    raise ValueError('the change changed nothing')
                rc, stdout, stderr, out = run_case(verifier, work, i, c, data)
                bad, note = judge(c, rc, stdout, stderr, out)
            except Exception as exc:
                rc, bad, note = None, ['case not run: %r' % (exc,)], ''
            failed += bool(bad)
            print('%s case %03d %-42s rc=%s expected=%s%s %s' % ('FAIL' if bad else 'PASS', i, c['name'], rc, c['rc'],
                                                              ' ' + ','.join([c['expect']] if isinstance(c['expect'], str) else c['expect']) if c['expect'] else '', note))
            for b in bad:
                print('      ! %s' % b)
            sys.stdout.flush()
    except Exception:
        failed += 1
        print('STOP: %s' % traceback.format_exc().rstrip())
    print('REHEARSAL cases=%d failed=%d' % (n, failed))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
