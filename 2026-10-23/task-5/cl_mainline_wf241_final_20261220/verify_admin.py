"""Re-read public installation and synthetic checks from the named local admin logs only."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify_local import *
def admin():
    pins={10248:'aff8efcae4a585c5887a3887d9aee1ff5ff35dca7475408cc3e7356d6871048a',10252:'aa3703f57621fa03009e82af2e97e338435fc8b0c35f108bf7909acfddb55372',10253:'4d8d22e32919db2306efe4577df2171cc30848ff81ccc8cdba913df3601f8758',10254:'7fef2fc5d01fe67beac2f0f852dcb7da9d280b3aa63d192d0d57ac6a72c7790c'}
    src={10249:'synthetic.sh',10250:'inspect_synthetic.sh',10251:'synthetic_trace.sh',10252:'spawn_diag.sh',10253:'add_r3.sh',10254:'synthetic_r3.sh'}
    result={}
    for i in range(10248,10255):
        p=root/'cl131_post_seed2_tools/phase_b/ssh_log'/('%s_10.4.42.241'%i)
        m=json.loads((p/'meta.json').read_bytes())
        match((m['n'],m['host'],m['rc']),(i,'10.4.42.241',int(i in (10249,10251))))
        cmd=(p/'request.txt').read_bytes().replace(b'\r\n',b'\n')
        match(h(cmd),m['request_sha256'])
        if i in src:match(cmd,(w/src[i]).read_bytes())
        else:
            match(m['request_sha256'],'4db96b0d6f72f4d448b2250f98bf02a0055e5852eae0f8be0c4474602cf1b770')
            match(m['stdin_sha256'],'d725ae9efa9b32d841237ed034376fbb4fce1d8dba26d232e39b2dba7846b167')
            ref(p/'stdin.txt',m['stdin_sha256'])
        out=ref(p/'stdout.txt',m['stdout_sha256'])
        err=ref(p/'stderr.txt',m['stderr_sha256'])
        if i in pins:
            match(h(out),pins[i])
            match(err,b'')
        result[i]=out.decode('ascii')
        print(i,m['end'],'rc',m['rc'],'stdout',h(out))
    b=ref(w/'INSTALL.json','1be66b615d15d75301546977afed8650eb387f0cd80955e95e77ed96e5b00b4d')
    cfg=json.loads(b)['final']
    suffix='69 '+h(b[:-1])
    match(result[10248].splitlines(),['SOURCE_RUNTIME 166 '+suffix]+['READBACK %s %s %s'%(n,v,v) for n,v in sorted(cfg.items())]+['PLACED '+suffix+' NO_TICKET_NO_RUN'])
    assert 'NotImplementedError' in result[10251]
    assert 'setsid unavailable' in result[10252]
    r='f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a'
    data=ref(w/'entry_r3.py',r)
    match(result[10253].split(),['ADD_ONLY','/home/thsxw/cl788/wf1302b/review/entry_r3.py',r,r])
    match((w/'add_r3.sh').read_bytes().count(data),1)
    expect=[]
    for n in (6,7,8):
        expect.extend(['SYNTH 2026100%d observed PENDING expected PENDING'%n,'SYNTH_CHAIN 2026100%d admin=MATCHED first-before-fd61=YES duplicate-clear=FALSE'%n])
        match((w/f'unused0{n}_r3.sh').read_bytes(),(w/'unused06_r3.sh').read_bytes().replace(b'20261006',('2026100%d'%n).encode()))
    match(result[10254].splitlines(),expect+['SYNTHETIC_ONLY PASS'])
    print('Independent local readback of 69 installed members and 166 environment checks, then separate administration adapter and synthetic cases verified. R2 failures preserved.')
    for n,b in {'desk.py':'22333a7218811035acf1b180a3360b9cbf69402ca77a8077bbe322d94c0e0161','journal.py':'199a348e06a49e3e1cf10a8017d426cd3e90c64d059daad60d465c8908c5dd02','station.py':'d10af93faa15e1499c7aee493c91f95bdd9ac98a11bfe0d1d7add8b4bdd25e41','frames.py':'bb45595c256f593979181c15160b5adb0d4528ffeab7dd1e245caa7354ebd3ee','test_desk.py':'3fc44606d4151aae0a92a625f210f90e255aea1350627fbb19d23759fdbdd50c','interface_test.py':'9e408d26caf0507a87f3604ae7710e11e17dfaf9f7b6516b0d5b28552d4c9ded'}.items():ast.parse(ref(k/n,b))
    for n,b in {'wf_custody02.txt':'8c19cf94ade01dc50ed933cfc62dfe5732b655bd286306f0a30d392a4c25c2cb','wf_transport01.txt':'d59bf523db4b4c3d03e048c0ff4b1d2bd7780b7a11978d72dcd80bc6982b51d6','wf_desk01.txt':'c2d6c2859825df50c8be1d64117c0039df7156428a9f6d7a3edb3fc00cc4af8d'}.items():ref(k.parent/'records'/n,b)
    print('PC public references checked, no private journal consulted.')
if __name__=='__main__':admin()
