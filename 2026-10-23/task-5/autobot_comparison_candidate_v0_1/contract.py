"""Fixed candidates only. Import has no host side effects."""
import re

CASES = ('V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7_SUPERVISOR', 'V7_DISCONNECT', 'V8')
MEMORY = 8 * 1024**3
TMP_SIZE = 256 * 1024**2
SHM_SIZE = 16 * 1024**2
UNITS = {case: 'cl52-'+case.lower().replace('_', '-')+'-b5d7e99a4bf847059104b981687549d8.scope' for case in CASES}
UNITS['REAL'] = 'cl52-real-b5d7e99a4bf847059104b981687549d8.scope'
UNIT_RE = re.compile(r'cl52-(?:real|v(?:[1-6]|7-(?:supervisor|disconnect)|8))-[0-9a-f]{32}\.scope\Z')
PROFILES = {
    'validation': dict(worker_seconds=30, namespace_seconds=35, scope_seconds=45,
                       scope_alarm=43, namespace_wait=41, scope_wait=47,
                       parent_seconds=55, transport_seconds=57, wait_seconds=58,
                       preflight_seconds=5, local_wrapper_seconds=615),
    'real': dict(worker_seconds=3600, namespace_seconds=4500, scope_seconds=4520,
                 scope_alarm=4518, namespace_wait=4516, scope_wait=4526,
                 parent_seconds=4540, transport_seconds=4545, wait_seconds=4548,
                 preflight_seconds=10, local_wrapper_seconds=4560),
}


