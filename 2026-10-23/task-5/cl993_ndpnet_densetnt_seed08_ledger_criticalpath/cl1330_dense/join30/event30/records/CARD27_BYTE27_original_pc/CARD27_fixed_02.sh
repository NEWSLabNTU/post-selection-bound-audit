nvidia-smi --help >/dev/null 2>&1 || exit 61
set -eu
ulimit -c 0
exec /usr/bin/python3 -IBS - <<'PC_ONLY'
# CARD27. Original 118 custodian. One exclusive foreground slot. No arguments.
import datetime,os,pwd,signal,socket,stat,sys
from contextlib import ExitStack
def require(x):
    if not x: raise ValueError()
def deadline(*_):
    raise TimeoutError()
def taipei():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')
def token(a):
    return a.st_dev,a.st_ino,a.st_mode,a.st_uid
def directory(parent,name):
    require(name not in ('','.','..') and '/' not in name)
    d=os.open(name,FLAGS,dir_fd=parent)
    hold.callback(os.close,d)
    st=os.fstat(d)
    require(stat.S_ISDIR(st.st_mode))
    chain.append((parent,name,token(st)))
    return d
def exists(parent,name):
    require(name not in ('','.','..') and '/' not in name)
    try:
        st=os.stat(name,dir_fd=parent,follow_symlinks=False)
    except FileNotFoundError:
        return False
    require(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_dev==os.fstat(parent).st_dev)
    return True
def coverage(seq):
    q=sum(seq)
    return 'ALL' if q==96 else ('NONE' if q==0 else 'PARTIAL')
def inspect():
    require(len(sys.argv)==1 and socket.gethostname()=='newslab-118-server')
    require(os.geteuid()==os.getuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    start=taipei()
    base=os.open('/',FLAGS)
    hold.callback(os.close,base)
    home=directory(directory(base,'home'),'thsxw')
    j=directory(home,'dense_subset118_20261214')
    done=directory(j,'done')
    require(all(os.fstat(q).st_uid==os.getuid() for q in (home,j,done)))
    report=[]
    for seed in SEEDS:
        bits=[exists(done,seed+'_t%02d'%k) for k in range(96)]
        report.append(('MARK',seed[-2:],coverage(bits),exists(done,'total_'+seed)))
    report.append(('FINISH',exists(j,'FINISHED_288')))
    drive=directory(home,'labdrive_home')
    require(os.fstat(drive).st_dev!=os.fstat(home).st_dev)
    store=directory(directory(drive,'ndpnet_densetnt_evalprep_20261203'),'cl1187_dense_subset118')
    require(os.fstat(store).st_dev==os.fstat(drive).st_dev)
    for seed in SEEDS:
        base_seed=directory(store,seed)
        require(os.fstat(base_seed).st_dev==os.fstat(drive).st_dev)
        for arm in ('N1_0.1','N1b_0.1','N2_0.01','N2_0.1'):
            bits=[exists(base_seed,seed+'_t%02d_'%k+'20261214T201933_a1_'+arm+'.sqlite') for k in range(96)]
            report.append(('FINAL',seed[-2:],arm,coverage(bits)))
    for parent,name,expected in reversed(chain):
        require(token(os.stat(name,dir_fd=parent,follow_symlinks=False))==expected)
    return start,report
FLAGS=os.O_PATH|os.O_DIRECTORY|os.O_CLOEXEC|os.O_NOFOLLOW
SEEDS=('20261006','20261007','20261008')
chain=[]
signal.signal(signal.SIGALRM,deadline)
signal.alarm(240)
try:
    with ExitStack() as hold:
        start,report=inspect()
    print('CARD27',start,taipei(),'IDENTITY_OK')
    for row in report:
        print(*row)
    print('END EXISTENCE_ONLY')
except Exception as exc:
    print('CARD27 HOLD',type(exc).__name__)
    sys.exit(62)
PC_ONLY
