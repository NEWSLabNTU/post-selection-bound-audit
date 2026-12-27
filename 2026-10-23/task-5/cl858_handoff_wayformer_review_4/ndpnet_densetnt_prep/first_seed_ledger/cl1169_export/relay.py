from pathlib import Path
import os,sys,subprocess,time,hashlib,json,zlib,re,base64,shutil,datetime,uuid
import copier as c
from parts import entries,B
o=Path(__file__).resolve().parent
logs=o.parents[3]/'cl131_post_seed2_tools/phase_b/ssh_log'
wrapper=logs.with_suffix('.py')
r=o/'relay_pc'
r.mkdir(exist_ok=True)
assert r.drive.upper()=='D:' and r.resolve()==r
for k in ('TMP','TEMP','TMPDIR'):os.environ[k]=str(r)
assert c.sha(wrapper)=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
assert c.sha(o/'VERIFIED.json')=='baf775430d56601a7f7775eae45d6794b700f1a5acb6dc87d657312d2db733e5'
spec=json.loads((o/'VERIFIED.json').read_bytes())
src='/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export'
dst='/home/thsxw/womd_recv_v1/ndpnet/.cl1169'
prefix=("nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader >/dev/null || exit 9\numask 077\nexec nice -n 19 python3 -B "+dst+"/receive.py\n").encode()
def log(*a):print(c.clock(),*a,flush=True)
def check_d():
    free=c.budget(r,c.PC_LIMIT)
    return free
def save(p,obj):c.exclusive(p,(json.dumps(obj,sort_keys=True)+'\n').encode(),c.PC_LIMIT)
def call(host,script):
    req=c.sha(script)
    for i in range(5):
        check_d()
        start=time.monotonic()
        p=subprocess.Popen([sys.executable,'-B',str(wrapper),'10.4.42.'+str(host),'--script',str(script),'--timeout','1500'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=dict(os.environ,PYTHONUTF8='1'))
        tail=b''
        while True:
            b=p.stdout.read(1048576)
            if not b:break
            tail=(tail+b)[-4500:]
        p.wait()
        match=re.search(rb'\[ssh_log\] #(\d+) host=10\.4\.42\.(\d+) rc=(\S+)',tail)
        if not match:
            if b'FileExistsError' in tail:
                log('WRAPPER_SLOT_COLLISION',host,i)
                time.sleep(4)
                continue
            raise RuntimeError(('wrapper failed',p.returncode,tail[-250:]))
        folder=logs/('%04d_10.4.42.%s'%(int(match[1]),host))
        meta=json.loads((folder/'meta.json').read_bytes())
        assert meta['request_sha256']==req and meta['host']=='10.4.42.'+str(host)
        info=dict(meta,seconds=time.monotonic()-start)
        with (r/'calls.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(dict(info,script=script.name))+'\n')
        if meta['rc']==0:
            assert c.sha(folder/'stdout.txt')==meta['stdout_sha256']
            return folder,info
        if meta['rc'] in (255,'timeout',75):
            log('RETRY',host,meta['n'],meta['rc'])
            time.sleep(15*(i+1))
            continue
        raise RuntimeError((meta,(folder/'stderr.txt').read_bytes()[-900:],tail[-450:]))
    raise RuntimeError('network retries exhausted')
def validate(path,ident,length):
    c.regular(path)
    with path.open('rb') as f:
        assert f.read(len(prefix))==prefix
        body=f.read()
    assert body.endswith(b'\n') and body.count(b'\n')==1
    tag,a,b,encoded=body[:-1].split(b' ',3)
    assert tag==b'#'+ident.encode()
    compressed=base64.b64decode(encoded.replace(b'_s',b'/').replace(b'_p',b'+'),validate=True)
    assert base64.b64encode(compressed).replace(b'+',b'_p').replace(b'/',b'_s')==encoded
    assert c.H(compressed).encode()==b
    data=zlib.decompress(compressed)
    assert c.H(data).encode()==a and len(data)==length
    return data,a.decode(),b.decode()
def part(name,i,size):
    ident=name+'.'+str(i)
    length=min(B,size-i*B)
    frame=r/(ident+'.wire')
    ticket=r/(ident+'.json')
    d0=check_d()
    if ticket.exists():
        rec=json.loads(ticket.read_bytes())
        if not frame.exists():
            assert (r/(name+'.cleaned')).is_file()
            return None
        assert c.sha(frame)==rec['wire_sha256']
        return validate(frame,ident,length)[0]
    if not frame.exists():
        command=("nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader >/dev/null || exit 9\n"
          "set -eu\ncd "+src+"\n"
          "if test -f pack.exit && test \"$(cat pack.exit)\" != 0; then exit 67; fi\n"
          "test -f parts/"+ident+".ok || exit 75\n"
          "printf '%s' '"+base64.b64encode(prefix).decode()+"' | nice -n 19 base64 -d\n"
          "exec nice -n 19 cat parts/"+ident+".frame\n").encode()
        script=r/(ident+'.fetch.sh')
        c.exclusive(script,command,c.PC_LIMIT)
        folder,down=call(243,script)
        save(r/(ident+'.source.json'),down)
        os.link(folder/'stdout.txt',frame)
    else:
        down=json.loads((r/(ident+'.source.json')).read_bytes())
    wire=c.sha(frame)
    assert wire==down['stdout_sha256']
    data,h,compressed=validate(frame,ident,length)
    folder,up=call(241,frame)
    ans=(folder/'stdout.txt').read_text().strip().split()
    assert ans[:4]==['ACCEPT',ident,str(length),h],ans[:4]
    result=dict(name=name,part=i,length=length,sha256=h,compressed_sha256=compressed,wire_bytes=frame.stat().st_size,wire_sha256=wire,
      pc_free_before=d0,pc_free_after=check_d(),remote_free_before=int(ans[4]),remote_free_after=int(ans[5]),down=down,up=up)
    save(ticket,result)
    log('CHUNK_OK',ident,length,h,down['n'],up['n'],'seconds',round(down['seconds'],3),round(up['seconds'],3),'free',d0,result['pc_free_after'])
    return data
def main():
    select=sys.argv[1]
    for name,size,digest in entries(spec):
        if select=='sample' and name not in ['ndpnet_20261008.manifest.json','ndpnet_20261006.bin']:continue
        if select not in ('sample','all') and select not in name:continue
        if (r/(name+'.cleaned')).is_file():continue
        hasher=hashlib.sha256()
        log('BEGIN',name,size,'D',check_d(),'C',shutil.disk_usage('C:/').free)
        for i in range((size+B-1)//B):
            data=part(name,i,size)
            hasher.update(data)
            if select=='sample' and size>B:
                rec=json.loads((r/(name+'.0.json')).read_bytes())
                tot=sum(x[1] for x in entries(spec))
                print('SAMPLE_RATES_Bps',B/rec['down']['seconds'],B/rec['up']['seconds'],'TOTAL_BYTES',tot,'projected_serial_seconds',tot*(rec['up']['seconds']+rec['down']['seconds'])/B,flush=True)
                return
        c.check(hasher.hexdigest()==digest,'PC_HASH_STOP')
        save(r/(name+'.verified.json'),dict(name=name,bytes=size,sha256=digest))
        log('PC_FILE_PASS',name,digest)
if __name__=='__main__':main()
