"""Research10. One manual handoff from the p07 operator and original custodian.
Compute the two remaining growth allowances from authenticated administrative
records. No SSH, label access, signing or desktop registration in this file.
"""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import os,hashlib,json,secrets,re,sys
D=Path(__file__).resolve().parent
T=D.parents[1]
S=D/'station'
G=1<<30
def require(b):
    if not b:raise ValueError('no order')
def read(rel,h):
    p=T/rel
    require(p.resolve(strict=True)==p)
    b=p.read_bytes()
    require(hashlib.sha256(b).hexdigest()==h)
    return b
def evidence(n,h):
    require(n.isdigit())
    prefix='cl131_post_seed2_tools/phase_b/ssh_log/'+n+'_10.4.42.241/'
    name=prefix+'stdout.txt'
    value=read(name,h)
    meta=json.loads((T/prefix/'meta.json').read_bytes())
    require(meta['rc']==0 and not (T/prefix/'stderr.txt').stat().st_size)
    return [name,h],value.decode()
def handoff(mno,msha,hno,hsha,branch):
    g=json.loads(read('cl1330_keyan10/q6/desk_material_r2.json','af65e85ec813406d4290d9ed554014c04305adcd519c8adc8da253d05a9d9361'))
    me,m=evidence(mno,msha)
    he,h=evidence(hno,hsha)
    require(int(mno)<int(hno) and branch=='A')
    require(h.startswith('Q6_ADMIN_ONLY '))
    x=json.loads(h[len('Q6_ADMIN_ONLY '):])
    require(x['boot']=='a11acd87-d3ec-4314-b818-3d5377592b66' and all(x['absent'].values()))
    require(x['uid']==1000090 and x['scope']=='Q6-CL1330-a01/observation-only')
    state=json.loads(m.splitlines()[1])
    require(state==dict(stage='p07',started=True,hold=False,state='PENDING'))
    require('start ca404e3f6046437fc4740c36d982b04ac3d473b641780135da0adb208afd8e4c boot '+x['boot'] in m)
    used,=re.findall(r'^p07_pane 183909 worker 261389 tick 32998822 used_mib (\d+)$',m,re.M)
    credited,=re.findall(r'^credited_once (\d+) bank_only 29059829232$',m,re.M)
    budget,=re.findall(r'^epoch [0-9.]+ ram (\d+) k6 (\d+) after8 (-?\d+) current_only (-?\d+)$',m,re.M)
    r,k,post,net=map(int,budget)
    credited=int(credited)
    require(0<=credited<=8*G and 29059829232<=k<=29059829232+32*G)
    require(post==r+k-102*G and net==post+credited and 0<int(used)<=4096)
    required=max(24*G,14*G+(94*G-k)+(8*G-credited))
    device=10240+(4096-int(used))
    require(min(r,x['before_commitments_bytes'])>=required and x['gpu0']['free_mib']>=device)
    # Preserve the K6 and MTR disk commitments on home. No second subtraction.
    home=min(x['home']['bavail_bytes']-3*G,8*G)
    evo=min(x['evo']['bavail_bytes'],70000000000)
    require(home>=G and evo>=70000000000)
    require(not (S/'Q6-CL1330-a01').exists())
    read('cl999_heldout_protected_build_prep/access_log_ho7b/HO7B_LABEL_ACCESS_LOG.md','1364f4d204e2f04d1effc3162169c31eaad543b74c79cf8b09a8410414b2099e')
    read('cl1330_keyan10/q6/station/external.sqlite','67d10deac2f4d5fb1f468329769f46828928b03f44153f17a88c9e64bebcae14')
    g['desktop']['cl1330_keyan10/q6/SCHEDULE_241_r2.md']='0e22e02d41256eb334273a2c487951a1a8c97cbfd56eeb1a89d272215104bd7b'
    g['evidence'].update(site=he,slot=me)
    g.update(g.pop('options')[branch])
    g.update(boot_id=x['boot'],run=secrets.token_hex(32),identity=secrets.token_hex(32),accepted=None,
             sole=True,unspent=True,pending=[],slot='Q6',clock_tolerance_s=30)
    until=datetime.now(timezone(timedelta(hours=8)))+timedelta(hours=4)
    g['schedule']=dict(branch=branch,mount_sha=g['evidence']['mounts'][1],review_sha=g['evidence']['review'][1],
         valid_until=until.isoformat(timespec='seconds'),ram_bytes=required,gpu_mib=device,evo_bytes=70000000000,
         home_bytes=G,cpu_min=4,effective_home=home,effective_evo=evo)
    raw=json.dumps(g,sort_keys=True,allow_nan=False,ensure_ascii=False,separators=(',',':')).encode()
    with (S/'admission.json').open('xb') as f:
        require(f.write(raw)==len(raw))
        f.flush()
        os.fsync(f.fileno())
    print('Q6 handoff',hashlib.sha256(raw).hexdigest(),required,device,net)
if __name__=='__main__':
    handoff(*sys.argv[1:])
