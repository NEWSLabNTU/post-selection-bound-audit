"""P06 29L. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/raw_cache29l.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('in-memory function',"k=>{let p=load(\"LNsrc\")[k][0];return load(\"b:\"+p)??load(\"new:\"+p.split(\"/\").pop())}")
    log('direct cache and name cache for C6800',[["b:cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md","undefined"],["new:P06_P09_NEXT_29L.md","undefined"]])
    log('prior step0 excerpt',["self observed 4bc05c516f91ed0740fc74f3cb9a04d212e9346379b181f9fa18494226323d52 expected 4bc05c516f91ed0740fc74f3cb9a04d212e9346379b181f9fa18494226323d52","C6801 cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_NEXT_29L.txt observed 60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9 expected 60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9","C6801 last observed RESULT: PASS expected RESULT: PASS","C6801 filled observed ['draft sha256 after fill: 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363'] expected ['draft sha256 after fill: 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363']","C6800 cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md observed 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363 expected 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363","BEGIN ORDER","1 # P06 首支已收与 P09 上下游接续 [C4038][C5215][C5183]","2 Tier 1 - 统筹核收安装候选，实际加载与部署仍分开。P09 原岗不参与辅助单，交收角色分离 [C13][C4038][C5042]。","3 Action: none","4 台北 2026-12-29 12:04。本单只用本机点名的普通程序、非研究行政件与全人工样本，按两技能 07、纪律 v4 全文和第零步执行。限各自前单所引普通源码及这里点名的程序。各在本人原 29i 同级或下级另建 29l，首跑前固定计划、核验程序与原预期，留证、差分、前提、扫描和回执。旧项不复跑。未有现场、实物、真值、日志正文、发令、推送或评分权。禁止改变旧软件或在跑实验 [C13][C27][C1800][C4038][C5042][C5190]。","5 1. 118 原岗。第 12803 号已在 12:01:06 到 12:01:07 实退 0，原两流与请求核符，安装候选 Python 3.10.22、NumPy 2.2.6、h5py 3.16.0，十三件范围齐。只核到测量与原锁对应。本岗请基于首支独立测量，找原部署与手中已有签发依据的确切对应。仅限本机开发 06 原软件部署、安装和既有控制根行政底单，先复用 29K 已核材料，不查标签、共用试验日志、其他任务或磁盘实物。若没有历史部署证，按现有工程授权备最小独立取证请求，沿已列路径只核控制根与十五件包内及四件包外的实际部署版本，安装出处能否独立证实单列。仅差集，不能用自己的待验输出当预期，不构造核准或发站。四笔审批分列，双卷仅临发再测 [C4063][C4622][C5180][C5182][C5190][C5210][C5211][C5212][C5213][C5214][C5215]。","6 2. P09 主机与写端原 142 岗。原 29K 的 cursor29k 已交，只验人工回调。请接生产方 acquire 以前的独占预约，保管方外部提供同一把锁、同代未撤回及原身份，实际入口从首个 head 前至 release 后禁止跨进程第二次领取。先核与第 3 项接口分界，切勿全程拿住读端锁。以人工代次和同机两个独立进程实测开头竞争、领取后撤回和异常离开，不能把人工发证当作现场。原软件没有服务时交事前可落地的本机程序与所需来源，不能重建真实输入。只补原游标没有验证的跨进程持有方环节 [C4038][C4626][C4964][C4968][C4969][C5183][C5185][C5187]。"])
    import mmap
    me()
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    with src.open('rb') as fh,mmap.mmap(fh.fileno(),0,access=mmap.ACCESS_READ) as mm:
        pos=mm.find(b'P06_P09_NEXT_29L.md')
        log('original source',str(src),pos,len(mm))
        mm.seek(mm.rfind(b'\n',0,pos)+1)
        for_call=None
        while mm.tell()<len(mm):
            at=mm.tell()
            ln=mm.readline()
            if not ln.endswith(b'\n') or b'response_item' not in ln[:200]:continue
            event=json.loads(ln)['payload']
            kind=event.get('type')
            if kind in ('function_call','custom_tool_call'):
                entry=event.get('input',event.get('arguments',''))
                if 'text(l(get("C6800"),1,5))' in entry and entry.startswith('const get='):
                    for_call=event.get('call_id')
                    log('raw call',at,for_call)
                    log(entry)
                    log('repr',repr(entry))
            if kind in ('function_call_output','custom_tool_call_output') and for_call is not None and for_call==event.get('call_id'):
                log('raw return',at)
                log(event.get('output'))
                break
    me()
