"""Supplement 09 section 3.1 verifier.  Frozen before its first run.  Inputs: the collector's output from 241, plus references bound by SHA.

Question: does M_X v2 run the registered code and configuration?
Registered = seed 20261007's formal launch (CL128) and entry rev11 (CL117), changed only by the substitutions written out in config_expected()
and payload_expected() below.  The frozen design section 5.3 allows: filtered list, derived samples/steps, run identity, output paths.
Supplements 04/07 add: the data location on 241.  The payload also has wording/record keys that differ; they are named one by one.

Every check prints how many items it compared and every mismatch.  Nothing is tolerated except the 2 s clock margin for
"file unchanged since process start" (btime has 1 s resolution), which is written here before the run.

usage: python -I -B verify_31.py COLLECTED.txt REGEN_DIR OUT.json"""
import base64, collections, copy, hashlib, json, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
collected, regen, outpath = sys.argv[1:]
T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
FH = 'C:/Users/12254/.claude/file-history/8b03a9f6-435a-4847-995f-d13142dfcada/'
CLOCK_MARGIN_S = 2.0


def sha(b):
    return hashlib.sha256(b).hexdigest()


def bound(rel, want):
    b = open(T5 + rel, 'rb').read()
    if sha(b) != want:
        sys.exit('STOP: reference %s is %s, not %s' % (rel, sha(b), want))
    return b


def manifest(raw):
    out = {}
    for line in raw.decode('utf-8').splitlines():
        if line.strip():
            h, name = line.split(None, 1)
            out[name.lstrip('*').strip()] = h
    return out


CL117 = manifest(bound('cl117_port_entry/DELIVERY_MANIFEST_CL117.sha256', 'aa431b9fb3e9ef9fb5d74d17d84798c40cc6aa3400bacce162802656798d7464'))
CL128 = manifest(bound('cl128_seed2_launch_241/SHA256SUMS_CL128.txt', 'bf5eeb3b1b5a9ee6285ffb1d0024ccac76fc41baa0c386a5a905f9d5d4b46e81'))
S2P = json.loads(bound('cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json', '56daae5355d35f654032bd525fec45e1247ad3375f4d8d443ca917303945693e'))
P1 = json.loads(bound('cl417_exposure_retraining/lists/P1_P2_RESULT.json', '3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d'))
DIFF = json.loads(bound('cl417_exposure_retraining/launch/CONFIG_DIFF_restart_r2.json', '7fff7fcd4fb01a9031580a2108637592562a85a8fd1e9f4ae017da575675fb9f'))
START = bound('cl417_exposure_retraining/launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/start_241.sh', '152f35991664a0a9319e4b0ae5753377777d62d9c7dda6d93f995a6cb508126e').decode('utf-8')
STAT243 = bound('cl417_exposure_retraining/launch/h5_stat_243.txt', 'eb26eae393d6277ad0c44aebdfe6e6c7ae15db598376654587bdbced29a8afb3').decode()
T8 = json.loads(bound('cl107_formal_v3/T8_ROOTS_V3.json', '243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25'))

S2_CONFIG_SHA = '4e2cc2363f3483132830b1ac4e94c13fe574d757d9beec197b04af2106160a3f'  # CL128 report, entry command line
ADDENDUM_SHA = 'd847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6'
JOB_SHA = 'a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533'
SEAL_SHA = 'e041d14deff6701382b2a09de94a5d3d19c8ca015415e9c60159454dfd462720'
PAYLOAD_V2 = '6ea5b9af75388eaff3bfc4f3cfbbe484ea955657405d7f18fdea13808a0f16e8'
PAYLOAD_V1 = '8e7720ec2ab1755c2d682efc66dc515b9e4104b108c5e8ce8c7cc447c6c2e7cb'
H = '/home/thsxw/cl417_exposure/'
DD = H + 'mx_r2/code'
IN = H + 'mx_r2/inputs'
C2 = '/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007'
EVO = '/mnt/evo/thsxw/cl417_exposure/h5_trainorder'
V2, V1, S2ID = 'cl417-mx-s20261007-v2', 'cl417-mx-s20261007-v1', 'formal-s20261007-v1'
ENTRY_FILES = ['entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
               'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py']
ARM = P1['arms']['M_X']

