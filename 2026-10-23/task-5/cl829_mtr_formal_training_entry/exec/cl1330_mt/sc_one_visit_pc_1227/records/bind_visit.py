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
refs={"19":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"21":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\mtr_parent29.py","d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4"],"335":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\dual.py","0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e"],"505":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"1252":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\joint.py","88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14"],"1423":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\first27.py","120435523ed9eee2d7087b3ffc4fc154968afc3a5e0573e4ad14f164a3ed0996"],"1509":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\receive_after_timeout.py","e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89"],"1510":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\request_held.sh","72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3"],"1513":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"1613":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\prelabel41.py","b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096"],"1614":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py","94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24"],"1615":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\parent41.py","95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1"],"13004":["cl1329_keyan11\\b2_1226\\b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],"13043":["cl1329_keyan11\\deep_1225\\deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"]}
def source(k):
    path,digest=refs[str(k)]
    b=(root/path).read_bytes()
    ck('input '+str(k),sha(b),digest)
    return b.decode('utf8')
def save(p,s):
    b=s.encode('utf8')
    with (home/p).open('xb') as g:g.write(b)
    ck('output '+p,sha((home/p).read_bytes()),sha(b))
    say('saved',p,len(b),sha(b))
import ast
def pieces(k,names):
    text=source(k)
    parts=[]
    for x in ast.parse(text).body:
        if isinstance(x,(ast.FunctionDef,ast.ClassDef)) and x.name in names:parts.append(ast.get_source_segment(text,x))
        elif isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id in names:parts.append(ast.get_source_segment(text,x))
    ck('selected '+str(k),len(parts),len(names))
    return '\n'.join(parts)+'\n'
old=source(1510).splitlines(True)
save('accepted_admin.py',''.join(old[4:154]))
r=source(1509).splitlines(True)
save('accepted_pc.py',''.join(r[5:36]+r[50:136]))
m='import numpy as np, math, json, csv, io, re\nfrom hashlib import sha256\nfrom types import SimpleNamespace\n'
def unit(name,text):return 'def unit_'+name+'():\n    env=globals().copy()\n    exec('+repr(text)+',env)\n    return SimpleNamespace(**{x:y for x,y in env.items() if not x.startswith("__")})\n'+name+'=unit_'+name+'()\n'
m+=unit('J',pieces(1252,['need','band']))
m+=unit('P',pieces(505,'Stop need digest pin array bit matrix_proof unique latest decode'.split()))
m+=unit('D',pieces(13043,['CHUNK_ROWS','draw_means','strict_band','ding']))
m+=pieces(19,['registered'])+pieces(21,['GRADED'])+pieces(335,['COLUMNS'])+'COLS=COLUMNS\n'
m+=pieces(13004,['TEN'])+pieces(1423,['check','read_w2','anchor'])
m+="SEEDS=(20261006,20261007,20261008)\nS,N,G='S|F0','N6|F0','CG|F0'\nFAMILY=(S,*TEN)\n"
save('pinned_math.py',m)
d=json.loads(source(1513))
for k in (1613,1614,1615):
    file,dig=refs[str(k)]
    ck('original signed '+str(k),d['code'][Path(file).name],dig)
ck('registration',d['science']['tolerance'][0],1e-7)
ck('candidate window count',d['counts'][0],5858)

ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
