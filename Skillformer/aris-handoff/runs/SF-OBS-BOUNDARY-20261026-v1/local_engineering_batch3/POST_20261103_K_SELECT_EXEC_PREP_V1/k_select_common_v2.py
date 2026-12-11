"""Local validation for a separately approved one-shot CPU K selection."""
import hashlib
import importlib.util
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / 'tools'
WORK = '/mnt/disk1/thsxw/skillformer_obs_boundary_v1'
REMOTE_PYTHON = WORK + '/env/sf_server_cu128/bin/python'
REPORT_CAP, WIRE_CAP, STDERR_CAP, SCRIPT_CAP, PACKAGE_CAP = 128<<20, 180<<20, 1<<20, 2<<20, 32<<20
AUTH = {'runner_action_execution_authorized','server_connection_authorized',
        'server_write_authorized','real_data_read_authorized','numeric_array_read_authorized'}
FILES = ('k_select_common_v2.py','k_select_gate_v2.py','k_select_runner_v2.py',
         'k_select_remote_v2.py','k_select_worker_v2.py','k_select_input_stream_v1.py')
class Refused(ValueError): pass
def require(ok, message):
    if not ok: raise Refused(message)
def canon(x): return (json.dumps(x,sort_keys=True,ensure_ascii=True,allow_nan=False,separators=(',',':'))+'\n').encode()
def digest(x): return hashlib.sha256(x).hexdigest()
def sha(p): return digest(Path(p).read_bytes())
def utc(): return datetime.now(timezone.utc).isoformat()
def instant(s):
    d=datetime.fromisoformat(s);require(d.tzinfo is not None,'timezone absent');return d
def read_pin(pin,cap=2<<20):
    require(set(pin)=={'path','sha256'},'pin fields differ')
    p=Path(pin['path']);require(p.is_absolute() and p.is_file() and not p.is_symlink() and p.stat().st_size<=cap,'pin path/size differs')
    raw=p.read_bytes();require(len(raw)<=cap and digest(raw)==pin['sha256'],'pin SHA differs: '+p.name);return raw
def load_exact(path,expected,name):
    raw=read_pin({'path':str(path),'sha256':expected})
    import types
    m=types.ModuleType(name);m.__file__=str(path);sys.modules[name]=m
    exec(compile(raw,str(path),'exec'),m.__dict__);return m
def new_json(path,value):
    with open(path,'xb') as f:f.write(canon(value))
def record_path(plan):
    base=HERE.parent/'test-evidence'/'KS1' if plan['entry'].startswith('k_select_test_') else HERE.parent/'KS1'
    return base/plan['entry']/'ATTEMPT1'
def validate_approval(a,plan_sha,request_sha):
    require(a['schema']=='skillformer_k_select_approval_v1' and a['attempt_number']==1
        and a['plan_sha256']==plan_sha and a['request_document_sha256']==request_sha
        and a['review_status']=='PASS' and re.fullmatch('[0-9a-f]{64}',a['review_response_sha256']), 'approval bindings/review differ')
    require(a['user_approval_verbatim'].strip() and a['occupancy_window_id'].strip()
        and a['occupancy_hold_user_guaranteed'] is True and a['occupancy_released_user_confirmed'] is False
        and a['vpn_connected_user_confirmed'] is True and a['local_awake_user_confirmed'] is True
        and a['K_mainline_mutex_released_user_confirmed'] is True
        and type(a['other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed']) is int
        and a['other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed']>=60,'hold/quiet/mutex facts differ')
    ev=load_exact(TOOLS/'generic_coexistence_evidence_v1.py','c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75','ks_evidence')
    ev.validate_approval_fields(a)
    require(instant(a['expires_at'])>datetime.now(timezone.utc),'approval expired')
    clock=json.loads(read_pin(a['clock_measurement']))
    require(clock['schema']=='skillformer_server_clock_offset_measurement_v1'
        and clock['contract_id']=='SF-OBS-BOUNDARY-20261026-v1'
        and type(clock['round_trip_seconds']) in (int,float) and 0<=clock['round_trip_seconds']<=10
        and type(clock['server_clock_offset_seconds']) is int and abs(clock['server_clock_offset_seconds'])<=3600
        and 0<=(datetime.now(timezone.utc)-instant(clock['local_before_utc'])).total_seconds()<=86400,'clock differs/stale')
    require(abs(instant(a['server_expires_at']).timestamp()-instant(a['expires_at']).timestamp()-clock['server_clock_offset_seconds'])<=1,'clock expiry conversion differs')
def load_plan(pin):
    p=json.loads(read_pin(pin));require(p['schema']=='skillformer_k_select_plan_v1'
        and p['status']=='READY_FOR_SEPARATE_USER_APPROVAL'
        and re.fullmatch('k_select_[a-z0-9_]{1,24}',p['entry']) and p['action'] in {'upload','read'},'plan identity/readiness differs')
    r=PurePosixPath(p['remote_root']);require(str(r.parent)==WORK and re.fullmatch('k_select_[a-z0-9_]{1,40}',r.name),'unique write root differs')
    require(p['chain_sha256']=={n:sha(HERE/n) for n in FILES},'chain differs')
    require(type(p['reader_seconds']) is int and 1<=p['reader_seconds']<=21600
        and p['report_cap_bytes']==REPORT_CAP and p['wire_cap_bytes']==WIRE_CAP,'budget differs')
    spec=json.loads(read_pin(p['reader_spec'],8<<20))
    require(spec['schema']=='skillformer_k_select_action_v1' and spec['job']=='K_SELECT'
        and spec['mode']==('SYNTHETIC_LOCAL_ONLY' if p['entry'].startswith('k_select_test_') else 'PRODUCTION')
        and spec['max_seconds']==p['reader_seconds'] and spec['max_output_bytes']==REPORT_CAP,'worker identity/budget differs')
    require(spec['read_roles']==['D0','A'] and spec['A_future_read'] is False and spec['B_access'] is False,'worker roles differ')
    expected=json.loads(read_pin(p['dependency_lock']))
    require(p['uploads']['spec.json']==p['reader_spec'],'spec upload binding differs')
    require(set(p['uploads'])==set(expected)|{'spec.json'},'upload closure differs')
    total=0
    for name,pin2 in p['uploads'].items():
        require(re.fullmatch('[A-Za-z0-9_.-]+',name) and name not in {'.','..'},'upload basename differs')
        raw=read_pin(pin2,8<<20);total+=len(raw)
        if name!='spec.json': require(pin2['sha256']==expected[name],'upload dependency SHA differs')
    require(total<=PACKAGE_CAP and 'k_select_worker_v2.py' in expected,'upload package cap/worker differs')
    require(expected['k_select_worker_v2.py']==sha(HERE/'k_select_worker_v2.py')
        and spec['module_sha256']=={n:v['sha256'] for n,v in p['uploads'].items() if n.endswith('.py')},'uploaded worker/module closure differs')
    return p,spec
