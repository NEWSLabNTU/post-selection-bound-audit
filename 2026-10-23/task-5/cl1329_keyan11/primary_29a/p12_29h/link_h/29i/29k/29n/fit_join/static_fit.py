from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
# Software and existing ordinary handoff only. Do not import a worker or reader.
import ast
ref={
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4100": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "4101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "4103": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/zero_primary_n.txt",
  "785e65e17c37a60f4fcf053c3e676eb33fae400534f7433a934f9b7ff612578e"
 ],
 "4105": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/basis_n.txt",
  "662f9efea36ef367e99bb5093faa04fae31b84b47262d8af9c0a5cf5c02dee35"
 ],
 "4106": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py",
  "1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9"
 ],
 "4107": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "4110": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "4120": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4130": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py",
  "321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422"
 ],
 "4150": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "4161": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/PLAN_N.md",
  "a970146ed82042988ef45e6b5b29d268b8ac76e1b8000cd21500c41029399990"
 ],
 "4162": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/CLAIMS_PLAN_N.txt",
  "627045bdca24e6c648ae6b07f230e8ecb4284ac9a385bfc9e2e1a646b2aea226"
 ],
 "4164": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/verify_n.txt",
  "9cc4737979e4ba29987dfb82e6e7e2a47edd023b3d5799e9641cfada8a3e2072"
 ],
 "4166": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/diag_toy_n.txt",
  "f11e98811facd38a92f7b5385398ff42db1564fadc02eadfaa9b530ed8f34af7"
 ],
 "4167": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/repair_n.txt",
  "c028315a429562d8fe29e9f3508ba5d2f68f1dcf3674f0745ab371f1eff1d81c"
 ],
 "4168": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/toy_n_r2.py",
  "ae2fabfb99c1cabb240aa1515cd33d85a8ca73780f14478a816b8a316d4be7ce"
 ],
 "4169": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/verify_n_r2.py",
  "520b9f7892051d67dc0874a841a17b77efc98346c3c254c3755620f40954594a"
 ],
 "4170": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/changes.diff",
  "12b830ef4df34d0ff3eff579534def6e98a811dd7f2cca20fd37934d6454e062"
 ],
 "4171": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/verify_n_r2.txt",
  "8da5d99366e9dc1fe6cfbb9bc76a5c52c4fe5470a286e0fc0662fb7d098ae3ad"
 ],
 "4172": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/diag_grid_n.py",
  "58710db564a43690447e604639ae64cfde7e1703d2b237ce30fc783d633b5036"
 ],
 "4173": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/diag_grid_n.txt",
  "b9a84bc493f57cc0e4933858ca93bc2a81cc8198a74085ada692c2a6f2f4674c"
 ],
 "4174": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/repair_grid_n.txt",
  "e8e8ede45f42a2dca7e8e1c40bb616353333ba2ddd471001762cfd277c1024f3"
 ],
 "4175": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "4176": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/verify_n_r3.py",
  "bfa08c9c076e727c9cbfce5cfdce87b6b141309a2b4312dbc15ac4d99525f3c0"
 ],
 "4177": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/records/grid.diff",
  "dd8d73a090df3d47d31f21e02d03d2c6643068da08c874c37772f1c2d9e45dba"
 ],
 "4178": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/records/verify_n_r3.txt",
  "2f9bb517990e8056c7372428a7c851333a7ab9d8aeb417f5420581ac13530110"
 ],
 "4195": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/HANDOFF_N.md",
  "5be4d2114dc0aa28350137d4f227256a6ba45dc917ceae6aeb5e5fe0f3c91779"
 ],
 "4196": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/CLAIMS_HANDOFF_N.txt",
  "071219b0beba7387d256b7fc686eb120e71fbeeaaa82ad7c24154944b741df5d"
 ],
 "4200": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "4201": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt",
  "4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221"
 ],
 "4202": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/zero_fit_n.py",
  "a003018e69e8db0158d6dbf4a339d6a080caac381cd3ae1df5db9004f4dc35d4"
 ],
 "4203": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/zero_fit_n.txt",
  "d9f4b3dfcfd1b4f73a59fba908f179c022703ac3c482d609ee0d090c7a148cf4"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def both(i,j):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(j)][1])
v=both(4200,4201)
for line in v:
    if line.split(' | ')[0] in ('C5806','C5922','C5927','C5960','C5961','C5964'): print('order reference',line)
for i in (4100,4161,4195):both(i,i+1)
for i in ref:
    if int(i) in (4100,4101,4161,4162,4195,4196,4200,4201): continue
    s=raw(i)
    if int(i)==27:
        for line in s:
            if line.strip():
                name,h=line.split()
                if name in ('research-core','research-analysis'):read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
    if int(i) in (4107,4106,4120,4513,4150,4175,4110,4130):
        tree=ast.parse('\n'.join(s))
        for obj in tree.body:
            if isinstance(obj,ast.FunctionDef):
                print('API',i,obj.lineno,obj.name,','.join(a.arg for a in obj.args.args))
        if int(i) in (4107,4120,4513,4150):
            for j,line in enumerate(s,1):
                if int(i)==4107 or any(x in line for x in ('LABELS','measure','finish','after_wait','completed','report[','worker_exit','stages','FLAG','argv','def load','def execute','def worker','def supervise','def adapt','owner(','take(','run(','workload(')):
                    print('source',i,j,line)
    if int(i)==4178:
        for line in s:
            if line.startswith(('RESULT','actual local exercise','actual exit','exit observed','two fields','increment boundary','real stages','real exit','only administrative','missing W3','missing fine_W','order observed')):print('existing',line)
print('RESULT: PASS')
