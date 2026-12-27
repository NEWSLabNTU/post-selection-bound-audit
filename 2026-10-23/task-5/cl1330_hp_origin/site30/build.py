"""PC packaging only. Deterministic. Refuse to overwrite snapshots."""
from pathlib import Path
import hashlib,json,sys,zlib,base64
D=Path(__file__).resolve().parent
Q=D.parent
K=Q.parent/'cl1330_keyan10/q6'
R=Q/'pc30_r2'
B=Q/'ac2'
bundle='29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416'
H=lambda raw:hashlib.sha256(raw).hexdigest()
C=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def build(folder):
    files={}
    def take(n,p,h=None):
        raw=p.read_bytes()
        assert not h or H(raw)==h
        assert n not in files
        if n.endswith('.py'):compile(raw,n,'exec')
        files[n]=raw
    take('ac2.tsv',Q/'ac2.tsv',bundle)
    for line in files['ac2.tsv'].decode().splitlines():
        h,n=line.split('\t')
        take('ac2/'+n,B/n,h)
    take('OWNER.txt',K/'OWNER.txt','8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069')
    take('REQUEST.txt',K/'REQUEST.txt','0f0b9ee3366a949c522de7c671596a3c5b9f56be3188dc7814e596e60b11fe5d')
    take('outer/authority30.py',K/'authority30.py','ad342d954318fee435ce5165c16cd0b086bdac9232d8eda625729904dc522b55')
    for n in ('dispatch30.py','observer30.py','ordinary_site.py'):take('outer/'+n,D/n)
    for n in ('station30.py','relay30.py','exchange30.py','ordinary30.py','desk_link.py'):take('outer/'+n,R/n)
    for n in ('base.py','channel.py','__init__.py','local30.py','verify.py'):
        for pre in ('outer/site','reader_env/lib/python3.10/site-packages'):
            take(pre+'/custody30/'+n,R/'site/custody30'/n)
    env='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
    files['reader_env/pyvenv.cfg']=('home = '+env+'/bin\ninclude-system-site-packages = true\n').encode()
    tools={env+'/bin/python':'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8',
      '/usr/bin/bwrap':'bf6cf3d4456665f5d80c14eb79a76e0ce87b39a0883e614a161658b4ec33492c',
      '/usr/bin/unshare':'9f41a192393e7a05b843ae51bd187a76e09482392d37275d796f8881db97dde6',
      '/usr/lib/x86_64-linux-gnu/libcrypto.so.3':'338c34b423a37327ae73cf312e77e8407b78c8e66f0bcdbf49a4c0e2d8986818'}
    offers={}
    for branch,config,release in (
     ('A','1b81ef948f6bc2c8ed00b3fcbc2010f5eb892a71fc6795f59a694773eaf7f36b','dcc2bd3aedb27bc064319097a8b984156cb2558f758840a8d4a287bd67a95abc'),
     ('C','6a2eb9a5c352b7d9b731be6148e4d0abb8642d44ac3044e3087c65122d33765d','699262e7262af4340e38edafaf1437ca9689c621a6abf217b498e60fa7a6dff1')):
        offers[branch]=dict(original_sha='fa681d7dba1b69933c48f9a70aaaa9f4ac1c6acc3bc445fed809f2ae611c0010',
            config_sha=config,release_sha=release,bundle=bundle,branch=branch)
    pc={'supervisor30.py':'2253d843b0a72cba0a1590e64ddff99afbb32e889668d2d95503d238c569d47b',
        'pc_register30.py':'0c4ee3fb91141a4b03de9aa71473663b4052a0f413c06195298e55fc3e235901',
        'receiver30_r2.py':'5117c6cb020102283febfac90630a3218177b8a0d2d353397925edef93bd2771'}
    for n,h in pc.items():assert H((K/n).read_bytes())==h
    policy=dict(origins='30e724de360ce136ab4e6391110680e8678d41d3cd50a8d3d97271dfc26b1695',
        offers=offers,tools=tools,desktop=pc,uid=1000090,scope='private user,mnt,net; read-only env, code, source parents; ordinary bwrap without retention',
        programs={n:H(raw) for n,raw in files.items() if n.startswith('outer/')})
    files['outer/mount30.json']=C(policy)
    pins=C({n:H(raw) for n,raw in files.items()})
    files['pins.json']=pins
    def output(n,raw):
        with (folder/n).open('xb') as f:f.write(raw)
        print(n,len(raw),H(raw))
    folder.mkdir()
    output('mount30.json',files['outer/mount30.json'])
    output('pins.json',pins)
    data=base64.b64encode(zlib.compress(C({k:v.hex() for k,v in files.items()}),9)).decode()
    body=(D/'install.src').read_text().replace('__PACKAGE__',data).replace('__INDEX__',H(pins))
    output('install.sh',body.encode())
    print('members',len(files)-1,'plus pins and interpreter symlink, bytes',sum(map(len,files.values())))
if __name__=='__main__':build(D/sys.argv[1])
