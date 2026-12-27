import base64,hashlib,json,re,zlib,sys
from pathlib import Path
H=Path(__file__).resolve().parent
T=H.parents[3]
W=T/'cl471_wayformer_training'
D=next((T/'cl1120_dispatch_wf_census_rosters_142_and_autobot_export').glob('DISPATCH*.md'))
sha=lambda b:hashlib.sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'expected',b,'observed',a,flush=True)
    if a!=b: raise ValueError(k)
def read(host):
    eq('dispatch',sha(D.read_bytes()),'b4692d7d7fe0002292f0bb9ae9c5ce32bf091e61db524294faee8a2c7defa97c')
    log,ip=(W/'remote/ssh142_log/2829_10.2.15.142','10.2.15.142') if host==142 else (T/'cl131_post_seed2_tools/phase_b/ssh_log/7366_10.4.42.241','10.4.42.241')
    m=json.loads((log/'meta.json').read_bytes())
    print(log,m['start'],m['end'])
    eq('host,rc',(m['host'],m['rc']),(ip,0))
    eq('request',m['request_sha256'],sha((H/f'read{host}.sh').read_bytes()))
    eq('stderr',m['stderr_sha256'],sha(b''))
    b=(log/'stdout.txt').read_bytes()
    eq('stdout',sha(b),m['stdout_sha256'])
    it=iter(b.splitlines())
    for line in it:
        if line.startswith(b'nice '):break
    eq('priority',line,b'nice 19')
    paths=re.findall(r'^READ\s+\| '+str(host)+r'\s+\| (.+)$',D.read_text(encoding='utf8'),re.M)
    if host==241: paths=[paths[0]+'/INDEX.json']
    eq('files',len(paths),11 if host==142 else 1)
    buf=[]
    for path in paths:
        tag,p,n,d=next(it).decode().split()
        eq('read',tag+' '+p,'READ '+path)
        label,encoded=next(it).split()
        data=zlib.decompress(base64.b64decode(encoded,validate=True))
        eq('bytes',(label,len(data),sha(data)),(b'BLOB',int(n),d))
        buf.append(data)
    eq('remaining',list(it),[b'END'])
    return paths,buf
def dev():
    _,(data,)=read(241)
    eq('INDEX',sha(data),'7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')
    rows=json.loads(data)['windows']
    print('key fields and example',rows[0]['key'])
    eq('rows',len(rows),2915)
    keys=[]
    for row in rows:
        k=row['key']
        if sorted(k)!=['anchor_us','center_id','recording_id'] or type(k['anchor_us'])!=int or k['center_id']!='ego' or not re.fullmatch(r'[A-Za-z0-9_.-]+',k['recording_id']):raise ValueError(k)
        if sha(json.dumps(k,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())!=row['window_id']:raise ValueError('window id')
        keys.append('{recording_id}|{anchor_us}|{center_id}'.format(**k))
    eq('distinct verified ego keys',len(set(keys)),2915)
    write('wf_dev.txt',keys)
def write(name,keys):
    raw=''.join(k+'\n' for k in sorted(keys)).encode('ascii')
    with (H/name).open('xb') as f:f.write(raw)
    eq(name+' '+str(len(keys)),sha((H/name).read_bytes()),sha(raw))
if __name__=='__main__':
    if sys.argv[1]=='dev':dev()
    else:
        paths,buf=read(142)
        print(json.loads(buf[3]))
        for i in range(3):
            print(json.loads(buf[i])['fields']['entry_code_sha256']['value'])
            print(json.loads(buf[4+i].splitlines()[0]))
            print(json.loads(buf[4+i].splitlines()[-1]))
        print(json.loads(buf[7]))
        print('roots example',json.loads(buf[10])[0])
