from pathlib import Path
from hashlib import sha256
import sys, json
here=Path(__file__).resolve().parent
def eq(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want: raise SystemExit(1)
def sha(raw):return sha256(raw).hexdigest()
def read(i):
    name,pin=pins[str(i)]
    p=Path(name)
    eq('C%s file'%i,p.is_file(),True)
    b=p.read_bytes()
    eq('C%s SHA'%i,sha(b),pin)
    return b
def self_check():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])

import ast,re,difflib
pins={"504":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\ticket_p.py","a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"],"520":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\software_p.py","35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"],"521":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\support_p.py","56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61"],"522":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\assemble_p.py","75e166601043b3b1ddddc0346ce6aff7d712f39622cd5f1079c4801bf5a948b8"],"523":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\check_p.py","df58fa64f4b72c34f7375c5c5555b80c15cb50e4ca361d4129bc6d61b904bd62"],"560":["cl_mainline_coord_resume_20261226\\takeover\\MTR_CL131_A_RELEASE_29P.md","de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e"],"561":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_CL131_A_RELEASE_29P.txt","625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313"],"7012":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"7013":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"7014":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"7057":["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_CONTACT_29P.md","dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"],"7058":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_CONTACT_29P.txt","1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"],"7137":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\HANDOFF_118_LINK_29OP.md","73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608"],"7138":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\CLAIMS_HANDOFF_118_LINK_29OP.txt","cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614"],"7139":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\PLAN_29P.md","7e119b4483c7021e4f41f38eafd82682a0ba088f09022129cea511a4f2c202ee"],"7140":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\CLAIMS_PLAN_29P.txt","00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952"],"7143":["cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt","ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"],"7159":["cl131_post_seed2_tools\\SHA256SUMS_CL131_B.txt","4a24c4bf8e427a78bc1ea89b47e1873968ffbc0637176d2f4e41b189ecda3007"],"7160":["cl131_post_seed2_tools\\REPORT_CL131_B.md","6d360c30cc83ca3164f84c89330e1735f4bc5cd3f71c564a0ac4d2ef06e5986b"],"7161":["cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p.py","1adb0e2e0ab87cbf1b3b09802a138c2bd5bc3db6e9f14d66caa3b9b941be6899"],"7162":["cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p.txt","7f91af0fa0974e7ff6a85d8bbf82b2604a2ca3433ce6878882814e6207b45c0e"],"7164":["cl_mainline_coord_resume_20261226\\takeover\\records\\restore131_29p.py","b301d590401df3b7c3ac96b297287b7e182606b51c0e02f9eddc4c59c74fa429"],"7165":["cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py","fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"],"7166":["cl_mainline_coord_resume_20261226\\takeover\\records\\restore131_29p.txt","e004ad2c934f6d90f9fd058fd6346b8f925b34777c85059f4e99295c74a818c6"],"7167":["cl_mainline_coord_resume_20261226\\takeover\\records\\display131b_stop.txt","ab7bf63f9685ec05683fa612dae5e2976009ed814474bfdcd6d1ea21ddd5c9a9"]}
self_check()
def text(i):return read(i).decode('utf-8-sig')
def last(i,j):
    r=text(j).splitlines()
    eq('C%d receipt'%j,r[-1],'RESULT: PASS')
    eq('C%d issued'%i,[l for l in r if l.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+pins[str(i)][1]])
last(560,561)
order=text(560)
link={n:[p,v] for n,p,v in re.findall(r'^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})\s*$',order,re.M)}
eq('order evidence',len(link),18)
raw={}
for k,pair in link.items():
    eq('order C'+k,pair,pins[k])
    raw[int(k)]=read(k)
last(7057,7058)
last(7137,7138)
def row(i,n):return raw[i].decode('utf-8-sig').splitlines()[n-1]
v,rel=row(7143,25).split()
eq('manifest path',rel,'./tools/cl131/cache_build.py')
parts=next(l.split(' | ') for l in raw[7139].decode('utf-8-sig').splitlines() if l.startswith('C410 |'))
eq('plan A anchor',parts[3],v)
eq('initial receipt expected',row(7140,41).split(' expected ')[1].split()[0],v)
eq('old refusal retained',row(7140,41).endswith('NO MATCH'),True)
print('FIRST REFUSAL',row(7140,41))
eq('newly supplied source',sha(raw[7165]),v)
eq('newly supplied length',len(raw[7165]),15357)
old=read(522)
def getpins(script):
    return ast.literal_eval(next(n.value for n in ast.parse(script).body
       if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='pins'))
oldmap=getpins(old)
eq('original assembly evidence',oldmap['410'],[parts[2][3:],v])
for k,path in enumerate(['phase_b/deploy.tar','phase_b/deploy_241.tar','phase_b/deploy_b8.tar'],16):
    token,rowpath=row(7159,k).split()
    eq('B record',rowpath,path)
    lines=raw[7162].decode('utf-8-sig').splitlines()
    eq('outer record '+str(k),lines.count(path+' observed '+token+' expected '+token),1)
    eq('inner record '+str(k),sum(l.startswith(path+' ') and l.endswith('cl131/cache_build.py 15357 '+v+' A exact True') for l in lines),1)
restore=raw[7166].decode('utf-8-sig').splitlines()
for l in ('one member observed 1 expected 1','member observed '+v+' expected '+v,
          'readback observed '+v+' expected '+v,'REFERENCE COPY ONLY, NO IMPORT OR INSTALL'):
    eq('issuer restore record',restore.count(l),1)
print('A top-level dependencies',[(n.lineno,ast.unparse(n)) for n in ast.parse(raw[7165]).body
                                if isinstance(n,ast.ImportFrom) and n.level])
print('A read_manifest',[(n.lineno,n.end_lineno) for n in ast.parse(raw[7165]).body
                          if isinstance(n,ast.FunctionDef) and n.name=='read_manifest'])
def new(name,b):
    p=here/name
    with p.open('xb') as f:f.write(b)
    eq(name,sha(p.read_bytes()),sha(b))
old_path=json.dumps(parts[2][3:]).encode()
new_path=json.dumps(pins['7165'][0]).encode()
eq('one source path',old.count(old_path),1)
candidate=old.replace(old_path,new_path)
eq('only evidence location changed',candidate.replace(new_path,old_path)==old,True)
expected=dict(oldmap)
expected['410']=[pins['7165'][0],v]
eq('all bindings preserved except path',getpins(candidate)==expected,True)
eq('only changed line count',sum(a!=b for a,b in zip(old.splitlines(),candidate.splitlines())),1)
diff=''.join(difflib.unified_diff(old.decode().splitlines(True),candidate.decode().splitlines(True),
        '../assemble_p.py','assemble_p.py',n=0)).encode()
new('records/program.diff',diff)
new('assemble_p.py',candidate)
for i in (504,520,521,523):
    new(Path(pins[str(i)][0]).name,read(i))
eq('old assembly unchanged',sha(read(522)),sha(old))
self_check()
print('STAGED ONLY')
