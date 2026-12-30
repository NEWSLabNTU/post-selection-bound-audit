from pathlib import Path,PurePosixPath
import sys,hashlib,stat,ast,re,json,os
base=Path.cwd()
desk=Path(__file__).resolve().parent
record=desk/'records'
trace=(record/'map28.txt').open('x',encoding='utf8')
def ck(tag,a,b):
    print(tag,'observed=',a,'expected=',b,flush=True,file=trace)
    if a!=b: raise SystemExit(2)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    st=p.lstat()
    ck('plain '+p.name, stat.S_ISREG(st.st_mode) and p==p.resolve(strict=True) and not (getattr(st,'st_file_attributes',0)&1024),True)
    b=p.read_bytes()
    ck('pin '+p.name,sha(b),h)
    return b
def new(p,b):
    with p.open('xb') as fp:fp.write(b)
def local(n):return base/Path(n).relative_to('T5')
def rel(p):return str(Path('T5')/p.relative_to(base))
folder=base/'cl_mainline_coord_resume_20261226/takeover'
dispatch=folder/'DENSE_ADMIN_EXACT_REQUEST_PC_20261228_r2.md'
dh='821cef9ccf7e18a8fcd12182007e765124a5a07a45deea2ee1358f322a18e990'
ch='ab5564edddad562f55525dd427c7b6568a94e6e9d6015fbb5ad4813d576e265e'
receipt=folder/('CLAIMS_'+dispatch.stem+'.txt')
rc=read(receipt,ch).decode('utf-8-sig').splitlines()
ck('adjacent',rc[-1],'RESULT: PASS')
ck('receipt hash',rc[1],'draft sha256 after fill: '+dh)
claims={}
for row in read(dispatch,dh).decode('utf-8-sig').splitlines():
    if re.match(r'^C\d+ \| sha \| ',row):
        cid,k,n,p=row.split(' | ')
        claims[int(cid[1:])]=(n,p)
ck('all entries',len(claims),25)
runids=(3263,1925,3233,3234,3232)
refs=(13,1800,27,3079,3088,3089,3155,3191,3231,3246,3279,3280,3284)
b={idx:read(local(claims[idx][0]),claims[idx][1]) for idx in runids+refs}
ck('controlled request',local(claims[3263][0])==desk.parent/'ACK28_once.sh',True)
ck('exact request length',len(b[3263]),4982)
ck('same stated request',b[3246].decode().splitlines()[7].split()[-1],sha(b[3263]))
ck('single link anchor',[(idx,local(claims[idx][0]).lstat().st_nlink) for idx in (3263,1925)],[(3263,1),(1925,1)])
first=b"nvidia-smi --help >/dev/null || exit 68\nset -eu\numask 077\nulimit -c 0\nexport CUDA_VISIBLE_DEVICES=''\nexec /usr/bin/python3 -IB - <<'PY'\n"
ck('fixed interpreter shell',b[3263].startswith(first+b[3155]) and b[3263].endswith(b'\nPY\n'),True)
py=b[3263][len(first):-3].decode('ascii')
tree=ast.parse(py)
last=tree.body[-1]
ck('single terminal call only',isinstance(last,ast.Raise) and last.exc.func.id=='SystemExit' and last.exc.args[0].func.id=='run' and len(last.exc.args[0].args)==1 and isinstance(last.exc.args[0].args[0],ast.Starred),True)
host,user,uid,top,pins=ast.literal_eval(last.exc.args[0].args[0].value)
ck('host identity included',bool(host and user and isinstance(uid,int)),True)
ck('signed literal root',top.startswith('/') and str(PurePosixPath(top))==top and not set(top.split('/')[1:])&{'','..','.'},True)
ck('three commitments',sorted(pins),['20261006','20261007','20261008'])
ck('distinct nonzero commitments',all(re.fullmatch('[a-f0-9]{64}',v) and int(v,16) for v in pins.values()) and len(set(pins.values()))==3,True)
def constant(source,key):
    (n,)=[s.value for s in ast.parse(source).body if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None)==key]
    return ast.literal_eval(n)
def contains(src,*values):
    lines=b[src].decode('utf-8').splitlines()
    for n,token in values: ck(str(src)+' line '+str(n),token in lines[n-1],True)
for idx in runids[1:]:
    ast.parse(b[idx])
    ck(str(idx)+' syntax',True,True)
