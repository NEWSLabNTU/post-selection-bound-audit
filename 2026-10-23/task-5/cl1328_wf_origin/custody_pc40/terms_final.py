"""Only the named order and already bound PC administrative documents and program text.
No original outputs, archive, log, credential, OS user, real numbers or input roots."""
from pathlib import Path
import os,ast,hashlib,json,re
T=Path('D:/Codex/2026-10-23/task-5')
D=Path(__file__).resolve().parent
A=T/'cl_mainline_coord_resume_20261226/takeover'
O=D.parent/'evidence_link_pc_1228/once28'
name='WF241_SUMMARY_PC_PRIVATE_AUDIT_AM28'
def check(key,want,got):
    print(key,'expected',want,'observed',got,file=f,flush=True)
    if type(want)!=type(got) or want!=got:raise SystemExit(2)
def src(k,p,h):
    b=p.read_bytes()
    check(k+' bound PC material',True,p.resolve(strict=True)==p and hashlib.sha256(b).hexdigest()==h)
    return b.decode('utf8')
def has(k,s,*parts):check(k,True,all(p in s for p in parts))
with (D/'records/terms_final.txt').open('x',encoding='utf8',newline='\n') as f:
    h='768e645d943c48e99599b0847fdd1c2a71270770bb28b60800f8e7faf4a2192f'
    md=src('order',A/(name+'.md'),h)
    r=src('receipt',A/('CLAIMS_'+name+'.txt'),'fb9da2e3627362a2b1e5e699fa5e0be9ce93f00a0fc664f910972792a70bb21e').splitlines()
    check('draft binding',True,r[1]=='draft sha256 after fill: '+h)
    check('gate','RESULT: PASS',r[-1])
    rows=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',md,re.M)
    check('claim count',14,len(rows))
    check('matched receipt text only',14,sum(r.count(f'{k} sha {T/p} expected {v} | observed {v} | MATCH')==1 for k,p,v in rows))
    refs={k:src(k,T/p,v) for k,p,v in rows if k!='C27'}
    check('pinned PC documents',13,len(refs))
    has('responsibilities',refs['C13'],'工程、排期、资源和验收你代批','仍由我本人批')
    auth=json.loads(refs['C3081'])
    check('new internal purpose only',True,auth['message']=='01a2b88a-05a9-7a71-b9e6-7b8d8fe23777' and auth['source']['answer']=='同意，仅补这些现成汇总')
    has('scope only',auth['source']['question'],'Wayformer WOMD 原岗一次','排除已收的 base.T3','不开逐窗、不重算、不读标签')
    has('engineering answer scoped to original question',refs['C80'],'DenseTNT','工程问题')
    has('prior operator handback',refs['C56'],'IDENTITY_STATUS_ONLY','UNPROVEN','NOT_CHECKED')
    check('prior gate','RESULT: PASS',refs['C57'].splitlines()[-1])
    a=refs['C101'].splitlines()
    check('independent administrative audit only',True,'end observed [\'IDENTITY_STATUS_ONLY\'' in refs['C101'])
    for i in ('06','07','08'):
        check('seed '+i+' administrative linkage only',1,sum(x.startswith(i+' registration observed ') and x.split(' expected ')[0].count('LINKED')==11 for x in a))
        check('seed '+i+' same limitations',1,sum(x.startswith(i+" limits observed ['RECORDED', 'UNPROVEN', 'UNPROVEN', 'UNPROVEN', 'NOT_CHECKED']") for x in a))
    grant=src('original grant code',T/'cl1328_wf_origin/grant28.py','78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb')
    issue=src('original issue code',T/'cl1328_keyan10/work/issue28.py','acea6fff36cf0c15aa750300626394fd490a7618618c8cf6aac5118f395988ee')
    prog=src('new limited request',O/'summary_once.sh','914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee')
    pc=src('PC verifier',O/'pc_receipt.py','0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728')
    hist=src('prior PC distinction',O/'HANDOFF_WF_PROVENANCE_PC_1228.md','89754a7ea6dcfaad4b9adf3580428457d1625a3dc8b54ae2a6c69c6e3ed7ab1a')
    role=os.environ.get('CODEX_THREAD_ID')
    check('current thread equals issued operator and new verifier',True,bool(role) and ("OP='"+role+"'") in grant and ("op='"+role+"'") in issue and ("THREAD='"+role+"'") in prog)
    has('issuer binding',issue,"scope='WF_SUMMARY_ONLY'","operator=wire(dict(op=op,authority=h(owner)","restriction='recipient27 only, no keys, rows or private tables'")
    has('old evidence limit',hist,'实际接收程序所载版本','独立留存的行政凭据')
    has('no substitution of receiver',refs['C3281'],'原旧版接收程序不在执行链','旧版身份保持未证')
    has('new request verifies original role',prog,"op['op']==THREAD","op['authority']==OWNER28","MODE='SUMMARY'","OLD_RECEIVER_VERSION=None","need(len(done)==5","need(sha(b)==done[4]['files'][name])",'downstream_release=False')
    has('receipt nonrelease',pc,"ob['downstream_release'] is False","validate(ob['rows']) is True","'RESTRICTED_WIRE_ONLY'")
    has('old absolute path and old num rule mandated',refs['C3281'],'原绝对路径','目录数加一')
    has('original protection and no ordinary copy',refs['C3303'],'普通权限位置不得有正文、受限摘要或临时副本')
    has('existing original path risk',refs['C3379'],'删除目录自身','现有目录不能直接受理')
    has('PC former shared-row proposal only',refs['C3341'],'普通索引只追加','未形成可发程序')
    has('old custody domain',refs['C3275'],'本机只准由同一受托保管端在原日志域内留取当次完整回执','若原日志保存范围或权限不能满足这个条件则不发')
    has('engineering constraints',md,'原 ssh_log.py 同字节及原保护','禁改已有目录、改共享索引','不作无用重复试验')
    has('prior actual limits',refs['C3379'],'三个反例','父端从保留句柄读回','未证明原目录安全','同账号其他调用隔离')
    has('prior cases',refs['C3341'],'原 68 例采用已交结果','30 例符合预期','29 个拒绝')
    has('independent number, both exit gates',pc,"m['n']==issued_number","wrapper_exit==0","type(m['rc']) is int and m['rc']==0","not err","m['stdout_sha256']==digest(out)","m['stderr_sha256']==digest(err)","m['request_sha256']==issued_sha==digest(request)")
    w=refs['C1925'].splitlines()
    for n,s in [(7,'HERE = pathlib.Path(__file__).resolve().parent'),(8,"LOG = HERE / 'ssh_log'"),(41,'n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1'),(42,'d.mkdir()'),(43,"'request.txt'"),(44,'StrictHostKeyChecking=yes'),(48,'capture_output=True'),(51,"'timeout'"),(52,'stdout_sha256='),(53,'write_bytes(so)'),(54,"'meta.json'"),(55,"open(LOG / 'index.jsonl', 'a'"),(56,'json.dumps(meta)'),(57,'sys.stderr.write'),(59,'return 0')]:
        check('wrapper L'+str(n),True,s in w[n-1])
    tree=ast.parse(refs['C1925'])
    check('LOG store line(s)',[8],sorted(x.lineno for x in ast.walk(tree) if isinstance(x,ast.Name) and x.id=='LOG' and isinstance(x.ctx,ast.Store)))
    main=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='main')
    check('wrapper option list',['host','--cmd','--script','--timeout','--allow-term-own'],[x.args[0].value for x in sorted(ast.walk(main),key=lambda x:getattr(x,'lineno',999)) if isinstance(x,ast.Call) and isinstance(x.func,ast.Attribute) and x.func.attr=='add_argument'])
    check('wrapper unconditional tail',[40,41,42,42,43,44,46,47,52,53,53,54,55,57,57,58,59],[x.lineno for x in main.body if x.lineno>=40])
    check('exclusive leaf creation without exist_ok',True,isinstance(main.body[-14].value,ast.Call) and main.body[-14].value.func.attr=='mkdir' and not main.body[-14].value.args and not main.body[-14].value.keywords)
    check('full record appended without field selection',True,w[55].strip().startswith('f.write(json.dumps(meta) +'))
    print('HOLD: original absolute path implies ordinary shared index writes. No old log or previous denied receipt touched. Role linked, historic loading unproven.',file=f)
