"""CL534 section 3 and note 02 A3: read the saved raw output of the one 241 query.  Local; nothing is sent.

(1) versions beside WSL's; (2) the external-command answers that the package depends on, compared with what the package needs; (3) the
watcher's own cards(), taken from the package's bytes, over the real nvidia-smi output, with /proc owners as the query saw them.
The expectations are written here before this script's first run, after the raw output had been looked at; the report says so.

usage: python -I -B read_query_241.py QUERY_RECORD_DIR"""
import ast, hashlib, importlib.util, json, os, re, sys, types

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cl417_lib', os.path.join(os.path.dirname(HERE), '20261122_cl526', 'cl417_lib.py'))
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
rec = sys.argv[1]
rd = lambda n: L.rd(os.path.join(rec, n)).decode('utf-8').replace('\r\n', '\n')
out = rd('query.stdout.txt').split('\n')
tagged = {}
for ln in out:
    if re.match(r'^[A-Z0-9_]+\|', ln):
        tagged.setdefault(ln.split('|', 1)[0], []).append(ln.split('|', 1)[1])


def section(title):
    got = []
    for ln in out[out.index('## ' + title) + 1:]:
        if ln.startswith('## ') or ln.startswith('@@ '):
            return got
        got.append(ln)
    return got


R = L.Report()
wsl_py = re.search(r'(\d+\.\d+\.\d+)', rd('wsl_python.txt')).group(1)
wsl_bash = re.search(r'version (\S+)', rd('wsl_bash.txt')).group(1)
py_watch = tagged['PYTHON3_WATCHER'][0].split('|')[2].split()[1]
py_entry = tagged['PYTHON_ENTRY_AND_PROBE'][0].split('|')[2].split()[1]
bash = tagged['BASH'][0].split('|')[1]
print('VERSIONS watcher_python 241=%s WSL=%s | bash 241=%s WSL=%s | entry_and_probe_python 241=%s WSL_standin=%s' % (py_watch, wsl_py, bash, wsl_bash, py_entry, wsl_py))
R.same('Q1', 'the interpreters that run the watcher and the scripts equal WSL', [('python', wsl_py, py_watch), ('bash', wsl_bash, bash)])
W = L.D26 + 'records/package_build_01/package/'
pkg = {}
for ln in L.rd(L.D26 + 'records/rehearsal_01/package.sha256').decode('utf-8').splitlines():
    h, n = ln.split(None, 1)
    pkg[n.lstrip('*').replace('./', '', 1)] = h
install = L.rd(W + 'install_watch4_241.sh', pkg['install_watch4_241.sh']).decode('utf-8')
R.same('Q2', "v3's three installed scripts are what installer lines 18-24 demand", list(zip(('arm', 'b2', 'b3'), L.block(install, 'V3_SHA_EOF'), tagged['V3_SHA'])))
local = [x for x in rd('local_pieces.txt').split('\n') if x.startswith('PIECE|')]
R.same('Q3', 'head, sed and tail cut the same three pieces on 241', [(str(i), a, 'PIECE|' + b) for i, (a, b) in enumerate(zip(local, tagged['PIECE']))])
start = L.rd(W + 'start_241_my_cl526.sh', pkg['start_241_my_cl526.sh']).decode('utf-8')
want = dict(kv.split('=', 1) for kv in re.search(r'^RB_WANT="(.*)"$', start, re.M).group(1).split(' '))
got = dict(x.split('|', 1) for x in tagged['FIELD'])
pairs = [(k, want['seeded_torch_state_sha256' if k == 'torch_state_sha256' else k], got.get(k))
         for k in ('param_bytes_sha256', 'initial_model_state_sha256', 'torch_state_sha256', 'cpu_capability', 'torch', 'num_threads')]