seeds=constant(py,'SEEDS')
ck('seeds',list(map(str,seeds)),sorted(pins))
role,step=constant(py,'TAG'),constant(py,'STEP')
ck('stage/action',(role,step),('B3-intake','ack-sent'))
contains(3155,(16,"PREFIX = 'DenseTNT-CL1312-' + TAG"),(63,"name=str(seed)+'-'+STEP"),(69,'os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK'),(72,'os.read(f,a.st_size+1)'),(91,'os.O_DIRECTORY|os.O_NOFOLLOW|os.O_PATH'),(97,'os.open(PREFIX,flags,dir_fd=base)'),(100,'for s in SEEDS:'),(102,'verify(take(fd,s,uid),s,expected[current])'))
contains(1925,(8,"HERE / 'ssh_log'"),(33,'read_bytes()'),(40,'LOG.mkdir(exist_ok=True)'),(41,'LOG.iterdir()'),(42,'d.mkdir()'),(43,'request.txt'),(48,'subprocess.run('),(53,'stdout.txt'),(54,'meta.json'),(55,'index.jsonl'),(59,'return 0'))
guard=constant(b[1925],'ALLOWED_RM')
ck('two policy strings',len(guard),2)
ck('single 241 route',len([v for v in constant(b[1925],'HOSTS') if v.endswith('.241')]),1)
contains(3233,(25,'port.approved_request'),(29,'port.handoff(TAG,SCOPE,ORDER,h)==port.release_pin'),(31,'port.claim('),(33,'p=port.original(argv)'),(39,'only_this_receipt'),(40,'checker.receipt('),(41,'retain_status'))
ck('standing order',constant(b[3233],'ORDER'),claims[3088][1])
ck('job',constant(b[3233],'TAG'),'DENSE241_ACK28_01')
ck('scope',constant(b[3233],'SCOPE'),'DenseTNT-CL1330-T1-a01')
contains(3234,(19,"p.open('xb')"),(25,'release_lookup'),(47,'not os.path.lexists'),(48,'ACK28.spent'),(53,"'--timeout','160'"),(56,'subprocess.run('),(59,'write_new('),(62,"'ssh_log'"),(64,'meta.json'),(66,'ACK28.status'))
contains(3232,(38,'local_rc==0'),(43,"m['n']==n"),(44,"m['request_sha256']==request_pin"),(48,'rc in (0,70)'),(50,'transcript.replace'),(52,'stopped==(rc!=0)'),(53,"'accepted':rc==0"))
files=claims.copy()
files[4501]=rel(dispatch),dh
files[4502]=rel(receipt),ch
def w(n):return files[n][0]
out=[]
def row(op,host,name,n,why):
    ck('well formed access entry',not any(c in name for c in ('#','|','\n','\r')),True)
    out.append(f'{op} | {host} | {name} # {why} [C{n}]')
for i in runids:
    row('RUN','241' if i==3263 else 'pc',w(i),i,'bound program, conditional scope')
    row('CHECK','pc',w(i),i,'local full SHA')
    row('READ','pc',w(i),i,'original bytes')
for i in refs+(4501,4502):
    row('CHECK','pc',w(i),i,'local authority and history')
for literal in guard:
    row('READ','pc',literal,1925,'string in guard on PC, not a filesystem grant')
    row('NOWRITE','pc',literal,1925,'ssh_log.py L11-12 string comparison, L40-59 log writes elsewhere')
log=local(w(1925)).parent/'ssh_log'
row('READ','pc',rel(log),1925,'L41 names for numbering and port28 L60-64 own new receipt only')
row('WRITE','pc',rel(log),1925,'L40-56 one new log directory and metadata index append')
for name in ('spent','local','out','err','status'):
    n=rel(desk.parent/'records'/('ACK28.'+name))
    row('CHECK','pc',n,3234,'L47 no prior marker, metadata only')
    row('WRITE','pc',n,3234,'L18-22,48,59,66 exclusive creation once')
for path in ('/usr/bin/python3',):
    row('READ','241',path,3263,'fixed interpreter')
    row('NOWRITE','241',path,3263,'ACK28_once.sh L6 no bytecode')
site=PurePosixPath(top)/('DenseTNT-CL1312-'+role)
for p in [*reversed(site.parents),site]:
    row('CHECK','241',str(p),3155,'L91-107 fixed traversal component identity, no enumeration or contents')
    row('NOWRITE','241',str(p),3155,'ack28.py L91-107 directory metadata and no-follow only')
for s in seeds:
    n=str(site/(str(s)+'-'+step))
    row('READ','241',n,3263,'ack28.py L61-76 one administrative record')
    row('CHECK','241',n,3155,'L36-51 L61-76 original envelope and binding')
    row('NOWRITE','241',n,3155,'ack28.py L69-76 single read-only descriptor')
for glob in ('*-intake-verified','*-independent-readback','*-intake','*-open','begin'):
    row('FORBID','241',str(site/glob),3088,'no other record')
ck('exec/access match',len([r for r in out if r.startswith('RUN | ')]),5)
ck('241 writes',len([r for r in out if r.startswith('WRITE | 241')]),0)
ck('241 data reads',len([r for r in out if r.startswith('READ | 241') and 'administrative record' in r]),3)
ck('241 regular files bounded',constant(py,'LIMIT'),2048)
# The wrapper creates exactly one new numbered directory. The following entries
# name the leaves, not a license to inspect pre-existing directories.
for name in ('request.txt','stdout.txt','stderr.txt','meta.json'):
    child=rel(log/'{new_n}_{host}'/name)
    row('WRITE','pc',child,1925,'L42-54 new wrapper number in its own domain')
    if name!='request.txt':
        row('READ','pc',child,3234,'L60-64 same returned number, no other log')
