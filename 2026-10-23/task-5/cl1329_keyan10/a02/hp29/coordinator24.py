"""HP07-a02 only. Load by independently reviewed hash in research-10's
authenticated single-threaded 241 scheduling parent. No CLI, polling,
receipt producer, alternative issuer or access to a DenseTNT directory.
The trust input to bind_original is the original scheduler's independently
authenticated committed decision digest, never supplied by the holder.
"""
import hashlib
import json
import os
from pathlib import Path
import resource
import socket
import stat
import sys
import threading
import time
import types

BASE = Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
LINK = BASE / 'HP07-a02.link.b01faecfadcaed37'
REG = '191c55a6d6a2468256102e31eea81875a41a488340b64821f7a114a48be40b36'
OWNER = 'aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d'
OFF = 'cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49'
COORD = '01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
RUN = 'HP07-a02'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
RAM = 107045211160
# Same byte subtotals as the installed phase_handoff.phases. The installed
# phase checker still derives each from its individual terms before P.
PAYLOAD = dict(cache0=4242080040,load1=27236946232,load2=50184503724,
               load3=73132061216,cpu3=73084752516,
               weight1=73012488468,pair1=74599901844,send1=73116535668,
               weight2=50146822992,pair2=51734236368,send2=50250870192,
               weight3=27281157516,pair3=28868570892,send3=27385204716,
               audit3=4415492040)
# grant_e9.json 732df0098385f7a0822324b3d90a81de7f661378aaf56fa35a668b7df8b62e9a
# start241.json 0993a5406a2298abdb4745d658cdb434d07efbb65e195e00aee62a038b9c55d3
SESSION = '91d91742d40c6fa03ac46ff9847038689ddddbc8a21f5b0f418daa47573bd976'
WORKER = '/home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9/code/worker24.py'
PID = 504880
_once = threading.Lock()


def need(ok):
    if not ok:
        raise RuntimeError('retain HP07-a02 and allocation')


def pin(value):
    need(type(value) is str and len(value)==64 and
         all(c in '0123456789abcdef' for c in value) and int(value,16)>0)
    return value


def sha(raw):
    need(type(raw) is bytes and raw)
    return hashlib.sha256(raw).hexdigest()


