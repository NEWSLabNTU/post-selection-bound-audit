"""Only original custodian. Retain #10258 non-invocation under the original code and lock."""
from pathlib import Path as P
import sys,io,traceback
sys.path.insert(0,str(P(__file__).resolve().parent))
from desk import *
from station import LOGS,origin
def verify():
    n=20261006
    d=Desk(j.ROOT,n)
    need(d.first_for(name(n)) is None)
    a=d.a
    p=LOGS/'10258_10.4.42.241'
    md=json.loads(get(p/'meta.json','aa8992d18d426c85b2e936afc5a8be6dcd1c10c3a55a7ba6b25a61f22958abc2'))
    need(md['rc']==1 and md['n']==10258 and md['host']=='10.4.42.241')
    need(md['request_sha256']=='d68a13b0717a02c077b743f45c53593bb6bbf54e289803578e0b7fe24df6107a')
    need((p/'request.txt').read_bytes().replace(b'\r\n',b'\n')==get(R/(a+'.sh'),md['request_sha256']))
    need(get(p/'stdout.txt',md['stdout_sha256'])==b'' and b'line 69' in get(p/'stderr.txt',md['stderr_sha256']))
    sh='067e34c7dc9bc29575f1affb01da0ccb289deb624f21c79cab7da801b766d71f'
    raw,meta=origin(10259,sh)
    need(meta['request_sha256']==H((R/'hold06.sh').read_bytes()))
    f=io.BytesIO(raw)
    data={}
    for k in 'first public done intent child terminal consume room admin'.split():
        line=f.readline()
        if k in ('first','public','child','consume'):
            need(line==('WF241 '+k+' MISSING\n').encode())
            continue
        tag,part,size,h=line.decode('ascii').strip().split()
        need(tag=='WF241' and part==k)
        data[k]=f.read(int(size))
        need(H(data[k])==h)
    need(f.read()==b'WF241 END\n')
    done,intent,term,room,admin=[obj(data[k]) for k in ('done','intent','terminal','room','admin')]
    for v in (intent,term):
        for key in ('attempt','args','args_sha','ticket_sha','host','script_sha'):need(v[key]==d.ident[key])
        need(v['schema']=='wf-outer-1' and v['parent']==3627998)
    need(intent['state']=='BEFORE_SPAWN' and term['intent_sha']==H(data['intent']) and term['state']=='NOT_INVOKED')
    need(all(term[k] is None for k in ('pid','wait_status','exit_code','signal')) and term['archive_declaration']=='UNCONFIRMED')
    need(d.m.caller241.pin(term['ticket_sha'])=='beaf724e665ac630343de273001d6b17b7d8f5e4ebc940c4fe61d1057ca421a8')
    need(all(v['attempt']==a and v['seed']==n for v in (room,admin,done)))
    need(admin['status']==done['status']=='HOLD')
    need(all(done[k+'_sha']==(H(data[k]) if k in data else None) for k in 'intent child terminal first public admin consume'.split()))
    need(room['net']==room['available']+room['credit']-94*2**30==13897350640<room['required']==16*2**30)
    need(room['free_mib']==28680 and intent['utc_s']<=room['measured_ns']//NSX<=term['utc_s']<=done['finished_ns']//NSX)
    need(d.t['issued_s']<=intent['utc_s']<d.t['expires_s'])
    get(I/'outer.py',OUTER)
    get(R/'entry_r3.py','f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a')
    return d,data,sh
def main():
    need(sys.flags.isolated and sys.flags.dont_write_bytecode and not sys.flags.optimize)
    d,records,sha=verify()
    need(not (d.p/'closed').exists() and not (d.p/'lock').exists())
    j.inspect_only(d.s,'outcome')
    z=dict(attempt=d.a,seed=d.s,status='HOLD',fit='NOT_INVOKED',control_submissions=1,fit_starts=0,accesses=0,
        unknown_accesses=0,reader_lifetimes=0,gets=0,archive='UNCONFIRMED',reuse=False,evidence=sha,
        terminal=H(records['terminal']),original_ticket=d.ident['ticket_sha'])
    put(d.p/'HOLD',enc(z))
    for k,b in records.items():put(d.p/('hold_'+k),b)
    detail=('原预记保留。管理发令 1，行政入口退出 1。外层 NOT_INVOKED，在资源复核时止于拟合调用前。'
            '06 拟合启动 0，开发数据访问 0，读取器生命周期 0，取窗 0，未知 0，拟合无子进程退出码。'
            '控制端中断 1，拟合中断 0，重启 0。07、08 未预约未发。三颗合计启动 0，访问 0，未知 0。'
            '无归档声明，原号 HOLD，禁止自动重发。#10258、#10259，对账原件 SHA256 '+sha+'。')
    j.append(d.s,'outcome',d.pre.digest,obj(d.x.binding)['labels']['h5_sha256'],detail)
    need(read(d.p/'outcome.verified')['pre']==d.pre.digest and read(d.p/'HOLD')==z)
    print(d.a,'HOLD NOT_INVOKED verified. Control submission 1. Fit starts 0. Accesses 0. Unknown 0. Original retained.')
if __name__=='__main__':
    try:main()
    except Exception as e:
        print('HOLD',type(e).__name__,[(P(x.filename).name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
