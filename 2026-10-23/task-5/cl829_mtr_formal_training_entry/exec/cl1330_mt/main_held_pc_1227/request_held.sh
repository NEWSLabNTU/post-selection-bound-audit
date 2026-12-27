nvidia-smi --help >/dev/null 2>&1 || exit 70
set -eu
export CUDA_VISIBLE_DEVICES=''
/usr/bin/python3 -IBS - <<'MTR_ONLY'
"""Read projections from the completed attempt only. No executable research imports."""
import os, sys, stat, re, json, math, hashlib, datetime
from pathlib import Path

ROOT = '/home/thsxw/mtr_womd_first_read_run1/root'
RELEASE = 'c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
CONTROL = {'disclosures':'1e66805b3da7631fb9ad0dcb4cbe35d254e50781373bf1a6f6b52ae789cd629f',
           'order_control':'259a1f6d78244542e112e6a005a5a8337cab4f05e68605913de65e69c0bdcb6f'}
STEP = ROOT + '/admin/JOINT_step_01.json'
EXIT = ROOT + '/admin/EXIT_joint_01.json'
FOLDER = ROOT + '/joint/a01'
RECORD = FOLDER + '/MTR_F_EXIT.json'
MAIN = FOLDER + '/MTR_F_MAIN_PRIVATE.tsv'
ORDER = (EXIT, STEP, RECORD, MAIN)
SEEDS = [20261006,20261007,20261008]
END = '2026-12-27T00:20:04+0800'
def ns(s):
    return int(datetime.datetime.strptime(s,'%Y-%m-%dT%H:%M:%S%z').timestamp())*10**9
LOW, HIGH = ns('2026-12-27T00:19:14+0800'), ns(END)+10**9
NOTE = 'main and supplement received'
NOTES = ('certificate','statistics','projection','profile','endpoint')
KEYS = ('primary','supplement') + NOTES
COLS = ('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')
HEAD = (['line','member','unit'] + [c+t for c in COLS for t in ('_mm','_lower_mm','_upper_mm')]
        + ['state_W4','state_W2','state_W1','state_W3','Delta_mm','m_mm'])
METRICS = ('L','K','p','TV_own','TV_donor')
READ = {'an interpretable seed has no action with D < −1 mm':'loss_support_absent',
        'values covered by the small-cell rule are suppressed':'small_cell'}
# No exception text or arbitrary suffix admitted from the supplement checker.
WHY = {'no record','number','flag type','flag length','choice index','menu size','length',
       'action evidence','flag and action disagree','weights','execution count','paired arms',
       'abstention with non-zero S gain','empty flag','executed on an empty menu','partition',
       'executed N6 share','not-executed parts','all abstain','independent length',
       'independent W2','independent W4','independent W1'}
def fields():
    marks = {'point/'+x+'/'+y for x in ('primary','switch','stay','top1') for y in ('L','Kp')}
    marks.update('point/donor/'+x+'/'+y for x in ('own','donor') for y in ('gain','loss','TV'))
    marks.update('point/'+x for x in ('band_D_mm','B_mm','zero_counts','gain_side','max_bound_violation_mm'))
    marks.update('intervals/'+x for x in METRICS)
    for m in ('top1','min6'):
        for g in ('delete','legal_delete'):
            base = 'companion/'+m+'/'+g
            marks.update(base+x for x in ('','/pearson','/spearman'))
            for a in '01':
                for b in ('all','switch','stay'):
                    marks.update(base+'/sign/'+a+'/'+b+x for x in
                                 ('','/action','/window','/action/donor','/window/donor'))
    return {x:'projection/'+x for x in marks}
MARK = fields()
ALLOWED = ({(v,'small_cell') for v in MARK.values()} |
           {('projection_interval/'+m,'undefined') for m in METRICS} |
           {('projection_reading',v) for v in READ.values()} |
           {('profile/12b/'+a,'small_cell') for a in ('F','C')} |
           {('supplement','executed_share_unavailable')})

class Stop(Exception):
    pass
def need(ok, key):
    if not ok:
        raise Stop(key)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def digest(s):
    return type(s) is str and re.fullmatch('[0-9a-f]{64}',s) is not None
def compact(v):
    return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def parse(b):
    v = json.loads(b)
    need(type(v) is dict and compact(v)+b'\n' == b,'json')
    return v
def listing(out):
    need(type(out) is str and out.endswith('\n') and '\r' not in out,'lines')
    lines = out[:-1].split('\n')
    need(len(lines)>1 and lines[-1]=='COMPLETE, some values held back','verdict')
    found, seen = set(), set()
    for line in lines[:-1]:
        need(line.startswith('HELD '),'prefix')
        x = line[5:]
        p = re.fullmatch(r'item 12b, arm ([FC]), (2026100[678]): [1-9][0-9]* cells with four or fewer windows',x)
        i = re.fullmatch(r'joint interval (L|K|p|TV_own|TV_donor), defined in (?:0|[1-9][0-9]{0,2}|1000) of 1000 draws',x)
        s = re.fullmatch(r'MTR_F_SUPPLEMENT_PRIVATE\.tsv: (2026100[678]|mean), (?:0|[1-9][0-9]*) blank cells, ([^,\r\n]+(?:, [^,\r\n]+){0,2})',x)
        if p:
            pair, ident = ('profile/12b/'+p[1],'small_cell'),('profile',p[1],p[2])
        elif i:
            pair, ident = ('projection_interval/'+i[1],'undefined'),('interval',i[1])
        elif x.startswith('projection, three seeds: '):
            tag = x[len('projection, three seeds: '):]
            need(tag in MARK,'projection')
            pair, ident = (MARK[tag],'small_cell'),('projection',tag)
        elif x.startswith('reading of the three seeds: '):
            why = x[len('reading of the three seeds: '):]
            need(why in READ,'reading')
            pair, ident = ('projection_reading',READ[why]),('reading',)
        elif s:
            causes = s[2].split(', ')
            need((s[1]=='mean' or len(causes)==1) and all(c in WHY for c in causes),'reason')
            pair, ident = ('supplement','executed_share_unavailable'),('supplement',s[1])
        else:
            raise Stop('unknown')
        need(ident not in seen and pair in ALLOWED,'duplicate')
        seen.add(ident)
        found.add(pair)
    return [list(v) for v in sorted(found)]