# ---------------------------------------------------------------- parse the collector
files, blobs, procs, envs, links = {}, {}, {}, collections.defaultdict(dict), {}
openh5, ents, cards, pycs, mans = [], [], [], [], {}
host = interp = pyc_code = runs = end = None
for line in open(collected, encoding='utf-8', errors='replace'):
    line = line.rstrip('\r\n')
    tag, _, rest = line.partition('|')
    p = rest.split('|')
    if tag == 'HOST':
        host = p
    elif tag == 'INTERP':
        interp = p[0]
    elif tag == 'CARD':
        cards.append(p)
    elif tag == 'PROC':
        procs[p[0]] = {'owner': p[1], 'ppid': p[2], 'start': p[3], 'nice': p[4], 'exe': p[5], 'argv': '|'.join(p[6:]).rstrip('\t').split('\t')}
    elif tag == 'ENV':
        k, _, v = '|'.join(p[1:]).partition('=')
        envs[p[0]][k] = v
    elif tag == 'OPENH5':
        openh5.append(p)
    elif tag == 'ENT':
        ents.append(p)
    elif tag == 'FILE':
        files[p[5]] = {'sha': p[0], 'size': int(p[1]), 'mtime': float(p[2]), 'ctime': float(p[3]), 'mode': p[4]}
    elif tag == 'LINK':
        links[p[6]] = {'target': p[0], 'lctime': float(p[1]), 'size': p[2], 'mtime': p[3], 'ctime': float(p[4]), 'ino': p[5]}
    elif tag == 'PYC':
        pycs.append(p)
    elif tag == 'PYC_CODE':
        pyc_code = p[0]
    elif tag == 'RUNS':
        runs = p
    elif tag == 'MANIFEST':
        mans[p[0]] = p[1:]
    elif tag in ('BLOB', 'HEAD'):
        b = base64.b64decode(p[2])
        if sha(b) != p[1]:
            sys.exit('STOP: transfer of %s is damaged' % p[0])
        blobs[p[0]] = b
    elif tag == 'COLLECT_END':
        end = p[0]
if end is None:
    sys.exit('STOP: collector output is incomplete')

results = []


def check(cid, title, compared, bad, scope=''):
    ok = not bad and compared > 0
    results.append({'id': cid, 'title': title, 'pass': ok, 'compared': compared, 'mismatches': bad, 'scope': scope})
    print('%s %-5s compared=%-5d mismatches=%-3d %s' % ('PASS' if ok else 'FAIL', cid, compared, len(bad), title))
    for b in bad:
        print('      ! %s' % (json.dumps(b, ensure_ascii=False)[:400],))


def info(cid, title, data):
    results.append({'id': cid, 'title': title, 'pass': None, 'data': data})
    print('INFO %-5s %s: %s' % (cid, title, json.dumps(data, ensure_ascii=False)[:700]))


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
    return len(set(a) | set(b)), [{'key': k, 'expected': a.get(k, '<absent>'), 'found': b.get(k, '<absent>')} for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]


def fsha(path):
    return files.get(path, {}).get('sha', '<not collected>')


def same(pairs):
    return len(pairs), [{'item': n, 'expected': w, 'found': g} for n, w, g in pairs if w != g]


J = lambda name: json.loads(blobs[name])
btime, hz = int(host[2]), int(host[3])
pstart = lambda pid: btime + int(procs[pid]['start']) / hz
JOB, ENTRY = '3011940', '3012027'
pl = J('v2.payload')

