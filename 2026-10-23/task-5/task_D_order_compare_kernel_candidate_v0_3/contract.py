"""Fixed candidates only. Import has no host side effects."""
import re

CASES = ('V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7_SUPERVISOR', 'V7_DISCONNECT', 'V8')
MEMORY = 8 * 1024**3
TMP_SIZE = 256 * 1024**2
SHM_SIZE = 16 * 1024**2
UNITS = {case: 'cl52-'+case.lower().replace('_', '-')+'-4bfb057bdf344c01931afe5bac661af1.scope' for case in CASES}
UNIT_RE = re.compile(r'cl52-v(?:[1-6]|7-(?:supervisor|disconnect)|8)-[0-9a-f]{32}\.scope\Z')
THREAD_ENV = {k: '1' for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS',
                              'NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS')}


def choose_cpu(values):
    values = list(values)
    if not values or any(type(x) is not int or x < 0 for x in values): raise ValueError('invalid affinity')
    return min(values)


def check_affinity(actual, cpu):
    if type(cpu) is not int or list(actual) != [cpu]: raise ValueError('affinity mismatch')


def check_limits(values, case):
    memory = 512 * 1024**2 if case == 'V4' else MEMORY
    for key, want in {'memory.max': str(memory), 'memory.swap.max': '0', 'pids.max': '64'}.items():
        if values.get(key) != want: raise ValueError('effective '+key+' mismatch')


def properties(text):
    out = {}
    for line in text.splitlines():
        if '=' not in line: raise ValueError('invalid systemctl property')
        key, value = line.split('=', 1)
        if key in out: raise ValueError('duplicate systemctl property')
        out[key] = value
    return out


def check_scope(unit, cg, props):
    if not UNIT_RE.fullmatch(unit) or cg.split('/')[-1] != unit: raise ValueError('exact scope mismatch')
    wants = {'ControlGroup': cg, 'RuntimeMaxUSec': '45s', 'TimeoutStopUSec': '5s',
             'KillMode': 'control-group', 'SendSIGKILL': 'yes'}
    if any(props.get(k) != v for k,v in wants.items()): raise ValueError('scope lifetime mismatch')


def check_terminal_scope(row, unit):
    if type(row.get('exit_code')) is not int or row['exit_code'] != 0:
        raise RuntimeError('scope terminal query failed/unknown')
    p = properties(row['stdout'])
    if set(p) != {'LoadState','ActiveState','SubState','ControlGroup'}:
        raise RuntimeError('incomplete/unexpected terminal scope fields')
    if p['ActiveState'] != 'inactive' or p['SubState'] != 'dead':
        raise RuntimeError('scope not inactive/dead')
    if p['LoadState'] == 'not-found':
        if p['ControlGroup'] != '': raise RuntimeError('absent scope has cgroup')
    elif p['LoadState'] == 'loaded':
        cg = p['ControlGroup']
        if cg and (not cg.startswith('/') or '..' in cg.split('/') or cg.split('/')[-1] != unit):
            raise RuntimeError('terminal scope cgroup identity mismatch')
    else: raise RuntimeError('scope load state unknown')
    return p


def check_sigkill_evidence(code, markers, before, after):
    # util-linux 2.37.2 unshare --fork re-signals itself with WTERMSIG(child).
    # Direct Python Popen (no shell) therefore observes -9, NOT shell status137.
    ready = [r for r in markers if r.get('name') == 'namespace_ready']
    kill = [r for r in markers if r.get('name') == 'before_self_sigkill']
    if len(ready) != 1 or len(kill) != 1 or not ready[0].get('controlled_tasks'):
        raise RuntimeError('missing/duplicate readiness or SIGKILL stimulus marker')
    r, k = ready[0], kill[0]
    if r.get('case') != 'V7_SUPERVISOR' or k.get('case') != r['case']:
        raise RuntimeError('stimulus case mismatch')
    if not r.get('pid1') or r['pid1'].get('pid') != 1 or k.get('pid1') != r['pid1']:
        raise RuntimeError('stimulus PID1 identity mismatch')
    if k.get('signal') != 9 or k.get('target_pid') != 1 or k.get('operation') != 'os.kill(1, SIGKILL)':
        raise RuntimeError('wrong SIGKILL stimulus')
    if not (type(r.get('observed_ns')) is int and type(k.get('observed_ns')) is int
            and r['observed_ns'] < k['observed_ns'] and markers.index(r) < markers.index(k)):
        raise RuntimeError('stimulus ordering unknown')
    if type(code) is not int or code != -9:
        raise RuntimeError('UNKNOWN: unshare exit does not match direct SIGKILL propagation')
    def events(text):
        rows = [line.split() for line in text.splitlines()]
        if any(len(row) != 2 for row in rows): raise RuntimeError('memory events malformed')
        out = {k:int(v) for k,v in rows}
        if len(out) != len(rows) or 'oom_kill' not in out: raise RuntimeError('memory events incomplete')
        return out
    b, a = events(before), events(after)
    if set(b) != set(a) or any(a[k] < b[k] for k in b): raise RuntimeError('memory events changed schema/reset')
    if any(a[k] != b[k] for k in b if k.startswith('oom')):
        raise RuntimeError('OOM evidence conflicts with expected SIGKILL case')
    return {'expected_direct_popen_exit':-9,'marker_order_verified':True,'oom_delta':0}


def scope_argv(case, python, bootstrap, cpu):
    if case not in CASES: raise ValueError('unknown fixed case')
    check_affinity([cpu], cpu)
    memory = 512*1024**2 if case == 'V4' else MEMORY
    return ['systemd-run','--user','--scope','--collect','--quiet','--unit='+UNITS[case],
            '-p','MemoryMax='+str(memory),'-p','MemorySwapMax=0','-p','TasksMax=64',
            '-p','RuntimeMaxSec=45s','-p','TimeoutStopSec=5s','-p','KillMode=control-group',
            '-p','SendSIGKILL=yes',python,'-B','-I','-S','-c',bootstrap,'scope',case,str(cpu)]


def approval(record, manifest_sha, entry):
    if record.get('approved') is not True or record.get('server_execution_approved') is not True:
        raise PermissionError('separate explicit server execution approval required')
    if record.get('manifest_sha256') != manifest_sha or record.get('entry') != entry:
        raise PermissionError('exact candidate/entry approval mismatch')
    if entry != 'validation_v1_v8' or record.get('cases') != list(CASES):
        raise PermissionError('real comparison is not authorized by validation approval')
