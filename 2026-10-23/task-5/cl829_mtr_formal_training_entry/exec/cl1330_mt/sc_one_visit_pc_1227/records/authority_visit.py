from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
refs={"1225":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\records\\receipt_restore241.txt","0940bfa6c43a00576d6f33de71f32591e3a603ecc77ad0b141a8812ed8c9b3fe"],"1509":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\receive_after_timeout.py","e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89"],"1510":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\request_held.sh","72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3"],"1511":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\seed41.py","19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76"],"1513":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"]}
def raw(k):
    p,h=refs[str(k)]
    b=(root/p).read_bytes()
    ck(p,sha(b),h)
    return b
v=json.loads(raw(1513))
for k in ('attempt','mode','kind','seeds','uid','host','run','root','spare_root','interpreter','code_root','status','counts'):
    say('observed',k,str(v[k])[:400])
for k in ('order_control','disclosures','science','conditions'):
    say('admin',k,str(list(v[k]) if type(v[k])==dict else type(v[k]))[:500])
    if isinstance(v[k],dict):
        for name,z in v[k].items():
            if re.search('index|order|sha|tolerance|thread|cpu|resource|budget|roster|quota|memory|limit',name):say('field',name,str(z)[:320])
say('tolerances',v['science']['tolerance'])
t=raw(1510).decode('utf8')
for k in ('disclosures','order_control'):
    ck('control '+k,sha(json.dumps(v[k],sort_keys=True,separators=(',',':'),allow_nan=False).encode()),re.search("'"+k+"':'([0-9a-f]{64})'",t)[1])
ck('release',refs['1513'][1],re.search("RELEASE = '([a-f0-9]{64})'",t)[1])
p=raw(1225).decode('utf8')
for i in (1509,1514,1510):
    raw(i)
    ck('accepted port '+str(i),refs[str(i)][1] in p,True)
for l in p.splitlines():
    if l.startswith('file '):say(l)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