def table(b):
    text = b.decode('ascii')
    rows = [r.split('\t') for r in text.split('\n')]
    need(len(rows)==6 and rows[-1]==[''] and rows[0]==HEAD,'header')
    for key,row in zip(['20261006','20261007','20261008','joint'],rows[1:5]):
        need(len(row)==33 and row[:3]==['MTR-F',key,'mm'],'member')
        nums = row[3:27]
        if key=='joint':
            need(all(v in ('','A','B','C','D','E') for v in row[27:31]),'grade')
            nums += row[31:]
        else:
            need(row[27:]==['']*6,'blank')
        for v in nums:
            need(len(v)<=32 and re.fullmatch(r'-?[0-9]+(?:\.[0-9]+)?(?:e[+-][0-9]+)?',v)
                 and math.isfinite(float(v)) and repr(float(v))==v,'numeric')
    return text
def packet(get):
    e = parse(get(EXIT))
    need(set(e)=={'at','rc','seconds','peak_mb','out','err'} and e['at']==END and
         type(e['rc']) is int and e['rc']==0 and type(e['seconds']) is float and e['seconds']==50.1
         and type(e['peak_mb']) is int and e['peak_mb']==1123,'exit')
    # The parent hashes its child's streams, not the JSON written by that child.
    need(digest(e['out']) and e['out']!=sha(b'') and e['err']==sha(b''),'streams')
    q = parse(get(STEP))
    need(set(q)=={'release','folder','status','note','pins','acceptance','disclosures','order_control',
                  'out','err','seconds','peak_mb'},'step')
    need(q['release']==RELEASE and q['folder']==FOLDER and
         all(sha(compact(q[k]))==v for k,v in CONTROL.items()),'batch')
    need(type(q['status']) is int and q['status']==0 and q['note']==NOTE and
         type(q['acceptance']) is int and q['acceptance']==2 and q['err']=='' and
         type(q['seconds']) is int and 0<=q['seconds']<=51 and
         type(q['peak_mb']) is int and q['peak_mb']>0,'acceptance')
    pins = q['pins']
    need(type(pins) is dict and set(pins)==set(KEYS)|{'exit'} and all(map(digest,pins.values())),'pins')
    held = listing(q['out'])
    rb = get(RECORD)
    need(sha(rb)==pins['exit'],'record-pin')
    r = parse(rb)
    need(type(r.get('at_ns')) is int and LOW<=r['at_ns']<HIGH,'clock')
    wanted = dict(line='MTR-F',status=0,note=NOTE,passers=SEEDS,offered=['primary','supplement'],
                  at_ns=r['at_ns'],second_read_requested=False)
    wanted.update({k:pins[k] for k in KEYS})
    wanted.update({k+'_note':'recorded' for k in NOTES})
    need(compact(wanted)==compact(r),'members')
    b = get(MAIN)
    need(sha(b)==pins['primary']==r['primary'],'primary-pin')
    return compact({'main':table(b),'held':held})+b'\n'

def read_once():
    import pwd
    need(os.uname().nodename=='newslab-server-241' and os.getuid()==os.geteuid()==1000090 and
         pwd.getpwuid(1000090).pw_name=='thsxw' and not os.getenv('CUDA_VISIBLE_DEVICES'),'identity')
    seen = {}
    def stamp(st):
        return (st.st_dev,st.st_ino,st.st_uid,st.st_mode,st.st_nlink,st.st_size,st.st_mtime_ns,st.st_ctime_ns)
    def get(name):
        need(len(seen)<len(ORDER) and name==ORDER[len(seen)],'order')
        p = Path(name)
        for d in p.parents:
            di = d.lstat()
            need(stat.S_ISDIR(di.st_mode),'component')
            if d==Path('/home/thsxw'):
                break
            need(di.st_uid==1000090 and stat.S_IMODE(di.st_mode)==0o700,'directory')
        a = p.lstat()
        need(stat.S_ISREG(a.st_mode) and a.st_uid==1000090 and stat.S_IMODE(a.st_mode)==0o600 and
             a.st_nlink==1 and 0<a.st_size<1048576 and LOW<=a.st_mtime_ns<HIGH and
             LOW<=a.st_ctime_ns<HIGH and p.resolve(strict=True)==p,'file')
        with os.fdopen(os.open(str(p),os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
            need(stamp(a)==stamp(os.fstat(f.fileno())),'descriptor')
            b = f.read(a.st_size+1)
            need(len(b)==a.st_size and stamp(a)==stamp(os.fstat(f.fileno())),'read')
        seen[name] = stamp(a)
        return b
    result = packet(get)
    need(tuple(seen)==ORDER and all(stamp(Path(k).lstat())==v for k,v in seen.items()),'drift')
    return result

if __name__=='__main__':
    try:
        frame = read_once()
        sys.stdout.buffer.write(frame)
        sys.stdout.buffer.flush()
    except BaseException:
        sys.exit(71)
MTR_ONLY