print('collected at', host[1], 'to', end, 'host', host[0])
print('== A. code')
src = {n: CL117['rev11/src/' + n] for n in ENTRY_FILES}
check('A1', 'deployed entry files = CL117 delivered rev11', *same([(n, src[n], fsha(DD + '/' + n)) for n in ENTRY_FILES]))
check('A2', 'deployed entry files = entry_code_sha256 of the seed-2 payload', *same([(n, S2P['common']['entry_code_sha256'].get(n), fsha(DD + '/' + n)) for n in ENTRY_FILES]))
check('A3', 'deployed entry + job files = the files seed 2 has on 241', *same([(n, fsha(C2 + '/' + n), fsha(DD + '/' + n)) for n in ENTRY_FILES + ['job_formal_local.py']]))
check('A4', 'job wrapper = CL128 manifest; addendum = signed SHA', *same([
    ('job vs manifest', CL128['formal_241_corun/job_formal_local.py'], fsha(DD + '/job_formal_local.py')),
    ('job vs reported', JOB_SHA, fsha(DD + '/job_formal_local.py')),
    ('addendum', ADDENDUM_SHA, fsha(DD + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'))]))
members = re.findall(r'base64 -d > "\$DDIR/([^"]+)" <<\'B64_EOF\'\n(.*?)B64_EOF', START, re.S)
pairs = [(n, sha(base64.b64decode(b)), fsha(DD + '/' + n)) for n, b in members]
want_block = re.search(r"DEPLOY_WANT=\$\(cat <<'SHA_EOF'\n(.*?)SHA_EOF", START, re.S).group(1)
pairs += [('DEPLOY_WANT ' + n, h, fsha(DD + '/' + n)) for h, n in (ln.split(None, 1) for ln in want_block.splitlines())]
check('A5', 'deployed files = bytes and SHA list inside the sent start script 152f3599', *same(pairs))
py_want = sorted(ENTRY_FILES + ['job_formal_local.py'])
bad = [{'entry': e} for e in ents if e[0] not in ('f', 'd') or e[1].endswith('.pyc') or e[1].startswith('control/')]
py_got = sorted(e[1] for e in ents if e[1].endswith('.py'))
if py_got != py_want:
    bad.append({'py_files': py_got, 'expected': py_want})
if pyc_code != '0':
    bad.append({'pyc_in_deploy_dir': pyc_code})
deploy_names = set(n for n, _ in members) | {'frozen/frozen_h_manifest.jsonl'}
job_written = {'job/job.out', 'job/job.err', 'job/job.pid', 'job/start_gpu.txt', 'configs/%s.json' % V2, 'logs/%s.stdout' % V2, 'logs/%s.stderr' % V2}
bad += [{'unexpected_file': e[1]} for e in ents if e[0] == 'f' and e[1] not in deploy_names | job_written]
check('A6', 'deploy directory holds nothing else: no extra module, pyc, link or stop request', len(ents), bad)
check('A7', 'seed 2 on 241 still holds its delivered artifacts', *same([
    ('payload', CL128['formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json'], fsha(C2 + '/job/job_payload.json')),
    ('job.json', CL128['formal_241_corun/out/formal-s20261007-v1/job.00000000_04_00.0.json'], fsha(C2 + '/job/job.json')),
    ('application', CL128['formal_241_corun/out/formal-s20261007-v1/formal_application.json'], fsha(C2 + '/frozen/formal_application.json')),
    ('frozen_roots', CL128['formal_241_corun/out/formal-s20261007-v1/frozen_roots.json'], fsha(C2 + '/frozen/frozen_roots.json')),
    ('config', S2_CONFIG_SHA, fsha(C2 + '/configs/%s.json' % S2ID))]))
c = S2P['common']
pairs = [(e['real_path'], e['sha256']) for e in c['approved_environment_exceptions']]
pairs += [(c[k]['path'], c[k]['sha256']) for k in ('method_yaml', 'upstream_config_yaml')]
pl_dir = c['site_pth_bindings']['purelib'] + '/'
pairs += [(pl_dir + n, h) for n, h in c['site_pth_bindings']['files'].items()]
pairs += [(c['unitraj_root'] + '/' + n, h) for n, h in c['bound_source_sha256'].items()]
pairs += [(pl_dir + n, h) for n, h in c['bound_import_sha256'].items()]
bound_paths = sorted(set(p for p, _ in pairs))
check('A8', 'UniTraj source, yaml, bound imports, pth, exceptions = seed-2 SHAs', *same([(p, h, fsha(p)) for p, h in pairs]))

print('== B. configuration')
app2_sha, roots2_sha = fsha(DD + '/frozen/formal_application.json'), fsha(DD + '/frozen/frozen_roots.json')


def config_expected(base, run_id, root, app_sha, roots_sha):
    """Seed-2 effective config plus exactly these substitutions."""
    d = copy.deepcopy(base)
    code, wd, inputs = root + '/code', root + '/runtime', root + '/inputs'
    f = {k: v for k, v in d['fields'].items()}
    # identity and output paths
    f['exp_name']['value'] = run_id
    f['run_identity']['value'] = run_id
    f['write_domain']['value'] = wd
    f['output_dir']['value'] = wd + '/' + run_id
    f['controlled_stop']['value'] = {'control_path': code + '/control/%s.stop_request.json' % run_id}
    f['formal_run_application']['value'] = {'path': code + '/frozen/formal_application.json', 'sha256': app_sha}
    # filtered list, what derives from it, and where it lies
    f['frozen_h_manifest']['value'] = {'path': code + '/frozen/frozen_h_manifest.jsonl', 'sha256': ARM['frozen_manifest_sha256']}
    f['frozen_root_record']['value'] = {'path': code + '/frozen/frozen_roots.json', 'sha256': roots_sha}
    f['cache_path']['value'] = inputs + '/data'
    f['h5_path_map']['value'] = dict(f['h5_path_map']['value'], to_prefix=inputs)
    for r in f['train_roots']['value']:
        r['h5_dir'] = inputs + '/data/h5_trainorder/' + r['root_id']
        r['h_count'] = ARM['roots'][r['root_id']]['h_count']
    return d


def payload_expected(run_id, root):
    d = copy.deepcopy(S2P)
    code, wd, inputs = root + '/code', root + '/runtime', root + '/inputs'
    d['common'].update(exp_name=run_id, write_domain=wd, cache_path=inputs + '/data')
    d['common']['h5_path_map']['to_prefix'] = inputs
    for r in d['roots']:
        f = ARM['roots'][r['root_id']]
        r.update(h5_dir=inputs + '/data/h5_trainorder/' + r['root_id'], h_count=f['h_count'], file_list_sha256=f['file_list_sha256'])
        r['basis']['path'] = code + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'
    d['samples'] = ARM['N']
    d['runs'][0].update(id=run_id, control_path=code + '/control/%s.stop_request.json' % run_id)
    d['steps'][0]['id'] = run_id
    d.update(deploy_dir=code, write_domain=wd)
    # record and wording keys (B7 shows that neither the job nor the entry acts on them)
    d['corun']['bus_order'] = ['00000000:04:00.0']
    d['rulings']['gpu_bus_allowed'] = ['00000000:04:00.0']
    d['corun']['ruling'] = 'RULINGS_2026-11-10_1401_corun.md c4ffd585faa6496d514c9d31d2de8e06866428974836569233c97165229b9df7 (seed-2 rule, applied unchanged by CL417)'
    d['corun']['start_record'] = 'job/start_gpu.txt (written by the start script: the card, its memory.used/memory.total and the number of compute processes)'
    d['local_budget_basis'] = {'quota_bytes': 'the seed-1 formal reservation (4 GiB), as for seed 2',
                               'free_floor_bytes': 'the CL118/CL123 floor, as for seed 2, applied to the output disk /mnt/disk1 of 243'}
    d['cl417'] = {'arm': 'M_X', 'p1_result_sha256': '3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d', 'inputs': inputs,
                  'filtered_frozen_h_manifest_sha256': ARM['frozen_manifest_sha256']}
    return d


s2c = J('s2.config')
check('B1', 'effective config v2 = seed-2 config + named substitutions, every leaf', *deep(config_expected(s2c, V2, H + 'mx_r2', app2_sha, roots2_sha), J('v2.config')))
check('B1a', 'effective config v1 = seed-2 config + the same substitutions at v1 paths', *deep(config_expected(s2c, V1, H + 'mx', sha(blobs['v1.application']), sha(blobs['v1.frozen_roots'])), J('v1.config')))
check('B2', 'job payload v2 = seed-2 payload + named substitutions, every leaf', *deep(payload_expected(V2, H + 'mx_r2'), pl))
a = J('s2.application')
a['runs'][0].update(run_identity=V2, output_dir=H + 'mx_r2/runtime/' + V2)
a['runs'][0]['controlled_stop']['control_path'] = DD + '/control/%s.stop_request.json' % V2
check('B3', 'formal application v2 = seed 2 + identity and paths', *deep(a, J('v2.application')))
fr = J('s2.frozen_roots')
for r in fr['roots']:
    r['file_list_sha256'] = ARM['roots'][r['root_id']]['file_list_sha256']
    r['acceptance']['basis']['path'] = DD + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'
check('B4', 'frozen root record v2 = seed 2 + filtered list SHAs and path', *deep(fr, J('v2.frozen_roots')))
jj = J('s2.job')
jj['job_payload_sha256'] = PAYLOAD_V2
jj['frozen_sha'] = {'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': ADDENDUM_SHA, 'formal_application.json': app2_sha,
                    'frozen_h_manifest.jsonl': ARM['frozen_manifest_sha256'], 'frozen_roots.json': roots2_sha}
check('B5', 'job.json v2 binds exactly these files', *deep(jj, J('v2.job')))


def flat_as_generated(x, p='', out=None):
    """The flattening CONFIG_DIFF_restart_r2.json was made with."""
    out = {} if out is None else out
    if isinstance(x, dict):
        for k, v in x.items():
            flat_as_generated(v, p + '.' + k, out)
    elif isinstance(x, list) and x and all(isinstance(v, dict) for v in x):
        for i, v in enumerate(x):
            flat_as_generated(v, p + '[%d]' % i, out)
    else:
        out[p] = x
    return out


def canon(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False)


NAMES = {'job_payload.json': 'payload', 'formal_application.json': 'application', 'frozen_roots.json': 'frozen_roots', 'job.json': 'job'}
found, strict_found, strict_listed, n = set(), set(), set(), 0
for fn, b in NAMES.items():
    old, new = J('v1.' + b), J('v2.' + b)
    A, B = flat_as_generated(old), flat_as_generated(new)
    n += len(set(A) | set(B))
    for k in set(A) | set(B):
        if A.get(k) != B.get(k):
            found.add((fn, k, canon(A.get(k)), canon(B.get(k))))
    A, B = leaves(old), leaves(new)
    for k in set(A) | set(B):
        if A.get(k) != B.get(k):
            strict_found.add((fn, k, A.get(k, 'null'), B.get(k, 'null')))
listed = set()
for r in DIFF['mx']:
    listed.add((r['file'], r['key'], canon(r['old']), canon(r['new'])))
    A, B = leaves(r['old'], r['key']), leaves(r['new'], r['key'])
    for k in set(A) | set(B):
        if A.get(k) != B.get(k):
            strict_listed.add((r['file'], k, A.get(k, 'null'), B.get(k, 'null')))
bad = [{'on_241_not_listed': x} for x in sorted(found - listed)] + [{'listed_not_on_241': x} for x in sorted(listed - found)]
bad += [{'scalar_level_on_241_not_listed': x} for x in sorted(strict_found - strict_listed)] + [{'scalar_level_listed_not_on_241': x} for x in sorted(strict_listed - strict_found)]
if len(DIFF['mx']) != len(listed):
    bad.append({'duplicate_rows_in_diff_file': len(DIFF['mx']) - len(listed)})
check('B6', 'deployed v1 -> deployed v2 differences = CONFIG_DIFF_restart_r2 7fff7fcd (%d rows), also at scalar level' % len(DIFF['mx']), n, bad)
code_text = open(C + 'launch/job_formal_local.py', encoding='utf-8').read()
for n_ in ENTRY_FILES:
    code_text += open(T5 + 'cl117_port_entry/rev11/src/' + n_, encoding='utf-8').read()
toks = ["'bus_order'", "'fallback_bus'", "'gpu_bus_allowed'", "'local_budget_basis'", "'rulings'", "'start_record'", "'cl417'", "['corun']['ruling']"]
check('B7', 'record/wording payload keys are read by neither the job nor the entry', *same([(t, 0, code_text.count(t)) for t in toks]), scope='literal key search in 14 files')
check('B8', 'payload SHAs as delivered on 11-21', *same([('v2', PAYLOAD_V2, sha(blobs['v2.payload'])), ('v1', PAYLOAD_V1, sha(blobs['v1.payload']))]))

print('== C. training list and data')
pairs = []
for rid, f in sorted(ARM['roots'].items()):
    pairs.append((rid, f['file_list_sha256'], fsha('%s/data/h5_trainorder/%s/file_list.pkl' % (IN, rid))))
pairs += [('inputs manifest', ARM['frozen_manifest_sha256'], fsha(IN + '/frozen/frozen_h_manifest.jsonl')),
          ('deployed manifest', ARM['frozen_manifest_sha256'], fsha(DD + '/frozen/frozen_h_manifest.jsonl')),
          ('seal file', SEAL_SHA, sha(blobs['seal']))]
check('C1', '20 filtered lists + manifest = P1/P2 sealed result', *same(pairs))
pairs = [('./' + p[len(IN) + 1:], h) for p, h in ((p, v['sha']) for p, v in files.items() if p.startswith(IN + '/'))]
got = dict(pairs)
seal = manifest(blobs['seal'])
check('C2', 'input files = stage A seal, no file more or less', *same([(k, seal.get(k), got.get(k)) for k in sorted(set(seal) | set(got))]))
stat = {}
for ln in STAT243.splitlines():
    s, m, name = ln.split()
    stat[name.split('/')[0]] = (s, m)
pairs, ino = [], {}
for rid in sorted(ARM['roots']):
    ln = links.get('%s/data/h5_trainorder/%s/0.h5' % (IN, rid), {})
    pairs += [(rid + ' target', '%s/%s/0.h5' % (EVO, rid), ln.get('target')), (rid + ' size', stat[rid][0], ln.get('size')), (rid + ' mtime', stat[rid][1], ln.get('mtime'))]
    ino[ln.get('ino')] = rid
pairs.append(('link count', 20, len(links)))
check('C3', '20 links point at evo; size + mtime = 243 originals', *same(pairs))
check('C4', 'root artifact SHAs in the config = formal root table', *same([(r['root_id'], {x['root_id']: x['artifact_sha256'] for x in T8['roots']}.get(r['root_id']), r['artifact_sha256']) for r in J('v2.config')['fields']['train_roots']['value']]),
      scope='the 481 GB were hashed by the entry at start (it refuses to train otherwise); not hashed again now, see D3')
bad = [{'pid': p[0], 'opened': p[2]} for p in openh5 if p[1] not in ino]
check('C5', 'every .h5 open in an M_X process is one of the 20 bound files (device:inode)', len(openh5), bad, scope='one snapshot')

print('== D. the running processes')
jp, ep = procs[JOB], procs[ENTRY]
py = pl['interpreter']
cfg_sha = sha(blobs['v2.config'])
check('D1', 'job and entry: command lines, executable, parentage bind these bytes', *same([
    ('job argv', [py, '-B', '-I', '-S', DD + '/job_formal_local.py', DD + '/job/job_payload.json', PAYLOAD_V2, DD + '/job/job.json', fsha(DD + '/job/job.json')], jp['argv']),
    ('entry argv', [py, '-B', DD + '/train_entry.py', '--mode', 'train', '--config', DD + '/configs/%s.json' % V2, '--config-sha256', cfg_sha], ep['argv']),
    ('config file sha', cfg_sha, fsha(DD + '/configs/%s.json' % V2)),
    ('job exe', interp, jp['exe']), ('entry exe', interp, ep['exe']), ('entry parent', JOB, ep['ppid']),
    ('owners', ['thsxw', 'thsxw'], [jp['owner'], ep['owner']]), ('nice', ['0', '0'], [jp['nice'], ep['nice']])]))
want_env = dict(S2P['runs'][0]['env'])
for k in ('ATEN_CPU_CAPABILITY', 'MKL_CBWR'):
    want_env[k] = None
kids = [p for p in procs if procs[p]['ppid'] == ENTRY]
check('D2', 'environment of entry and loader workers = seed-2 bound environment', *same([('%s %s' % (p, k), v, envs[p].get(k)) for p in [ENTRY] + kids for k, v in sorted(want_env.items())]), scope='only the bound variables were read')
limit = pstart(JOB) + CLOCK_MARGIN_S
watch = [p for p in files if (p.startswith(DD + '/') and (p.endswith('.py') or p.startswith(DD + '/frozen/') or p in (DD + '/job/job.json', DD + '/job/job_payload.json'))) or p.startswith(IN + '/') or p in bound_paths]
bad = [{'file': p, 'ctime': files[p]['ctime'], 'job_start': pstart(JOB)} for p in sorted(watch) if files[p]['ctime'] > limit]
bad += [{'bound_path_not_collected': p} for p in bound_paths if p not in files]
for p, v in sorted(links.items()):
    if v['lctime'] > limit or v['ctime'] > limit:
        bad.append({'link_or_target_changed_after_start': p, 'ctime': max(v['lctime'], v['ctime']), 'job_start': pstart(JOB)})
cf = files.get(DD + '/configs/%s.json' % V2)
if not cf or cf['ctime'] > pstart(ENTRY) + CLOCK_MARGIN_S:
    bad.append({'config_changed_after_entry_start': cf})
check('D3', 'code, config, lists, bound sources, links and H5 unchanged since the processes started (ctime)', len(watch) + 2 * len(links) + 1, bad,
      scope='ctime <= start + %.0f s; job start epoch %.2f, entry start epoch %.2f' % (CLOCK_MARGIN_S, pstart(JOB), pstart(ENTRY)))
rec, rec2 = J('v2.run_record'), J('s2.run_record')
lin = json.loads(blobs['v2.lineage'])
check('D4', "the entry's own run record binds the same config, sources and lineage", *same([
    ('config_file_sha256', cfg_sha, rec['config_file_sha256']), ('seed', 20261007, rec['seed']), ('run_identity', V2, rec['run_identity']),
    ('source_sha256', canon(S2P['common']['bound_source_sha256']), canon(rec['source_sha256'])),
    ('lineage kind', 'run_start', lin['kind']), ('lineage root', V2, lin['root_id']), ('lineage binding', rec['binding_config_sha256'], lin['binding_config_sha256'])]))


def resolved(cfg, values):
    filled = {k: v['value'] for k, v in cfg['fields'].items() if isinstance(v, dict) and 'value' in v and v['value'] != '__PENDING_DECISION__'}
    absent = sorted(k for k in filled if k not in values)
    return filled, absent


filled, absent = resolved(J('v2.config'), rec['values'])
_, absent2 = resolved(s2c, rec2['values'])
pairs = [(k, canon(v), canon(rec['values'][k])) for k, v in sorted(filled.items()) if k in rec['values']]
pairs.append(('fields not resolved, same set as seed 2', absent2, absent))
check('D5', 'values the running entry resolved = the deployed config, field by field', *same(pairs))
pairs = []
for k in ('packages', 'python_version', 'interpreter', 'env_whitelist', 'source_sha256', 'platform'):
    n_, b_ = deep(rec2[k], rec[k])
    pairs.append((k, [], b_))
check('D6', 'software seen by the entry = seed-2 run record (packages, Python, interpreter, env, sources, platform)', *same(pairs))


def events(name):
    d = collections.defaultdict(list)
    for ln in blobs[name].decode('utf-8').splitlines():
        e = json.loads(ln)
        d[e.get('kind')].append(e)
    return d


ev, ev2 = events('v2.events'), events('s2.events')
TIME_KEYS = ('t', 't_ns', 'time_ns', 'perf_s', 'seq', 'time')
bare = lambda e, *drop: {k: v for k, v in e.items() if k not in TIME_KEYS + drop}
n, bad = 0, []
for kind in ('seeded', 'sampler_record', 'device', 'optimizer_resolved', 'trainer_resolved', 'gpu_bus_checked'):
    k_, b_ = deep([bare(e) for e in ev2[kind]], [bare(e) for e in ev[kind]])
    n += k_
    bad += [dict(x, event=kind) for x in b_]


def kwargs(e):
    d = copy.deepcopy(bare(e))
    d['kwargs'].pop('default_root_dir', None)
    return d


k_, b_ = deep([kwargs(e) for e in ev2['trainer_kwargs']], [kwargs(e) for e in ev['trainer_kwargs']])
n += k_
bad += [dict(x, event='trainer_kwargs') for x in b_]
check('D7', 'seed state, sampler, device, optimizer, trainer as resolved = seed 2', n, bad, scope='all keys except times and the trainer output dir')
trace, built = ev['shuffle_trace'][0], ev['dataset_built'][0]
pairs = [('samples', ARM['N'], built['samples']), ('trace problems', [], trace['problems']),
         ('lengths per root, in root order', [ARM['roots'][r['root_id']]['h_count'] for r in pl['roots']], [x['length'] for x in trace['calls']]),
         ('seed', 20261007, ev['seeded'][0]['seed']), ('numpy state before build', ev['seeded'][0]['numpy_state_sha256'], trace['numpy_state_before_build']),
         ('same numpy state as seed 2', ev2['shuffle_trace'][0]['numpy_state_before_build'], trace['numpy_state_before_build']),
         ('no reseed', 0, len(ev['data_order_seeded'])), ('no exception or failure event', 0, len(ev['exception']) + len(ev['run_failed'])),
         ('manifest sha event = file', built['manifest_sha256'], mans['run'][0]), ('manifest sha lineage = file', lin['manifest_sha256'], mans['run'][0]),
         ('loaded lines', str(ARM['N']), mans['run'][1]), ('frozen lines', str(ARM['N']), mans['frozen'][1]),
         ('loaded set = frozen set (sorted SHA)', mans['frozen'][2], mans['run'][2]), ('run records found', ['1', '1'], runs)]
check('D8', 'the samples really loaded = the filtered list, seeded and ordered by the registered rule', *same(pairs))

print('== E. what built the payload')


def history(fid, ver):
    return open(FH + '%s@v%d' % (fid, ver), 'rb').read()


G, R = '569edbc232d6eb78', '5656cdd2fd61ee92'
ma = manifest(open(C + 'SHA256SUMS_CL417_STAGE_A.txt', 'rb').read())
ml = manifest(open(C + 'SHA256SUMS_CL417_LAUNCH.txt', 'rb').read())
gen = open(C + 'launch/make_payload_cl417.py', 'rb').read()
run = open(C + 'launch/run_start_241.py', 'rb').read()


def without_target(b, name):
    lines, out, i = b.split(b'\n'), [], 0
    while i < len(lines):
        if i + 1 < len(lines) and lines[i].lstrip().startswith(b'#') and lines[i + 1].lstrip().startswith(b'"%s":' % name.encode()):
            i += 2
            continue
        out.append(lines[i])
        i += 1
    return b'\n'.join(out)


at_launch = without_target(run, 'install-watch3')
check('E1', 'earlier bytes of the two edited files recovered from the session file history', *same([
    ('generator, stage A delivery', ma['./launch/make_payload_cl417.py'], sha(history(G, 2))),
    ('generator, launch delivery', ml['./launch/make_payload_cl417.py'], sha(history(G, 5))),
    ('generator, now', sha(gen), sha(history(G, 6))),
    ('runner, launch delivery', ml['./launch/run_start_241.py'], sha(history(R, 3))),
    ('runner, now', sha(run), sha(history(R, 8))),
    ('runner at 22:04, less mx-v2, = its 18:24 snapshot', sha(history(R, 7)), sha(without_target(at_launch, 'mx-v2')))]))
REG = regen + '/241/00000000_04_00.0/' + V2 + '/'
OUT = C + 'launch/out_r2/241/00000000_04_00.0/' + V2 + '/'
pairs = [(n_ + ' regenerated vs 11-21', sha(open(OUT + n_, 'rb').read()), sha(open(REG + n_, 'rb').read()))
         for n_ in ('job_payload.json', 'job.json', 'formal_application.json', 'frozen_roots.json', 'start_241.sh', 'MADE.json')]
pairs += [(n_ + ' regenerated vs 241', fsha(DD + '/' + d), sha(open(REG + n_, 'rb').read()))
          for n_, d in (('job_payload.json', 'job/job_payload.json'), ('job.json', 'job/job.json'),
                        ('formal_application.json', 'frozen/formal_application.json'), ('frozen_roots.json', 'frozen/frozen_roots.json'))]
check('E2', 'the current generator bytes reproduce what is deployed, byte for byte', *same(pairs))
ev_dir = C + 'evidence/start_mx-v2/'
rr = json.load(open(ev_dir + 'run_record.json', encoding='utf-8'))
out_bytes = open(ev_dir + 'stdout.txt', 'rb').read()
jobhead = [json.loads(x) for x in blobs['v2.jobout'].decode('utf-8', 'replace').splitlines()]
check('E3', 'the bytes sent at 22:04 = that start script', *same([
    ('script sha sent', sha(START.encode('utf-8')), rr['script_sha256']), ('stdout sha', rr['stdout_sha256'], sha(out_bytes)),
    ('job pid', JOB, rr['job_pid']), ('job.out job_start pid', int(JOB), jobhead[0].get('pid'))]))

info('I1', 'runner bytes at the 22:04 send', sha(at_launch))
info('I2', 'cards and driver now', cards)
info('I3', 'bound-source pyc files present (sha, ctime, path)', pycs)
s2card = re.search(r'GPU-3eb3c46a[0-9a-f-]+', open(T5 + 'cl128_seed2_launch_241/evidence/start/stdout.txt', encoding='utf-8').read())
info('I4', "seed 2's card uuid", s2card.group(0) if s2card else None)
info('I5', 'start record', blobs['v2.start_gpu'].decode())
info('I6', 'config keys that differ from seed 2', sorted(set(re.sub(r'\[\d+\]', '[i]', x['key']) for x in deep(s2c, J('v2.config'))[1])))
info('I7', 'payload keys that differ from seed 2', sorted(set(re.sub(r'\[\d+\]', '[i]', x['key']) for x in deep(S2P, pl)[1])))
info('I8', 'run record parts not under a verdict', {k: len(deep(rec2.get(k), rec.get(k))[1]) for k in ('launch_record', 'startup', 'import_report', 'reservation')})

verdicts = [r for r in results if r['pass'] is not None]
failed = [r['id'] for r in verdicts if not r['pass']]
doc = {'script_sha256': sha(open(__file__, 'rb').read()), 'collected_sha256': sha(open(collected, 'rb').read()), 'checks': len(verdicts),
       'items_compared': sum(r['compared'] for r in verdicts), 'failed': failed, 'results': results}
with open(outpath, 'x', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
print('VERDICT checks=%d items=%d failed=%s' % (len(verdicts), doc['items_compared'], failed if failed else 'none'))
sys.exit(1 if failed else 0)
