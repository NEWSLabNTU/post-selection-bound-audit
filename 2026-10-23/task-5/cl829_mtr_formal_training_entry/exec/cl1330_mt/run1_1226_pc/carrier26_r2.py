"""PC carrier, no shell. One approved file per invocation; never chains or retries.
The print-only CLI is for review. Run only with a separate instruction naming that exact request and number."""
from pathlib import Path
import hashlib, json, re, sys, subprocess
home=Path(__file__).resolve().parent
root=home.parents[3]
wrapper=root/'cl131_post_seed2_tools/phase_b/ssh_log.py'
wp='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
pins={
  "shards.sh": "fbbf78e4df21334efeb6adfe65211a2f5aa4e584b2258ba46b16b7edc9f9c74c",
  "check.sh": "d4156eb7ced0e730e43e4a3be00efc32658b6150d75872986e6ea17f97c0784c",
  "prelabel.sh": "073c7add0d7f42ab794fdb96438d614458c53e2eb39034a5674e92f3bfc2496b",
  "receipt_check.sh": "7c14c0d554f76f470a0d8dce0be74f452313442199a21eee72034341f67463b4",
  "receipt_prelabel.sh": "55c43e0bb787d72488dc295b20a6d9282048d4af77497db2981916853cfe7c47",
  "started.sh": "ff8f20cdf105aac36e83923c373735842c9d4fa7b4260f1f6c07d26ffa344930",
  "look0.sh": "aaaae4aab781844ac75ac191d31ca22f9fa2df0c9c19e6df3b4b6895c7028049",
  "look540.sh": "cca534bc02ba327e586475541b387c9d857443c1be0666fc1ed5b073ace676bd",
  "look_all540.sh": "5abd4fbeabe68a3e02abdd0f4f2ebd5725af7bf62b1bf32e9a4f1da544ff948c",
  "single06.sh": "efba13291fa9da6932f22bb09f0eedcf745f92e67d3ede98dcddbf044f2d899d",
  "after06.sh": "940a41ae501e946f9ee73a8c7383b84b7bb50049717ae952451b4d94e15e6f16",
  "active06.sh": "476da6f311e6566e371d672ca3bc438ddde071814454becb6c4a4e5d7eb51b50",
  "close06.sh": "7056b5b08df4c4af54b69c263926db282a6978917f5b09af6334384f359fd9e7",
  "active07.sh": "4040209770bec8c5d2b6a8dcfa1baa5b2726d35b2984580761383b236c878163",
  "close07.sh": "0548ac00f8a86a2050e955db4aed9873bd8cac6e5f2003fc8b0fd9c96408335c",
  "active08.sh": "67fa0ac56aedce648e4bda58a99ca7653240ed946f750df97e2fd807ce9d8077",
  "close08.sh": "37d625fb8a4b50df4bb96ba4c2f0e566a20295fcb400d768b45c1ba5015590d1",
  "look_all0.sh": "c24fc70fee5df3ed1fbaf8bab78809cbc94ddf906b7868b979d29b7a514adc59"
}
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,msg):
    if not ok:raise ValueError(msg)
def argv(name,expected):
    need(name in pins and expected==pins[name],'request pin')
    file=home/name
    need(sha(file.read_bytes())==expected and sha(wrapper.read_bytes())==wp,'local drift')
    return [sys.executable,'-IB',str(wrapper),'10.4.42.241','--script',str(file),'--timeout','660' if name in ('look540.sh','look_all540.sh') else '600']
def deliver(name,expected,tag,toolpin):
    need(sha(Path(__file__).read_bytes())==toolpin,'carrier pin')
    cmd=argv(name,expected)
    if name in ('check.sh','prelabel.sh','single06.sh','after06.sh'):need(tag=='once','sole request')
    else:need(re.fullmatch('[0-9]{4}',tag),'ordinal')
    with (home/'records'/('wire_'+name+'_'+tag+'.txt')).open('x',encoding='utf8') as log:
        def emit(*x):print(*x,file=log,flush=True)
        emit(cmd,expected,toolpin)
        a=subprocess.run(cmd,cwd=root,capture_output=True)
        emit(a.returncode,a.stdout.decode('utf8','replace'),a.stderr.decode('utf8','replace'))
        m=re.search(rb'\[ssh_log\] #(\d+) host=10\.4\.42\.241 ',a.stdout)
        need(a.returncode==0 and m,'no wrapper receipt')
        folder=wrapper.parent/'ssh_log'/(m[1].decode()+'_10.4.42.241')
        meta=json.loads((folder/'meta.json').read_bytes())
        emit(folder,meta)
        need((meta['n'],meta['host'],meta['request_sha256'])==(int(m[1]),'10.4.42.241',expected),'identity')
        need((folder/'request.txt').read_bytes().replace(b'\r\n',b'\n')==(home/name).read_bytes(),'request bytes')
        for k in ('stdout','stderr'):
            need(sha((folder/(k+'.txt')).read_bytes())==meta[k+'_sha256'],k)
        need(cmd==argv(name,expected) and sha(Path(__file__).read_bytes())==toolpin,'post')
        print(folder,meta,flush=True)
        emit('remote rc observed',meta['rc'],'expected',0,'stderr observed',meta['stderr_sha256'],'expected',sha(b''))
        return meta['rc'] if type(meta['rc']) is int and meta['rc']!=0 else (0 if meta['rc']==0 and meta['stderr_sha256']==sha(b'') else 99)
if __name__=='__main__':
    if len(sys.argv)==6 and sys.argv[1]=='send':sys.exit(deliver(*sys.argv[2:]))
    if len(sys.argv)!=1:raise SystemExit('invalid mode')
    for key,val in pins.items():print(key,val,argv(key,val))