def profile(case):
    if case not in CASES and case != 'REAL': raise ValueError('unknown case/profile')
    return PROFILES['real' if case == 'REAL' else 'validation']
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
    runtime = '1h 15min 20s' if unit == UNITS['REAL'] else '45s'
    wants = {'ControlGroup': cg, 'RuntimeMaxUSec': runtime, 'TimeoutStopUSec': '5s',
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


def check_abrupt_exit_evidence(code, markers, before, after, namespace_final):
    # Only the bound PID1 os._exit(97) stimulus is accepted. No signal-exit claim.
    # Actual installed unshare propagation must be observed as exactly 97.
    ready = [r for r in markers if r.get('name') == 'namespace_ready']
    abrupt = [r for r in markers if r.get('name') == 'before_abrupt_exit']
    if len(ready) != 1 or len(abrupt) != 1 or not ready[0].get('controlled_tasks'):
        raise RuntimeError('missing/duplicate readiness or abrupt-exit stimulus marker')
    r, k = ready[0], abrupt[0]
    if r.get('case') != 'V7_SUPERVISOR' or k.get('case') != r['case']:
        raise RuntimeError('stimulus case mismatch')
    if not r.get('pid1') or r['pid1'].get('pid') != 1 or k.get('pid1') != r['pid1']:
        raise RuntimeError('stimulus PID1 identity mismatch')
    if type(r['pid1'].get('start_ticks')) is not int or r['pid1']['start_ticks'] <= 0:
        raise RuntimeError('stimulus PID1 start identity missing')
    checks = r.get('checks', {})
    orphan = checks.get('orphan', {})
    if (checks.get('status') != 'CONTROLLED_ORPHAN_CREATED' or orphan.get('ppid') != 1
            or type(orphan.get('pid')) is not int or orphan['pid'] <= 1
            or type(orphan.get('start_ticks')) is not int or orphan['start_ticks'] <= 0
            or not any(t.get('pid') == orphan['pid'] and t.get('start_ticks') == orphan['start_ticks']
                       and t.get('ppid') == 1 for t in r['controlled_tasks'])):
        raise RuntimeError('controlled orphan readiness identity mismatch')
    if type(k.get('exit_code')) is not int or k['exit_code'] != 97 or k.get('operation') != 'os._exit':
        raise RuntimeError('wrong abrupt-exit stimulus')
    if not (type(r.get('observed_ns')) is int and type(k.get('observed_ns')) is int
            and r['observed_ns'] < k['observed_ns'] and markers.index(r) < markers.index(k)):
        raise RuntimeError('stimulus ordering unknown')
    if type(code) is not int or code != 97:
        raise RuntimeError('UNKNOWN: unshare exit does not match direct abrupt exit 97')
    if namespace_final is not None:
        raise RuntimeError('unexpected namespace final after abrupt-exit stimulus')
    def events(text):
        rows = [line.split() for line in text.splitlines()]
        if any(len(row) != 2 for row in rows): raise RuntimeError('memory events malformed')
        out = {k:int(v) for k,v in rows}
        if len(out) != len(rows) or 'oom_kill' not in out: raise RuntimeError('memory events incomplete')
        return out
    b, a = events(before), events(after)
    if set(b) != set(a) or any(a[k] < b[k] for k in b): raise RuntimeError('memory events changed schema/reset')
    if any(a[k] != b[k] for k in b if k.startswith('oom')):
        raise RuntimeError('OOM evidence conflicts with expected abrupt-exit case')
    return {'expected_direct_popen_exit':97,'marker_order_verified':True,
            'namespace_final_absent':True,'oom_delta':0,'stimulus':'PID1 os._exit(97)'}


def scope_argv(case, python, bootstrap, cpu):
    limits = profile(case)
    check_affinity([cpu], cpu)
    memory = 512*1024**2 if case == 'V4' else MEMORY
    return ['systemd-run','--user','--scope','--collect','--quiet','--unit='+UNITS[case],
            '-p','MemoryMax='+str(memory),'-p','MemorySwapMax=0','-p','TasksMax=64',
            '-p','RuntimeMaxSec='+str(limits['scope_seconds'])+'s','-p','TimeoutStopSec=5s','-p','KillMode=control-group',
            '-p','SendSIGKILL=yes',python,'-B','-I','-S','-c',bootstrap,'scope',case,str(cpu)]


def comparison_scope(models):
    """Only the two fixed research scopes, never caller-defined model/count lists."""
    if type(models) is not list or models not in (['autobot'], ['autobot','wayformer']):
        raise ValueError('fixed AutoBot-only or original dual-model scope required')
    return {'model_scope':list(models), 'expected':{'scene_pairs':151,
        'target_pairs':{m:1463 for m in models}, 'total_target_pairs':1463*len(models)}}


def check_comparison_scope(record, scope):
    wanted=comparison_scope(scope['model_scope'])
    expected=record.get('expected')
    if (record.get('model_scope')!=wanted['model_scope'] or type(expected) is not dict
            or expected!=wanted['expected'] or type(expected.get('scene_pairs')) is not int
            or type(expected.get('total_target_pairs')) is not int
            or any(type(v) is not int for v in expected.get('target_pairs',{}).values())):
        raise ValueError('fixed comparison model scope/count binding mismatch')
    return wanted


def plan_scope(plan):
    return check_comparison_scope(plan,comparison_scope(plan.get('model_scope')))


def check_comparison_result(checks, scope):
    """Scientific scope/count acceptance only; no resource or lifecycle decision."""
    fixed=check_comparison_scope(checks,scope)
    models=fixed['model_scope'];counts=checks.get('target_pairs');scenes=checks.get('scene_pairs_completed')
    if (type(counts) is not dict or set(counts)!=set(models)
            or any(type(v) is not int or not 0<=v<=1463 for v in counts.values())
            or type(scenes) is not int or not 0<=scenes<=151):
        raise RuntimeError('invalid fixed-scope observed counts')
    status=checks.get('status')
    if status=='EXACT_MATCH_ALL':
        if (counts!=fixed['expected']['target_pairs'] or scenes!=151
                or checks.get('identity_closure_complete') is not True
                or checks.get('comparison_scope_pass') is not True):
            raise RuntimeError('incomplete scoped exact-match closure')
        code=0
    elif status=='DIFFERENCES_BRANCH_3':
        if scenes<1 or any(v<1 for v in counts.values()) or checks.get('comparison_scope_pass') is not False:
            raise RuntimeError('invalid saved difference result')
        code=3
    else: raise RuntimeError('scientific result not accepted: '+str(status))
    if checks.get('full_dual_model_comparison_pass') is not (code==0 and models==['autobot','wayformer']):
        raise RuntimeError('dual-model success claim differs from fixed scope')
    return code


def approval(record, manifest_sha, entry, plan_sha=None, scope=None):
    if record.get('approved') is not True or record.get('server_execution_approved') is not True:
        raise PermissionError('separate explicit server execution approval required')
    if record.get('manifest_sha256') != manifest_sha or record.get('entry') != entry:
        raise PermissionError('exact candidate/entry approval mismatch')
    if entry == 'validation_v1_v8':
        if record.get('cases') != list(CASES): raise PermissionError('fixed validation cases required')
    elif entry == 'real_comparison':
        if record.get('cases') != ['REAL']: raise PermissionError('fixed real case required')
        if scope is None: raise PermissionError('fixed comparison scope required')
        try:check_comparison_scope(record,scope)
        except (ValueError,TypeError,KeyError) as exc:
            raise PermissionError('exact comparison scope approval mismatch') from exc
    else: raise PermissionError('unknown explicit mode')
    if plan_sha is not None and record.get('comparison_plan_sha256') != plan_sha:
        raise PermissionError('exact comparison plan approval mismatch')
