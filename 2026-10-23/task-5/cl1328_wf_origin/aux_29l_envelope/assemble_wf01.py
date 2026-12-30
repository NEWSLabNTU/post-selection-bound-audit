"""Assemble the PC candidate only. Never run a shell, receiver or site worker."""
import ast, difflib, hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
FILES=[
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ND_SITE_V2.md",
  "5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8"
 ],
 [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ND_SITE_V2.txt",
  "39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7"
 ],
 [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 [
  "cl1329_keyan11/aux_29l_site/old_draw.py",
  "019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f"
 ],
 [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 [
  "cl1329_keyan11/aux_29l_site/assemble_nd_v2.py",
  "43bea12df03504daa2a61ec5c6be99225590a59e7431a45be352c17517c80351"
 ],
 [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
 ],
 [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ],
 [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 [
  "cl1328_wf_origin/aux_29l/site_only/HANDOFF_WF_SITE_29L.md",
  "35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583"
 ],
 [
  "cl1328_wf_origin/aux_29l/site_only/CLAIMS_HANDOFF_WF_SITE_29L.txt",
  "91403f6297db2c73a24db568b84564b339c0c299cab93ec78b2bae313f158bf3"
 ]
]
MODULES=[
 [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/aux_29l_ratio/adapter29l.py",
  "8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a"
 ],
 [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 [
  "cl1329_keyan11/aux_29l/request_wf29l.py",
  "1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce"
 ],
 [
  "cl1328_wf_origin/aux_29l/site_only/wf_site_l.py",
  "5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008"
 ],
 [
  "cl1329_keyan11/aux_29l_site/old_draw.py",
  "019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f"
 ],
 [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 [
  "cl1328_wf_origin/aux_29l_envelope/site_wf01.py",
  "1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303"
 ]
]
def sha(b):
    return hashlib.sha256(b).hexdigest()
def test(name,want,got):
    print(name,'expected',want,'observed',got,'MATCH' if got==want else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)
def read(row):
    path,pin=row
    raw=(T/path).read_bytes()
    test(path,pin,sha(raw))
    return raw
def put(name,b):
    f=D/name
    with f.open('xb') as a:
        test('write '+name,len(b),a.write(b))
    test('readback '+name,sha(b),sha(f.read_bytes()))
    print('artifact',name,sha(b),file=o)
def pair(files,doc,receipt):
    lines=files[receipt].decode().splitlines()
    test('filled '+str(doc),'draft sha256 after fill: '+sha(files[doc]),lines[1])
    test('tail '+str(doc),'RESULT: PASS',lines[-1])
def var(tree,k):
    value,=[n.value for n in tree.body if isinstance(n,ast.Assign) and
            len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id==k]
    return ast.literal_eval(value)
def part(text,key):
    src=text.decode()
    item,=[n for n in ast.parse(src).body if getattr(n,'name',None)==key]
    return ast.get_source_segment(src,item)
def build():
    files=list(map(read,FILES))
    pair(files,1,0)
    pair(files,2,3)
    pair(files,11,12)
    for i in (4,5,6,7,8,9):
        test('ND binding '+str(i),True,any(line.endswith(Path(FILES[i][0]).name+' | '+FILES[i][1])
             for line in files[2].decode().splitlines()))
    mods=[]
    for row in MODULES:
        b=read(row)
        name=Path(row[0]).stem
        ast.parse(b)
        mods.append((name,b,sha(b)))
    test('unique modules',14,len(set(x[0] for x in mods)))
    site=mods[-1][1]
    test('original WF resolver',True,part(site,'wf_path')==part(files[10],'wf_path'))
    for name in ('skip','marker','string_end','nonspace','encode'):
        test('prior helper '+name,True,part(site,name)==part(files[4],name))
    prior=ast.parse(files[10])
    root,old=var(prior,'WF_ROOT'),var(prior,'ROOT')
    test('prior location',True,old.endswith('/item28g01'))
    test('WF root literal',True,root.startswith('/') and root!=old)
    head,rest=files[8].split(b"<<'END_29L_ND'\n")
    body,tail=rest.split(b'END_29L_ND\n')
    _,loc,loader=body.split(b'\n',2)
    test('prior command layout',True,loc.startswith(b'root,prior,out='))
    _,prior_root,nd=ast.literal_eval(loc.split(b'=',1)[1].decode())
    test('identical prior location',True,prior_root==old)
    test('other axis named',True,nd.endswith('/AUX29L-ND01') and
         ('S='+nd+'\n').encode() in head)
    test('prior worker digest occurrence',1,tail.count(sha(body).encode()))
    out=nd[:-len('AUX29L-ND01')]+'AUX29L-WF01'
    test('original loader pattern',1,loader.count(b'm.request.CORE'))
    loader=loader.replace(b'm.request.CORE',b'm.request.required(True)').replace(
        b'worker.execute(root,prior,out,core)',b'worker.execute(root,prior,nd,out,core)')
    test('one worker path',1,loader.count(b'worker.execute(root,prior,nd,out,core)'))
    worker=(b'modules='+ascii(mods).encode()+b'\nroot,prior,nd,out='+
            ascii((root,old,nd,out)).encode()+b'\n'+loader)
    ast.parse(worker)
    new_head=head.replace(b'AUX29L-ND01',b'AUX29L-WF01')
    new_tail=tail.replace(b'AUX29L-ND01',b'AUX29L-WF01').replace(sha(body).encode(),sha(worker).encode())
    req=new_head+b"<<'END_29L_WF'\n"+worker+b'END_29L_WF\n'+new_tail
    test('one shell marker',1,req.splitlines().count(b'END_29L_WF'))
    test('one output directory',1,new_head.count(('S='+out+'\n').encode()))
    test('worker binding',1,new_tail.count(sha(worker).encode()))
    rc=files[9]
    test('old request binding',1,rc.count(sha(files[8]).encode()))
    receiver=(rc.replace(b'NDPNet',b'Wayformer WOMD').replace(b'AUX29L-ND01',b'AUX29L-WF01')
        .replace(b'request_nd_v2.sh',b'request_wf01.sh').replace(b'_nd_site.json',b'_wf01.json')
        .replace(sha(files[8]).encode(),sha(req).encode()))
    tree=ast.parse(receiver)
    test('PIN',sha(req),var(tree,'PIN'))
    test('same wrapper',var(ast.parse(rc),'WRAP'),var(tree,'WRAP'))
    test('receiver claims',True,b'claimed_wf01.json' in receiver and b'admin_wf01.json' in receiver)
    put('request_wf01.sh',req)
    put('receive_wf01.py',receiver)
    put('records/receiver.diff',''.join(difflib.unified_diff(rc.decode().splitlines(True),
        receiver.decode().splitlines(True),fromfile='receive_nd_v2.py',tofile='receive_wf01.py')).encode())
    put('records/worker_sources.tsv',(''.join(p+'\t'+h+'\n' for p,h in MODULES)).encode())
    print('embedded worker',sha(worker),file=o)
    for row in FILES+MODULES:read(row)
    print('RESULT: PASS',file=o)
with (R/'assemble_wf01.txt').open('x',encoding='utf-8',newline='\n') as o:build()
print('AUX29L-WF01 assembled offline')
