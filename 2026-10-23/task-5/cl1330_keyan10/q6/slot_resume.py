"""Research10. One manual handoff from the p07 operator and original custodian.
Compute the two remaining growth allowances from authenticated administrative
records. No SSH, label access, signing or desktop registration in this file.
"""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import os,hashlib,json,re,sys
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
def handoff(mno,msha,hno,hsha,ino,isha):
    g=json.loads(read('cl1330_keyan10/q6/station/admission.json','cb22e2ba506ae8c84bfa11e245f555595b95ff6265a43f02855f46154f66c1fa'))
    install,_=evidence(ino,isha)
    branch=g['schedule']['branch']
    me,m=evidence(mno,msha)
    he,h=evidence(hno,hsha)
    require(int(ino)<int(mno)<int(hno) and branch=='A')
    require(h.startswith('Q6_ADMIN_ONLY '))
    x=json.loads(h[len('Q6_ADMIN_ONLY '):])
    require(x['boot']=='a11acd87-d3ec-4314-b818-3d5377592b66' and all(x['absent'].values()))
    require(x['uid']==1000090 and x['scope']=='Q6-CL1330-a01/observation-only')
    require(set(x['absent'])==set('formal root server_log formal_launch retention_name continuation new_peer'.split()))
    require(x['original_matches']==dict(label_ac=True,release=True,start_line=True,peer=True))
    newpin='f733e07592ee67468875930029d99b22e26285783261f61a211d88887d2cabb0'
    require(x['resume_pins_sha']==newpin and ('previous 4/4 new 10/10 link ok, no claim '+newpin) in _)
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
    require((S/'Q6-CL1330-a01').is_dir() and not os.path.lexists(S/'Q6-CL1330-a01-resume'))
    read('cl999_heldout_protected_build_prep/access_log_ho7b/HO7B_LABEL_ACCESS_LOG.md','fdb8c1fa146602b9df04e8a63c3ae5b8dc5d39198ad527721a36b84835014e91')
    read('cl1330_keyan10/q6/station/external.sqlite','70252215ceead45fbe486218ae774ed75916938b2e42e4ac838d6a5477e42d45')
    require(g.pop('unspent') is True and g.pop('pending')==[] and g['sole'] is True and g['slot']=='Q6' and g['accepted'] is None and x['boot']==g['boot_id'])
    g.update(approval_sha='88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298',
             old_peer_sha='03cbde44c318a0585ececc36309e58900d27bd6399eba1bc8949a6c9087cd436',
             prior_order='b4f01640b1f0df690fb9bc8aff05b981208b48b7d67bade0a51c845556679c11',
             state='signed_only')
    review=['cl1005_multi_object_autobot_dev/heldout_port/cl1330_q6/records/review_resume.tsv','8a2be9082c955d106733d1c38ce8db984d2aeb9d20423370ccd9ee2a87f59200']
    read(*review)
    desktop=g['desktop']
    for key,h in (install,g['evidence']['review']):desktop[key]=h
    desktop.update({
       'cl1330_keyan10/q6/dispatch_resume_pc.py':'7821b21d670c5fb750178e40b7c0930b758d032ceb3a6f3e9510eca1cfa8ddb1',
       'cl1330_keyan10/q6/verify_resume30.py':'2683cfdb27d02dc723e75bb7909b8dcb7144277eeed393a47e64caf07c0d3bc9',
       'cl1330_keyan10/q6/resume_exchange.py':'f88cb2c015dc0aac982c895c8542a7b5a1af357876ae70d11413ddcb4c623303',
       'cl1330_hp_origin/site30/resume10189/dispatch_resume30.py':'81b8916dba3df2b9d6d38c95afb1aab7ba26448738294ac29a618fc86a439c10',
       'cl1330_hp_origin/site30/resume10189/station_resume30.py':'e81a0e28cc5cae298adaa83596077e551e39214f60a0a2650a4f30159bf641dc',
       'cl1330_keyan10/q6/OWNER_RESUME_10189.md':g['approval_sha'],
       'cl1330_keyan10/q6/RESUME_10189.md':'ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7',
       'cl131_post_seed2_tools/phase_b/ssh_log/10191_10.4.42.241/stdout.txt':'c21351bb2866af28eac8038ae2974e95ce056737277127e922d7211fca06d31d'})
    for key,h in desktop.items():read(key,h)
    g['evidence'].update(site=he,slot=me,review=review)
    # The original signed deadline and branch remain binding. Only refresh the resource check.
    until=min(datetime.fromisoformat(g['schedule']['valid_until']),datetime.now(timezone(timedelta(hours=8)))+timedelta(hours=4))
    require(until>datetime.now(timezone.utc))
    g['schedule'].update(valid_until=until.isoformat(timespec='seconds'),review_sha=review[1],
         ram_bytes=required,gpu_mib=device,effective_home=home,effective_evo=evo)
    raw=json.dumps(g,sort_keys=True,allow_nan=False,ensure_ascii=False,separators=(',',':')).encode()
    with (S/'resume_admission.json').open('xb') as f:
        require(f.write(raw)==len(raw))
        f.flush()
        os.fsync(f.fileno())
    print('Q6 handoff',hashlib.sha256(raw).hexdigest(),required,device,net)
if __name__=='__main__':
    handoff(*sys.argv[1:])