row('WRITE','pc',rel(log/'index.jsonl'),1925,'L55-56 append one metadata row')
ck('matrix unique',len(out),len(set(out)))
limits={i:files[i] for i in runids+refs+(4501,4502)}
ck('pin coverage',len(limits),20)
claimlines=[f"C{n} | {'exec' if n in runids else 'sha'} | {f} | {h}" for n,(f,h) in limits.items()]
prose="""# DenseTNT 历史接收确认的原岗条件清单 [C4501][C4502]
Tier 1 - 本地静态核对及交接条件 [C1800][C4501]
Action: none

本件留在原保管域，按既有第 07 版和核对纪律 v4 承接，不签放行，不触发请求，不核销 [C13][C27][C1800][C4501][C4502]。
原授权限未核部分一次，沿原事务和原确认承诺，不把早前交付或摘要当作当前记录，保留先前拒收与原差异 [C3079][C3088][C3089][C3191][C3279][C3280][C3284]。
原候选由既有构造规则生成，本件直接核已审 4982 字节，不再渲染，不重跑替身 [C3231][C3246][C3263][C3284][C4501]。

## 逐件执行界面
原请求首行帮助检查，固定解释器禁写字节码，禁卡禁核心转储，核主机、账户和 UID，固定分量逐级不随链接打开，核目录与文件身份及前后稳定，未获目录列名权限 [C3155][C3263]。
按 20261006、20261007、20261008 依序各核一件 ack-sent，原目录权限 0700，文件权限 0600，普通文件单链接且长度在 1 至 2048 字节，核原规范字节、种子、步骤、正文摘要及计划与回执和接收的既定组合承诺 [C3155][C3263]。
无账本、逐窗、评估、混存、封存、标签或重算权限，不旁读其他记录，不传回内容、指纹、路径或异常文本 [C3088][C3155][C4501]。
包装器在 PC 核固定参数和命令限制，按子目录计数取新号，保存本次请求及标准输出、标准错误、元数据，向索引追加一行，原日志域与新号须由原岗独享 [C1925][C3234][C4501]。
两条守卫常量只参与字符串比对，访问表标识源码字面值，不授权对对应位置作文件操作 [C1925]。
once28.py 在摘要核符和独立交接后才调用原口，前台等待真实返回并把本号三件交给验收器 [C3233][C3234][C3232]。
port28.py 核受控文件与目录，五个标记任一已在即停，独占落耗次标记后再核请求和包装器，保留本地返回、两路输出与可判定状态 [C3234]。
receipt28.py 在内存核本地返回、本号、原主机、三项摘要、时序、错误流、逐字转录及状态顺序，不向外部读取 [C3232]。
本地返回 0 不代站端成功，原站端 0 且全符合才接受，70 为未通过，首错停止，后项按未核保留，全局身份或关闭异常按原程序保守拒收，其他异常、超时或不明均停锁 [C3155][C3232][C3233][C3234][C4501]。

## 独立交接
通信恢复后统筹须独立交本次单号、范围、原承诺、精确请求及四件程序绑定、原保管人、指定站、排他短时段与本次实发指令及其可验回执，保持前台原口超时 160 秒 [C1925][C3088][C3233][C3234][C4501]。
原岗须从独立原件核实际签发、时窗有效、无撤回、未用、无同号或共享编号在途及原日志域独享，核五件原字节后才可装入，任何一项不明均停 [C1800][C1925][C3233][C3234][C4501]。
release_lookup(tag, scope, order, request_sha) 应独立核 DENSE241_ACK28_01、DenseTNT-CL1330-T1-a01、原单 C3088 全摘要与 C3263 全摘要，返回经独立验真的当次实发令全摘要，须与原岗事先核定并带入 Original 的 signature 全长吻合 [C3088][C3233][C3234][C3263][C4501]。
不得把参数原样回送，不以既有工程审定、候选或本清单充当本次实发令，程序内部比较无法替代外部真伪及有效性判断 [C3233][C3234][C4501]。
全部满足后使用原岗 Original、原 receipt28 和 once28.after_release 一次，禁止单调内层、重发或替换入口，外回分颗状态及未核项 [C1925][C3232][C3233][C3234][C4501]。
下表新号占位表示原包装器刚分配的本次单号，日志根写项限该新号及索引追加，原日志目录只计编号，其他旧件不在访问范围 [C1925][C3234]。
SUPERSEDED-OK ssh_log.py 原岗固有包装器按本单指定原摘要静核，其他同名前缀工具不接替这个原日志口 [C1925][C4501]。
"""
fence=chr(96)*3
doc=(prose+'\n'+fence+'access\n'+'\n'.join(out)+'\n'+fence+'\n\n'+fence+'claims\n'+'\n'.join(claimlines)+'\n'+fence+'\n').encode('utf8')
new(desk/'DENSE_ACK28_ACCESS.md',doc)
print('entries',len(out),'exec',len(runids),'total',len(limits))
print('draft',sha(doc))
