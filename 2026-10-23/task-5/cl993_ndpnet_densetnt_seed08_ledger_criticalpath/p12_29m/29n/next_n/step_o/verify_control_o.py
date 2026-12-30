"""Synthetic controls on a virtual file system, no invocation, no real authority."""
from pathlib import Path
import ast,copy,json,stat,subprocess,sys
from types import SimpleNamespace as NS
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import build_control_o as b
from fixture_o import FS,rejected,ck
from verify_install_o import get,inert
e=b.old.e
t=1700000000000000000
def sample():
    a=json.loads(b.bound(D.parent/'REQUEST_DENSE_ENTRY_29N.json','4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218'))['template']
    a.update(grant='1'*64,generation='2'*64,interpreter='3'*64,cpu=0,admitted_ns=t-1,expires_ns=t+e.WALL+9000000000)
    a['resources'].update(available=(40<<30)+1,commitments=[['4'*64,7,6]],cores=1000000,tasks=3,threads=3,
        scratch=1<<20,quota=1<<22,free_bytes=1<<22,inodes=8,free_inodes=50)
    return a
def main():
    v,(table,items)=inert(get())
    fs=FS()
    # Seed virtual metadata directly; the installation was tested separately.
    with v['Tree'](fs) as tree:
        sizes=v['spec'](table)
        tree.parents()
        tree.dirs(sizes,True)
        receipt=e.raw(dict(parent=list(tree.pkey),root=list(tree.keys['']),t5=list(tree.keys['t5']),
            files=56,directories=65,bytes=418877,manifest=v['TABLE'],state='SOFTWARE_READ_BACK'))+b'\n'
        for name,data in items:tree.create(name,data)
    fs.writes.clear()
    a=sample()
    c=e.raw(a)
    args=dict(receipt=receipt,receipt_pin=b.sha(receipt),install_pin='5abdb8d1329171b305f37c89b5bfae8b83ebe9fc5a13cfd4ffe2a05915f3e66b',
        control=c,control_pin=b.sha(c),python_pin=a['interpreter'],grant=a['grant'],generation=a['generation'],
        confirmed_row=('DenseTNT',86400,34359738368,t-100,t+500),now_ns=t)
    cmd=b.render(**args)
    bash=subprocess.run(['C:/Program Files/Git/bin/bash.exe','--noprofile','--norc','-n','-s'],input=cmd,capture_output=True)
    ck('syntax only',(bash.returncode,len(bash.stdout),len(bash.stderr)),(0,0,0))
    prefix,body=cmd.split(b" -IBS - <<'DT29O_CONTROL'\n")
    defs,tail=body.split(b'\nraise SystemExit(control_main(PACKAGE))\nDT29O_CONTROL\n')
    original=b.old.render(v['ROOT'],c,b.sha(c),a['interpreter'],t)
    ck('exact original splice',prefix.removesuffix(b.old.PYTHON.encode('ascii'))+tail==original,True)
    ck('single original parent and no child CLI',(cmd.count(b'\nexec '),cmd.count(b' --supervise '),cmd.count(b'--p12-meter-worker')),(1,1,0))
    q={'__name__':'control_fixture'}
    exec(compile(ast.parse(defs,feature_version=(3,10)),'<control-defs>','exec'),q)
    tab,raw,cc,m=map(bytes.fromhex,q['PACKAGE'])
    ck('original binding',(tab,raw,cc)==(table,receipt,c),True)
    m=json.loads(m)
    def put(f,meta=m,clock=lambda:t,raw=raw,ctrl=c):q['commit'](f,clock,tab,raw,ctrl,meta)
    folder=v['ROOT']+'/'+v['REL']
    goal=folder+'/CONTROL.json'
    good=copy.deepcopy(fs)
    put(good)
    ck('only control',(good.writes,len(good.reads),len(good.handles))==([goal],57,0),True)
    ck('original control readback',(good.contents[goal]==c,stat.S_IMODE(good.nodes[goal].st_mode)),(True,0o600))
    rejected('occupied-control',lambda:put(good),'occupied')
    ck('same one write',len(good.writes),1)
    for k,value,reason in [('install_pin','5'*64,'fixed'),('receipt_pin','5'*64,'receipt-pin'),
                 ('control_pin','5'*64,'control-pin'),('generation','4'*64,'same-generation'),
                 ('grant','4'*64,'same-generation'),('python_pin','4'*64,'binding'),
                 ('row',['DenseTNT',86400,34359738367,t-100,t+500],'row')]:
        candidate=dict(m,**{k:value})
        rejected(k,lambda:put(fs,candidate),reason)
    rejected('admission-expiry',lambda:put(fs,clock=lambda:t+500),'admission-expired')
    rejected('altered bytes',lambda:put(fs,ctrl=c+b' '),'control-pin')
    for k in ('memory','time','entry'):
        bad=copy.deepcopy(a)
        if k=='memory':bad['resources']['available']-=1
        if k=='time':bad['expires_ns']=t+e.WALL-1
        if k=='entry':bad['entry']='6'*64
        bad=e.raw(bad)
        rejected(k,lambda:put(fs,dict(m,control_pin=b.sha(bad)),ctrl=bad),'binding' if k=='entry' else k)
    ck('no write on preflight',len(fs.writes),0)
    for k,reason in [('once','occupied'),('root','placement'),('software','readback'),('disk','headroom'),
                     ('readback','readback'),('expiry','admission-expired')]:
        g=copy.deepcopy(fs)
        clock=lambda:t
        if k=='once':g.add(folder+'/once',stat.S_IFDIR|0o700)
        if k=='root':g.nodes[v['ROOT']].st_ino+=999
        if k=='software':
            path=v['ROOT']+'/'+v['ENTRY']
            data=g.contents[path]
            g.contents[path]=data[:-1]+bytes([data[-1]^1])
        if k=='disk':g.usage.f_favail=8
        if k=='readback':g.bad='control'
        if k=='expiry':clock=iter([t,t,t+500]).__next__
        rejected(k,lambda:put(g,clock=clock),reason)
        ck(k+' writes and open handles',(len(g.writes),len(g.handles)),(int(k in ['readback','expiry']),0))
    # Inspect the original hook with synthetic harmless events only; never install a live hook.
    class API(FS):O_RDWR,O_TRUNC,O_APPEND=2,512,1024
    def close():pass
    def read():pass
    tr=e.Trace(NS(a=NS(admin_bytes=close),_fetch=read))
    for k in ('/proc/stat','/proc/123/stat','/proc/123/status','/proc/self/statm'):
        tr.accept(None,{},k,0,True,API)
    tr.hook('os.listdir',('/proc/',))
    ck('simulated meter no business events',(tr.events,tr.bad),([],False))
    rejected('unlisted lazy load',lambda:tr.accept(None,{},'lazy.py',0,False,API),'open-mode')
    rejected('unsupported procfs',lambda:tr.accept(None,{},'/proc/self/fd',0,True,API),'open-mode')
    rejected('enumeration outside procfs',lambda:tr.hook('os.listdir',('dummy',)),'enumeration')
    ck('bad event sticks',tr.bad,True)
    print('CONTROL VIRTUAL PASS')
if __name__=='__main__':main()