pairs.append(('file_sha256', want['file_sha256'], tagged['PT_SHA'][0]))
R.same('Q4', "field() and sha256sum on 241's real rebuild output give what step 6b demands", pairs)
R.same('Q5', 'shell constructs on 241', [
    ('state_of', 'HOME=set:/home/thsxw|ATEN_CPU_CAPABILITY=unset|MKL_CBWR=unset', tagged['STATE_OF'][0]),
    ('sha256sum -c --quiet -', '0', tagged['SHA_C_QUIET_RC'][0]), ('PIPESTATUS', '0 1', tagged['PIPESTATUS'][0]),
    ('nice', '0|shell_ni=0', tagged['NICE'][0]), ('pgrep rc with no watcher', '1', tagged['PGREP_WATCHER_RC'][0])])
R.same('Q6', 'what the gate reads of M_X v2', [('job.pid, owner, priority', '3011940|uid=1000090|own_uid=1000090|ni=0', tagged['MX_JOB_PID'][0]),
                                             ('argv holds the exact job path once', '1', tagged['MX_ARGV_EXACT'][0])])
R.same('Q7', 'paths the installer requires absent', [(p, p + '|absent', next((x for x in tagged['PATH_STATE'] if x.startswith(p + '|')), None))
                                                  for p in ('my_r2/code', 'my_r2/runtime', 'my_r2/prestart', 'smoke/my_r2_b2', 'smoke/my_r2_b3', 'ctl/watch4')])

watch = L.rd(W + 'watch_241_v4.py', pkg['watch_241_v4.py']).decode('utf-8')
tree = ast.parse(watch)
keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name == 'cards')
        or (isinstance(n, ast.Assign) and any(getattr(t, 'id', None) in ('MIN_FREE', 'MPS_NAME', 'CARDS') for tup in n.targets
                                                for t in (tup.elts if isinstance(tup, ast.Tuple) else (tup,))))]
owner = {int(p): int(u) for p, u in (x.split('|') for x in tagged['APP'])}


def stat_standin(path):
    pid = int(path.rsplit('/', 1)[1])
    if pid not in owner:
        raise OSError(2, 'not among the queried PIDs')
    return types.SimpleNamespace(st_uid=owner[pid])


own_uid = int(re.search(r'uid=(\d+)', tagged['AT'][0]).group(1))
table, csv = '\n'.join(section('table')) + '\n', '\n'.join(section('watcher cards')) + '\n'
env = {'re': re, 'os': types.SimpleNamespace(stat=stat_standin), 'UID': own_uid, 'smi': lambda args: csv if args else table}
exec(compile(ast.Module(body=keep, type_ignores=[]), 'cards_of_watch_241_v4', 'exec'), env)
cards = env['cards']()
print('CARDS %s' % json.dumps(cards, sort_keys=True))
c = cards.get('00000000:04:00.0', {})
R.same('Q8', "the watcher's cards() on 241's real output, GPU1", [
    ('free', 13195, c.get('free')), ('own is M_X entry', [3012027], c.get('own')), ('others', [2461664, 2465822, 2469712], c.get('others')),
    ('mps', 0, c.get('mps')), ('qualifies', False, c.get('qualifies'))])
tail = table[table.find('Processes:'):].split('\n')
R.same('Q9', "the start script's line 19-23 answers parse", [
    ('bus', '00000000:04:00.0', ''.join(section('start script line 19')).replace(' ', '')),
    ('used', '19412', ''.join(section('start script line 20')).strip()), ('total', '32607', ''.join(section('start script line 21')).strip()),
    ('compute apps', 9, len([x for x in section('start script line 22') if x.strip()])),
    ('line 23 count', 0, len([x for x in tail if re.search(r' M |nvidia-cuda-mps-server', x)])),
    ('df avail is an integer', True, ''.join(section('start script line 27')).isdigit())])
print('NOT COMPARED: the nvidia-smi answers with an MPS client present, `ps` output of a real job, real torch, the installer and start script themselves')
sys.exit(R.end())
