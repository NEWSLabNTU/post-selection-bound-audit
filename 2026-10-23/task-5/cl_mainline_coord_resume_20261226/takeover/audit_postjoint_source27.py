"""Audit the declared paths and the text of producers/consumers, without imports or any study input."""
from pathlib import Path
import hashlib,json,sys
def chk(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
def sha(b):return hashlib.sha256(b).hexdigest()
chk('program_pre',sha(Path(__file__).read_bytes()),sys.argv[1])
p={"C401":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py","94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24"],"C402":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\features.py","3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a"],"C403":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\cache_build.py","35bc4026e9151c855b86a97bd49a84f49e3b451970db47a9d303ece1b99c3f77"],"C404":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\native.py","93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d"],"C405":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\analysis_core.py","5028de3591189d8d30650ae8c21b05dcdca765c7ecb433ebab6e15df200b8f35"],"C406":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\cl243_core.py","ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6"],"C407":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\independent.py","df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9"],"C408":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\features_v1.py","ab19a4a2452f44ae01894b53b8e0ca7aaf5820a5913651553ab1115395ee86e3"],"C17":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],"C18":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],"C19":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"C116":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\joint41.py","0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92"],"C336":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],"C342":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_extra42.py","9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0"],"C92":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"]}
r=Path(p['C92'][0]).read_bytes()
chk('release',sha(r),p['C92'][1])
ref=json.loads(r)['code']
src={}
for k,(f,h) in p.items():
    if k=='C92':continue
    name=f.split('\\code\\',1)[1].replace('\\','/')
    chk('r4 '+name,ref[name],h)
    b=Path(f).read_bytes()
    chk('local '+name,sha(b),h)
    src[k]=b.decode('utf-8-sig').splitlines()
def contains(k,i,s):
    line=src[k][i-1]
    print(k,i,line)
    chk(k+' line '+str(i),s in line,True)
for k,i,s in [
 ('C401',150,"('input', 'selection', 'stage')"),('C401',178,'self.index = sha(wire('),
 ('C401',188,"self.files.get(root / item['file'], item['sha256'])"),
 ('C401',189,"z['s0_obj_trajs'], z['s0_obj_trajs_mask']"),
 ('C401',190,'np.float32, (32, 21, 39)'),('C401',284,'float(a[0, 20, 35]), float(a[0, 20, 36])'),
 ('C403',2,'CUR=20'),('C403',5,'dtype=np.float64'),('C403',6,'np.hypot(t[CUR, 35], t[CUR, 36])'),
 ('C402',33,'last2_velocity'),('C402',35,'ego_speed_t0_mps'),('C402',36,'l_w / 100.0, v0'),('C402',38,'(ego, counts)'),
 ('C404',74,'common,ctx=lib.features.history_columns'),('C404',75,'v=common[4]'),('C404',88,'v=v'),
 ('C404',129,'scenario_fold(k)'),('C402',24,'womd-fold-v1|'),('C402',25,'% 5'),
 ('C404',134,'speed=np.array([r.v for r in rows])'),('C404',135,'v0=speed,fold=folds,L=L,repl=L>=1'),
 ('C404',144,'lib.c298.score_ext('),('C336',161,'~np.isin(fold, sorted(K))'),('C336',162,'repl & allowed[K]'),
 ('C336',166,'AC.correction_tables(dev, E, keys, elig'),('C336',173,'tables[frozenset({int(fold[k])})]'),
 ('C405',54,'dev.v0, dev.day, dev.rec, mask, "P10"'),('C406',12,'k / 10.0 for k in range(1, 10)'),
 ('C406',21,'np.quantile('),('C406',26,"side='right'"),('C406',54,'np.asarray(v0)[eligible]'),
 ('C407',36,'repl & ~np.isin(f,list(K))'),('C407',38,'np.quantile(v[keep]'),('C407',39,"side='right'"),
 ('C18',433,'history_columns(m.history,k+len(m.outs),len(m.outs))[0][4]'),
 ('C18',188,'main=g.duals[0],second=g.duals[1]'),('C18',199,'{k:t[k] for k in t}'),('C18',214,'replaceable=can'),
 ('C17',458,"s[1]['baseline'], s[1]['N6|F0'], s[1]['S|F0']"),
 ('C17',459,"('W1', one - b), ('W4', n6 - b), ('W2', one - n6)"),
 ('C19',110,'np.random.PCG64(20261115)'),('C19',111,'(20000, n), np.int16'),('C19',113,'size=(100, n)'),
 ('C116',46,'acceptance=p.returncode'),('C116',48,'out=p.stdout.decode'),('C116',51,'p.returncode in (0, 2, 3)'),
 ('C342',273,'return 1 if bad else 3 if away else 2 if held else 0')
]:contains(k,i,s)
chk('program_post',sha(Path(__file__).read_bytes()),sys.argv[1])
print('CODE PATHS ONLY; no private files, station or imports of bound software.')