def wire(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')


def unpack(raw, expected):
    need(sha(raw)==pin(expected))
    def unique(rows):
        obj = dict(rows)
        need(len(obj)==len(rows))
        return obj
    def invalid(_):
        raise ValueError('nonfinite')
    obj = json.loads(raw.decode('utf8'),object_pairs_hook=unique,parse_constant=invalid)
    need(type(obj) is dict)
    return obj


def integer(x):
    need(type(x) is int and x>=0)
    return x


def check_budget(site,plan,reservation):
    need(set(plan['net'])==set(plan['concurrent'])==set(plan['extra'])==set(PAYLOAD))
    need(integer(plan['k6_overlap_bytes'])==0)
    strict = 74832956439 + sum(integer(v) for v in site['planned'].values())
    strict += sum(integer(v) for row in site['cpu'].values() for v in row.values())
    need(integer(reservation)>=max(RAM,strict+1))
    ram = site['limits']['ram']
    need(integer(ram['available'])>=reservation)
    for k,v in ram.items():
        if k!='ancestor_residual' or v!='unlimited':
            need(integer(v)>=reservation)
    for phase,payload in PAYLOAD.items():
        need(payload+integer(plan['extra'][phase])<reservation)
        need(integer(plan['net'][phase])-integer(plan['concurrent'][phase])>=reservation)


# #9715 is the sole actual terminal of the bound E9 session and PID.
# The rc=0 budget branches remain in #9716 for provenance only. A second
# terminal for this process would conflict with the witnessed failure.
FAILED_E9 = '03f7569936c9a10f33a35bb8c4f7f65def2d9f638127cab1103837a5c5eb3bcd'


def k6_terminal(raw, expected):
    # Whole original stdout, including its line ending. Failed process exit
    # evidence only. Never produce a successful budget or experiment receipt.
    need(pin(expected)==FAILED_E9)
    data = unpack(raw,FAILED_E9)
    need(data['session']==SESSION and integer(data['pid'])==PID)
    need(integer(data['outer_pid'])==504878)
    rc,stop = data['exit']
    need(integer(rc)==1 and integer(stop)==1797563509992160049)
    kind,at,_ = data['fault']
    need(kind=='ResourceStop' and 0<integer(at)<=stop<=integer(data['at_ns'])<=time.time_ns())
    for name in ('fault','outer'):
        need(data['steps'][name]==dict(present=True,done=True))
    for name in ('decision-time','budget-close','returned'):
        need(data['steps'][name]==dict(present=False,done=False))
    return stop


def clear_k6(site,plan,stop,now):
    # Current scheduler observation under the same authenticated schedule.
    # The order's exclude_k6_until covers all K6, including replacements, until
    # Registry.close. The observation is checked through atomic commitment.
    status = plan['k6_status']
    need(set(status)=={'basis','observed_ns','valid_until_ns','active_including_replacements'})
    need(pin(status['basis'])!=FAILED_E9)
    need(integer(status['active_including_replacements'])==0)
    observed = integer(status['observed_ns'])
    need(max(stop,integer(site['valid_from_ns']))<=observed<=now)
    need(now<min(integer(status['valid_until_ns']),integer(site['valid_until_ns'])))
    need(integer(plan['k6_overlap_bytes'])==0)


def private(path):
    st = path.lstat()
    need(stat.S_ISDIR(st.st_mode) and st.st_uid==os.getuid() and
         stat.S_IMODE(st.st_mode)==0o700 and path.resolve(strict=True)==path)
    return st


def registrar():
    private(BASE)
    private(LINK)
    p = LINK/'registrar24.py'
    fd = os.open(p,os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK|os.O_RDONLY)
    with os.fdopen(fd,'rb') as f:
        st = os.fstat(fd)
        need(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_nlink==1)
        need(stat.S_IMODE(st.st_mode)==0o400 and st.st_size==2884)
        raw = f.read(st.st_size+1)
        need(sha(raw)==REG and os.fstat(fd).st_ctime_ns==st.st_ctime_ns)
    m = types.ModuleType('registrar24')
    exec(compile(raw,str(p),'exec',dont_inherit=True),vars(m))
    return m


def project(site,schedule,costs,e9_exit_raw,e9_exit_pin):
    """No inference of current capacity from the old process exit."""
    stop = k6_terminal(e9_exit_raw,e9_exit_pin)
    clear_k6(site,schedule,stop,time.time_ns())
    left,right = registrar().project(site,schedule,costs)
    # The installed projection keeps its original schema. Include the
    # actual observation in the schedule bytes before independent binding.
    plan = json.loads(right)
    plan['k6_status'] = dict(schedule['k6_status'])
    clear_k6(site,plan,stop,time.time_ns())
    return left,wire(plan)


def order_bytes(allocation,site_raw,schedule_raw,e9_exit_pin):
    """Encode the original scheduler's actual allocation before it binds
    the order. No digest issued here. No implicit exclusivity or duration.
    The order pin must arrive independently via trusted dispatch.
    """
    need(type(allocation) is dict and set(allocation)==set(
        'run authority parent boot owner pc_off gpu reserve_bytes until_ns exclude_k6_until'.split()))
    return wire(dict(allocation,site=sha(site_raw),schedule=sha(schedule_raw),
                     e9_exit=pin(e9_exit_pin)))


def persist_allocation(order, original):
    # Called only within event241_r2.slot by accept24_split.receive.
    # This exclusive administrative commitment is neither P nor a second
    # registry. No deletion or expiry-based reuse. Only Registry.close
    # cross-bound to these two hashes can settle the allocation.
    st = private(BASE)
    folder = os.open(BASE,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        need(os.path.samestat(st,os.fstat(folder)))
        name = RUN+'.slot24'
        flags = os.O_CREAT|os.O_EXCL|os.O_RDWR|os.O_NOFOLLOW|os.O_CLOEXEC
        fd = os.open(name,flags,0o400,dir_fd=folder)
        try:
            need(sha(original)==order)
            need(os.write(fd,original)==len(original))
            os.fsync(fd)
            os.fsync(folder)
            check = os.fstat(fd)
            need(stat.S_ISREG(check.st_mode) and check.st_uid==os.getuid() and check.st_nlink==1)
            need(stat.S_IMODE(check.st_mode)==0o400 and check.st_size==len(original))
            need(os.path.samestat(check,os.stat(name,dir_fd=folder,follow_symlinks=False)))
            stored = os.pread(fd,len(original)+1,0)
            need(stored==original)
            return sha(stored)
        finally:
            os.close(fd)
    finally:
        os.close(folder)


def bind_original(authenticated_order_sha):
    """Inside the actual coordinator only. The trusted dispatch binds the
    independent SHA before any delivery. No issuer callback comes from payload.
    The scheduler retains the assignment across this synchronous call and
    may settle only on its matched close. An exception never frees it.
    """
    need(_once.acquire(blocking=False))
    anchor = pin(authenticated_order_sha)
    parent_pid = os.getpid()
    need(sys.platform=='linux' and sys.executable==PY and sys.flags.isolated)
    need(sys.dont_write_bytecode and not sys.flags.optimize and os.getenv('TMUX_PANE'))
    need(os.getuid()==os.geteuid()==1000090 and socket.gethostname()=='newslab-server-241')
    need(threading.active_count()==1)
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    single = threading.Lock()

    def consume(order_raw, site_raw, schedule_raw, e9_exit_raw):
        need(single.acquire(blocking=False) and os.getpid()==parent_pid)
        order = unpack(order_raw,anchor)
        allocation = {k:v for k,v in order.items() if k not in ('site','schedule','e9_exit')}
        need(order_raw==order_bytes(allocation,site_raw,schedule_raw,order['e9_exit']))
        need(order['authority']==COORD and order['run']==RUN and integer(order['parent'])==parent_pid)
        need(order['owner']==OWNER and order['pc_off']==OFF)
        need(order['boot']==Path('/proc/sys/kernel/random/boot_id').read_text().strip())
        need(integer(order['gpu'])==0 and order['exclude_k6_until']=='Registry.close')
        site = unpack(site_raw,order['site'])
        plan = unpack(schedule_raw,order['schedule'])
        need(site['boot']==plan['boot']==order['boot'] and site['gpu_index']==0)
        need(site['run']==plan['assigned']==plan['run']==RUN)
        need(site['evidence']['mtr_accept_release']==plan['release_basis'])
        stop_ns = k6_terminal(e9_exit_raw,order['e9_exit'])
        start = integer(plan['start_ns'])
        end = integer(plan['end_ns'])
        span = integer(plan['full_run_ns'])
        expiry = integer(order['until_ns'])
        need(end<=min(expiry,integer(site['valid_until_ns'])) and span>0)
        check_budget(site,plan,order['reserve_bytes'])
        def live():
            now = time.time_ns()
            clear_k6(site,plan,stop_ns,now)
            need(os.getpid()==parent_pid and stop_ns<=now and start<=now and now+span<=end)
            need(integer(site['valid_from_ns'])<=now and expiry>=end)
        live()
        reg = registrar()
        # The original schedule is the grant. This private adapter cannot
        # grant itself a lease or accept any caller-provided confirm method.
        class OriginalAssignment:
            parent = parent_pid
            authority = order['authority']
            until_ns = expiry
            phase = 'bound'

            def confirmed(self,run,owner,site_pin,schedule_pin):
                need(self.phase=='bound')
                self.phase = 'locked'
                need((run,owner,site_pin,schedule_pin)==
                     (order['run'],order['owner'],order['site'],order['schedule']))
                live()
                committed = persist_allocation(anchor,order_raw)
                need(committed==anchor)
                live()
                self.phase = committed
                return committed==anchor

        assignment = OriginalAssignment()
        deliver = reg.bind(assignment,order['site'],order['schedule'])
        result,close = deliver(site_raw,schedule_raw)
        need(os.getpid()==parent_pid and assignment.phase==anchor and time.time_ns()<=end)
        need(result['run']==RUN and result['state']=='ACCOUNTED_ONLY' and result['retry'] is False)
        pin(result['pending'])
        pin(close)
        assignment.phase = 'settled'
        return result,close
    return consume
