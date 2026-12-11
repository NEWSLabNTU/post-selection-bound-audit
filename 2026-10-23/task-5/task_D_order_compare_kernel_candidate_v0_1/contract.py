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
