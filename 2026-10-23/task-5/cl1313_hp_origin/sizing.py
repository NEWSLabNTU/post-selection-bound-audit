"""Local source arithmetic. No model import, checkpoint, actual plan, job or device."""
import hashlib,json,re,sys,zipfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
tools=root/'cl131_post_seed2_tools'
u=tools/'tests/fixtures/unitraj_root'
def need(x):
    if not x: raise ValueError('unexpected reference')
def sha(b):return hashlib.sha256(b).hexdigest()
def pinned(path,h):
    b=path.read_bytes()
    need(sha(b)==h)
    return b
def config(text,key):
    line,=re.findall('^'+key+r':\s*(\d+)\b',text,re.M)
    return int(line)
def snapshot(n):
    loc=tools/'phase_b/ssh_log'/f'{n}_10.4.42.241'
    meta=json.loads((loc/'meta.json').read_bytes())
    need(meta['n']==n and meta['rc']==0 and meta['host']=='10.4.42.241')
    with (loc/'stdout.txt').open('rb') as f:
        if n==9635:
            lines=[f.readline().decode().rstrip() for _ in range(16)]
        else:
            raw=f.read()
            need(sha(raw)==meta['stdout_sha256'])
            lines=raw.decode().splitlines()
    mem,=[int(l.split()[-1]) for l in lines if l.startswith('Mem:')]
    need(all(int(x)==0 for l in lines if l.startswith('Swap:') for x in l.split()[1:]))
    gpu,=[s for s in lines if 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f' in s]
    free=int(re.search(r'(\d+) MiB',gpu)[1])*2**20
    print(n,lines[0],'available',mem,'free_GPU_bytes',free,'utilization',gpu.split(',')[-1].strip())
    if n==9615:
        need(sum('ESRCH' in s for s in lines)==4)
        need(sum('memory.max max' in s for s in lines)==3)
        print('old shell: three visible max values, four quota ESRCH results, NO quota amount')
    else:
        home=[int(s.split()[3]) for s in lines if s.endswith(' /home')]
        need(len(home)==2)
        print('home filesystem bytes and inodes available',*home,'not personal quota')
        print('compute PID count in snapshot',sum(bool(re.match(r'^\d+, \d+ MiB$',l)) for l in lines))
    return mem

def main():
    print('Source arithmetic. CPython',sys.version.split()[0],'B except stated units. No admission.')
    pins=pinned(root/'cl1312_keyan10/hp/pins.tsv','9eeb971c100f422f6cbb212e87e94eb395203db1ec9581a426610599c36347b8')
    for row in pins.decode('utf-8-sig').splitlines():
        h,k=row.split('\t')
        pinned(root/k.replace('\\','/'),h)
    need(len(pins.splitlines())==11)
    bound=json.loads(pinned(tools/'phase_b/bound_seed2.json','f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6'))
    def read(rel):
        k='unitraj/'+rel
        return pinned(u/k,bound[k]).decode()
    model=read('models/autobot/autobot.py')
    base=read('models/base_model/base_model.py')
    conf=read('configs/config.yaml')+'\n'+read('configs/method/autobot.yaml')
    need('k_attr=2, map_attr=2' in model and 'max_len=self.past' in model)
    need('eval_nuscenes: False' in conf and 'self.init_nuscenes()' in base)
    print('11 CL1312 pins and 4 source/config copies match')
    d,f,e,l,t,c,h,p,r,j,g=[config(conf,k) for k in (
        'hidden_size','tx_hidden_size','num_encoder_layers','num_decoder_layers',
        'future_len','num_modes','tx_num_heads','past_len','max_num_roads',
        'max_points_per_lane','max_num_agents')]
    need((d,f,e,l,t,c,h,p,r,j,g)==(128,384,2,2,60,6,16,21,256,20,15))
    # Dense weights and biases, default affine layer norm and attention projections.
    dense=lambda x,y:(x+1)*y
    norm=2*d
    att=4*dense(d,d)
    ff=dense(d,f)+dense(f,d)
    part=dict(agent=dense(2,d),enc=2*e*(att+ff+2*norm),
          pts=dense(2,d)+att+2*norm+2*dense(d,d),map_att=att,
          Q=t*c*d,decoder=l*(2*att+ff+3*norm),position=p*d,
          outputs=2*dense(d,d)+dense(d,5),modes=c*d+2*att+dense(d,1))
    total=sum(part.values())
    # Independent regrouping by primitive. Attention: four enc, four dec,
    # point, query-map and two probability blocks. FF and norms across layers.
    cross=(12*4+4)*dense(d,d)+6*ff+16*norm+2*dense(2,d)+dense(d,5)+dense(d,1)+d*(c*(t+1)+p)
    need(total==cross)
    print('parameter elements',part,'sum',total,'fixed PE',p*d)
    print('fp32 parameter bytes one copy',4*total,'two copies',8*total)
    b=128
    feed=b*3*((g+1)*p+r*j)*4
    output=b*c*(t*5+1)*4
    q=b*c*t*r*h
    print('configured fp32 assembled feed',feed,'outputs',output,'sum',feed+output)
    print('one dense cross-attention score array elements',q,'fp32 bytes',q*4)
    print('map points embedding',b*r*j*d*4,'repeated map',b*r*c*d*4,
          'one full map K+V projection',2*b*r*c*d*4)
    print('These shapes do not bound backend workspace, reserved blocks or context.')
    archive=root/'cl1312_hp_origin/code_only.zip'
    with zipfile.ZipFile(archive) as z:
        m=json.loads(z.read('files.json'))
        need(len(m)==51 and all(sha(z.read(k))==v for k,v in m.items()))
        sem=z.read('cl131/semantics.py')
        need(b'for o in range(1, nv)' in sem and b'for i in range(len(cand_ids))' in sem)
        files=z.namelist()
        dirs={p for k in files for p in Path(k).parents}
        print('staged regular files incl admission',len(files)+1,'dirs incl code root',len(dirs))
        print('code bytes plus 1MiB admission maximum, excluding blocks and directories',sum(i.file_size for i in z.infolist())+1048576)
    # An active menu has 1+14+14*L actions (L >= 1), an inactive one at least one.
    W,A,N=4817,4081,3139908
    alone=N-29*(A-1)-(W-A)
    biggest=15+14*((alone-15)//14)
    two=N-29*(A-2)-(W-A)
    need(biggest<=alone<biggest+14 and biggest%14==1)
    # 8-byte row index, 240-byte f32 gather, 480-byte f64 conversion,
    # previous float64 Y. Use relaxed two-window constraint even for first call.
    partial=3*((6*W+A)*60*8+A*36*8+728*biggest+480*(two-biggest))
    print('single and two-window action ceilings',biggest,two)
    print('selected CPU arrays across three, scenario',partial,'prior',6908580576)
    print('ledger numeric row bytes',1+2+4+2+6*60*5*4+6*4,
          'single trajectory member loose ceiling',biggest*7200)
    cap=pinned(root/'cl1304_keyan10_execution/auto/CAPACITY.tsv',
               '83e2520ba7b24fb786529774ac56112d8de22da1918e3b630188f21c2dba67e5')
    disk=int(cap.splitlines()[2].split(b'\t')[1])
    # All remaining rows need 7233 numeric bytes and two quoted hex
    # strings in arrays. Each array has brackets and n-1 commas.
    raw=disk-(3*N-biggest)*(7233+2*67)
    stress=raw+biggest*7200
    print('conditional max raw shard',raw,'plus decoded trajectory temporary',stress)
    print('Excludes ZIP, BytesIO duplication, metadata expansion and all other terms.')
    for n in (9615,9635):
        avail=snapshot(n)
        room=avail-74832956439
        print('after base',room,'after prior scenario',room-6908580576,
              'after refined scenario',room-partial,'max remaining under strict >',room-partial-1)
        print('after base and separate shard stress case',room-stress,
              'after charging both under additive rule',room-stress-partial)
    print('HOLD. Partial sizes only, unknown costs are not zero.')
if __name__=='__main__':main()
