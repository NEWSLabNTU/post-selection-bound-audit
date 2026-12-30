"""Only local disposition of the first custody record and native rename result."""
from pathlib import Path
import contextlib,sys,re,io,hashlib,json
D=Path(__file__).resolve().parent
W=D.parent/'work'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def main():
    assert __debug__ and sha(Path(__file__))==sys.argv[1] and sys.flags.isolated and sys.dont_write_bytecode
    assert sha(W/'private_o.py')=='5480049a80040ffd4ac63eb949f7df22c735a55db87ff2945c9653cc7bcd39a5' and sha(W/'seal_o.py')=='9e6d534492aeab70fac854333e3e9a9f8e730ae0f329571e62719c35c0a1fe88'
    sys.path.insert(0,str(W))
    import private_o as p
    user=p.s.owner()
    root=p.private_root(user)
    support=root.with_name(root.name+'_support')
    safe=support/'c3'
    rec=safe/'records'
    with p.held(support,user),p.held(safe,user),p.held(rec,user):
        def read(n):
            with p.held(rec/n,user,False):return (rec/n).read_bytes()
        out=json.loads(read('driver.post'))
        valid=out['stage']=='PRESERVE' and out['after']=='b9e0f89051c56cf0cacbd424798c1b89638287f38224c61a45d01686751cf5f1'
        err=read('archive.err').decode('utf8','replace')
        last=out['checks'][-1]
        result=[valid,last['field'] if last['field'] in ('native archive','native errors','native moves','same ACL','former locations vacant','volume identity','unchanged bytes','preserved hashes') else 'OTHER',last['observed'] if type(last['observed'])==int else None]
        err=re.sub(r'\x1b\[[0-9;]+m','',err)
        names=('Get-Acl','Get-FileHash','Get-Item','Rename-Item','Get-CurrentFileBound','Join-Path','MethodInvocationException','InvalidOperation','Error','ParserError','Access is denied','not recognized','Could not','argument','denied','Cannot','binding','already exists','owner','parameter','folder','scope','object','custody','destination','before','changed','after','expression','CategoryInfo','ExecutionPolicy','not found','UnauthorizedAccessException','specified','path','invalid','source','index','security','provided','member','null','true','false','unsupported','Line','AccessControl','resolved','blocked','extension','Version','error','GetSecurityDescriptorSddlForm','Cannot find','无法','拒绝','无效','未找到','出错','不允许','权限','方法','类型','路径','解析','参数','名称','异常','属性','对象','指定','禁止','文件','句柄','占用','正在','使用')
        result.append([i for i in names if i.lower() in err.lower()])
        result.append(re.findall(r'(?:save_separate_biz5.ps1:|Line:\s*|^\s*)(\d{1,3})\b',err,re.M))
        result.append(['native pre and rename exits',json.loads(read('pre.exit'))['rc'],json.loads(read('archive.exit'))['rc']])
        result.append(['successful names reported',len(read('archive.out').splitlines())])
        result.append(['share', 'because it is being used by another process' in err])
        result.append([(support/q).exists() for q in ('DT_CONTROL_ACCESS_Q5.md','CLAIMS_DT_CONTROL_ACCESS_Q5.txt','REJECT_P10_Q5.md','CLAIMS_REJECT_P10_Q5.txt')])
        with p.held(root,user):result.append(any((root/n).exists() for n in ('issued2.json','registration2.json','CONTROL_AND_RUN.sh','wait2.json','unresolved2.json')))
        return result
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        result=main()
except BaseException as e:
    print('Record review unavailable',type(e).__name__)
    sys.exit(1)
print(json.dumps(result,ensure_ascii=True))