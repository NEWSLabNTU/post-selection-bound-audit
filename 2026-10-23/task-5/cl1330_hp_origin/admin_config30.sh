set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
import os,socket,stat,json,hashlib
from pathlib import Path
assert socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
H=lambda x:hashlib.sha256(x).hexdigest()
C=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
W=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
p=W/'cfg/label_real.json'
assert p.resolve(strict=True)==p
with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
 z=os.fstat(f.fileno())
 assert stat.S_ISREG(z.st_mode)
 raw=f.read()
 assert os.fstat(f.fileno()).st_ctime_ns==z.st_ctime_ns and len(raw)==z.st_size
assert H(raw)=='fa681d7dba1b69933c48f9a70aaaa9f4ac1c6acc3bc445fed809f2ae611c0010'
t='''b7df171ee5ba30b20ae372800dcbf9fee99f945581de5747de3a11f04f1918ae	accounting_service.py
8e8a6d95ec6628b64cbe43208ca36df73db2d0fd0629aa14e3dc1536a148ef36	audit.py
4bd5962d8070742bd8bf9eb389ae7df68d7370163b019cf241fd49084a8abae4	cl1005_core.py
4ca5d1c7eaf546a3ec90278434cdf7e72abefc8433933c58dbcd69fa331c1037	config30.py
2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a	gain20.py
82f8cb19096717fdbd76fe0414805d331f4a299b47f7ab642d9015d584ca002f	history.py
3d58f6b58b725033baa2989f91cf5f6970fd6a254660a521fb5655407299025e	ho_child.py
a0a2efd1b9ef1f1a31e3d07184d21e2ebedfcfc22dfac55603ed355adceb0eaf	ho_common.py
cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0	ho_core.py
0920c457c75c7806b25477706c985f8e2c81f2d73cc6f9285b2c2cf44549b347	ho_evidence.py
2858a84b03aa127899aa8ee63365c0897e27a824e37fbc05a322e8e2bc76fb1f	ho_label.py
4e636438b52f54e2d13cbdb6b5f55745b5740126c45f73bb38092314f397a70f	ho_pool.py
a46e61aabe6c98016ba8e56c45d54c1030b5432a3fc37e25e006b4593358c125	ho_reader.py
f232d4f50de76c2130aa4a156f3de8299e08842e51a702c0e1a0cc2d9334b116	ho_sandbox.sh
d0c2929def2eca410e4cf0e45ab15a0e912e4f2d348095f8c236e6081da0d98d	ho_tables.json
af72b376c4f4ab27f036905df46f58f79ece92cd54a1a85c0e0c8d67a5aea2b5	isolation.py
421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425	join_labels.py
3c49943b607478cad5005702c1693d224decbd261d13c7c91ac198ff3652dc72	make_release.py
332bed13f0681dcc70e8f8a1bd99690e9a293ddb39a1adc5a738ac4b2d610f82	provider.py
c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9	q6.py
feab9ad2913ce5915a27b06993fb5bcd91fb299f12054dbbf458cb85db084477	scene.py
2d7c79cd5818a2c8ad66cea9441076a953888d9cba4ae6da18b196e92e317187	site_bootstrap.py
a86da964073681dc75e6563de6bc3005e7d0142af98f1087dc0f002b8caeba04	site_entry.py
a0d89c7e637c78323d70e2da632065b1ed6b242aa005a9059b26f000ee873e0c	supplement30.py
dfb238fb457efc8a259b2ed33a7a34ad10275fdd03981e50cb31778792dcc0bd	supply.py
b4810f9018459ca25c67eae249acae8077996ea38971e279cc4ab3d52ea34c2e	tables21.py
9c64f2631d6127a8b0dfcdd5b23339314cabccbd4e2ca8b42353a91b5e17f6a3	wire30.py
'''.encode()
assert H(t)=='29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416'
pins={n:h for h,n in (x.split('\t') for x in t.decode().splitlines())}

LABEL_FILES = ('config30.py','supply.py','supplement30.py','gain20.py','tables21.py','q6.py', 'scene.py', 'provider.py', 'audit.py', 'isolation.py', 'history.py', 'site_entry.py',
               'cl1005_core.py', 'ho_child.py', 'ho_common.py', 'ho_core.py', 'ho_label.py', 'ho_pool.py', 'ho_reader.py', 'ho_sandbox.sh', 'ho_tables.json', 'join_labels.py')
EXTENDED = '第二次接标签，用于多对象分析及事后单次换入场景分组分析及单次替换相对C-med和N6的正负部与逐窗事后二选一总体描述，逐窗逐臂平均误差另签留存'
"""Pure rebind of the original CL1264 configuration. No config I/O or release."""
import hashlib,json,re
ORIGINAL='fa681d7dba1b69933c48f9a70aaaa9f4ac1c6acc3bc445fed809f2ae611c0010'
A1='5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf'
PRE='ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5'
def need(x):
    if not x:raise ValueError('Q6 original configuration conflict')
def rebind(raw,reviewed,branch):

    need(hashlib.sha256(raw).hexdigest()==ORIGINAL)
    cfg=json.loads(raw)
    need(cfg['a1']['seal_manifest_sha256']==A1 and cfg['prelabel']['manifest_sha256']==PRE)
    need(cfg['mode']=='real' and cfg['windows']==4817 and cfg['write_all_action_errors'] is False)
    need(branch in ('A','C'))
    need(all(re.fullmatch('[0-9a-f]{64}',reviewed[k]) for k in LABEL_FILES))
    cfg.update(code={k:reviewed[k] for k in LABEL_FILES},disclosure=branch,max_restarts=0)
    return cfg
for branch in ('A','C'):
 data=rebind(raw,pins,branch)
 origin=str(W/'q6_cl1330_a01')
 fields=[('purpose',EXTENDED),('mode','real'),('run_root',str(W/'formal/root')),('config_sha256',H(C(data))),
         ('owner_ruling',origin+'/OWNER.txt'),('owner_ruling_sha256','8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069'),
         ('seal_manifest_sha256',PRE),('heldout_h5_sha256','41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c')]
 release=('# 放行单：留出集多对象分析，标签第二次打开\n'+''.join(k+': '+v+'\n' for k,v in fields)).encode()
 print('branch/config/release',branch,H(C(data)),H(release))
r=data['reader']
print('original',H(raw),'code_pins',len(data['code']),'order',data['child']['keys_sha256']=='9fd7d17678a48398ce02ac1a0e49df69750b2e44afe9da3e0d4733f9db2d5c6d')
print('reader binding',r['h5']=='/home/thsxw/cl999_heldout_build/h5/0.h5',r['cache_dir']=='/home/thsxw/cl999_ho7b_decision/cache',r['approval_sha256']=='14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a',r['cache_windows_sha256']==data['child']['cache_index_sha256'])
print('batch',int(data['child']['batch_size']),'python',data['python']=='3.10.22','seeds',set(data['ledgers'])=={'20261006','20261007','20261008'})
dirs=[data[k] for k in ('code_r3','bound_dir','inputs_dir')]+[data[k]['root'] for k in ('a1','v0L','prelabel')]+list(data['ledgers'].values())+[r['cache_dir'],r['h5'],r['approval_path']]
print('origins',H(C(sorted(dirs))),len(dirs),all(Path(x).is_absolute() and '..' not in Path(x).parts and len(Path(x).parts)>3 for x in dirs))
PY
date -Is
