"""CL1281. Reconcile the plan, headers, exercise and public status records. PC only."""
from pathlib import Path
import csv,hashlib,re,json
from datetime import datetime,timedelta
root=Path(__file__).resolve().parent
src=[[6,"cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\records\\READ_FINAL_S07_241.txt","db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967"],[7,"cl131_post_seed2_tools\\phase_b\\ssh_log\\9426_10.4.42.241\\stdout.txt","a697bfdd858505af8b20344bad075e69089a6aea425ff7239c31c21a063e2a6a"],[11,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\launch\\blindfit_launch.sh","6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35"],[12,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1229b_offline\\production.manifest.sha256","1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8"],[13,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1258_place\\20261006.json","a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f"],[14,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1258_place\\20261007.json","6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b"],[15,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1258_place\\20261008.json","4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21"],[16,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1273_full\\20261006.json","6216c52857c0258b453b9a31ddc0f5b11136aa6c45433af47686d547a329d7de"],[17,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1273_full\\20261007.json","ddb4d83b54cb90797c8898a33f90e4294da8264c6f01541abf3c7e20ca09340e"],[18,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1273_full\\20261008.json","0c73d1b06b34d3db0ffa4dcab04879830085632f02c52c2eb7736164633f8e71"],[21,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1273_full\\PREFLIGHT_241.json","42094117b4532f3b7dfa9ed9c16adec1d13aaaeececb5c88a19e3be40fa160ec"],[22,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1273_full\\OUTCOMES_241.json","6e40ad4464f4805d63f3820f6c8a023cdc9ef385e80d5e25977ec2c0b650f5f1"],[30,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\host142r2\\forward142.py","88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b"],[31,"cl471_wayformer_training\\cl787_stage_a\\wfledger\\adapter.py","21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a"],[33,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\host142r2\\inventory.review.json","27c19cd9613da37cc873073dc7bbb5524ddf3a771ff4e71c0766a9a83943039a"],[34,"cl471_wayformer_training\\remote\\ssh142_log\\2867_10.2.15.142\\stdout.txt","6fcad21c2cf7f8d5f570680bb4edaf5fa2df11242e7d737990e12316ea7c06a2"],[40,"cl131_post_seed2_tools\\phase_b\\ssh_log\\9424_10.4.42.241\\stdout.txt","953968e647e6504ecb3f2cf745fcd229aa43fe2aff873e0153d46b195d559dad"],[42,"cl131_post_seed2_tools\\phase_b\\ssh_log\\9430_10.4.42.241\\stdout.txt","53a3e50f01525b9a7a0f911bdeaa36d3acc32fe553244282f018b7527205f734"],[46,"cl788_wayformer_ledger_stage_b\\records\\s20261006_formal_first_readback\\formal_header.json","147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b"],[47,"cl788_wayformer_ledger_stage_b\\records\\S07_PACKING_INVESTIGATION_20261206_01_EXTRACT.json","bfe2cbb07b8408f98aa153b1232a483d13dcfcc2b87192c01044b7b165b72489"],[48,"cl788_wayformer_ledger_stage_b\\records\\S08_PACKING_INVESTIGATION_20261206_01.json","dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb"],[49,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1258_place\\sign.json","e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c"],[50,"wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1273_full\\preflight_r2.json","8f4ab2afbc7c1f1fe1a0b33ffbbf24f8f56acf1f4b852161fc68672a62655f42"],[51,"cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\code\\p7g\\noise_wf.py","65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01"]]
raw={}
for i,p,h in src:
    s=(root.parent/p).read_bytes()
    if hashlib.sha256(s).hexdigest()!=h: raise ValueError(p)
    raw[i]=s.decode('utf-8-sig')
def j(i):return json.loads(raw[i])
def lines(i):return raw[i].splitlines()
def emit(name,rows):
    with (root/name).open('x',encoding='utf8',newline='') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
pre=j(21)
prod=j(49)
rep=j(50)
assert rep['python']==prod['python'] and [[name,version,record] for name,version,folder,record,metadata in rep['packages']]==prod['packages'] and len(prod['packages'])==166
assert pre['manifest']==hashlib.sha256(raw[12].encode()).hexdigest()
assert pre['total']==pre['matched']==420 and not pre['production_authorized']
byfile={ln.split()[1]:ln.split()[0] for ln in lines(12)}
assert len(byfile)==43
assert 'CUDA_VISIBLE_DEVICES= ' in lines(11)[5]
head07=j(47)['headers_and_completes'][0]['headers']['formal']
h8=j(48)['scope_and_headers']
assert h8['batch_size']['formal']==128
headers=[j(46),head07,dict(model=h8['header_identity']['model'],batch_size=h8['batch_size']['formal'])]
grid=[['role','system','host','slot','python','torch','numpy','precision','placement','status','source_ids_and_lines']]
for i,(hdr,case) in enumerate(zip(headers,j(22)['cases'])):
    r,s=j(13+i),j(16+i)
    for f in ('code','runtime','expected_fold_counts','inputs','system','max_runtime_s'):
        assert r[f]==s[f],f
    assert r['code']==byfile and r['mode']=='real' and s['mode']=='standin'
    assert r['inputs']['ledger_model']==hdr['model'] and r['inputs']['ledger_batch_size']==hdr['batch_size']==128
    assert str(s['system'])==str(case['system']) and not case['external_exit']['rc']
    assert case['fold_counts']==s['expected_fold_counts'] and sum(v[2] for v in case['fold_counts'])==2915
    assert case['binding_sha256']==hashlib.sha256(raw[16+i].encode()).hexdigest()
    md=hdr['model']
    src_h=['C46:1','C47:470-488','C48:418-443'][i]
    grid.append(['dev_forward',r['system'],142,'GPU0 A100 MIG 7g.40gb','unconfirmed',md['torch'],'unconfirmed',md['precision'],'window F128 actual tail','header, not current driver',src_h+' C26:53 C'+str(13+i)+':1'])
    a=s['runtime']
    assert a['device']=='cpu' and not a['cuda_visible_devices']
    for label,stat,rid in [('dev_standin',case['case']+' %.3fs'%case['external_exit']['wall_s'],16+i),('dev_blind_fit','unsigned launch',13+i)]:
        grid.append([label,r['system'],pre['host'],'CPU only',prod['python'][1].split()[0],a['torch'],a['numpy'],'worker converts trajectories to float64 at L161, no GPU inference',str(a['threads'])+' threads, input ledger F128',stat,'C'+str(rid)+':1 C11:6 C21-22 C23:147-161,232-276 C49-50:1'])
assert j(33)['state']=='UNBOUND'
assert 'highest' in lines(31)[18]
device=lines(34)[2].split(', ')
assert device[2] in raw[30] and device[-1] in raw[30]
grid.append(['heldout_forward','06/07/08',142,'GPU1 '+device[1]+' '+device[2]+' driver '+device[-1],lines(34)[18].split()[1],lines(34)[165].split()[1],lines(34)[90].split()[1],re.search("precision='([^']+)'",raw[30])[1],'one process per seed, F128 actual tail, different action slots possible','UNBOUND, no heldout rehearsal','C26:54-57 C30:5,30-59 C31:17-22 C33:2 C34:3,19,91,166'])
s07={int(r[0]):(r[1],int(r[2]),float(r[3])) for r in re.findall(r'^SEG (\d+) s07_(\S+) .*? rows (\d+) .*? wall ([.\d]+)',raw[6],flags=re.M)}
s08=[json.loads(line.split(' ',1)[1]) for line in lines(7) if line.startswith('waiter_s08_later ')]
ends={x['n']:x for x in s08 if x['kind']=='segment_end'}
starts={x['n']:x for x in s08 if x['kind']=='segment_start'}
assert all(x['rc']==0 and x['sealed'] for x in ends.values())
assert set(ends)==set(range(4)) and set(starts)==set(range(5))
ts=datetime.fromisoformat
gap=sum((ts(starts[i+1]['time'])-ts(ends[i]['time'])).total_seconds() for i in ends)/len(ends)
rows=[['order','segment','rows_per_07','seconds_07','08_type','start_taipei','end_taipei','kind','source']]
t0=t1=ts(starts[4]['time'])
for i in range(4,11):
    role,n,w=s07[i]
    j0=3 if role.startswith('N2') else 2 if role.startswith('N1b') else 1
    v=ends[j0]['wall_seconds']
    rows.append([i+1,role,n,w,v,t1.isoformat(timespec='seconds'),(t1+timedelta(seconds=v)).isoformat(timespec='seconds'),'estimate by 08 same type, plus mean transition gap after each','C06:'+str(7+2*i)+' C07:14-22 C51:236'])
    t1+=timedelta(seconds=v+gap)
    t0+=timedelta(seconds=w+gap)
print('estimates 07 vs 08',t0-timedelta(seconds=gap),t1-timedelta(seconds=gap),'gap',gap)
cell=next(x for x in lines(42) if x.startswith('CELL '))
utc,sec=re.search(r'"utc": "([^"]+)", "seconds": ([\d.]+)',cell).groups()
n,m=map(int,re.search(r'"actions": (\d+), "of": (\d+)',cell).groups())
eta=ts(utc).astimezone(t0.tzinfo)+timedelta(seconds=float(sec)*(m-n)/n)
print('first window GPU0',n,m,sec,eta,'remaining if unsigned',ts('2026-12-17T18:00:00+08:00')-eta)
emit('ENV_7B_CL1281.tsv',grid)
emit('GPU1_CL1281.tsv',rows)
