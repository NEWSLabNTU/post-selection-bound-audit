set -eu
ulimit -c 0
exec env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -c '"""Independent 241 precheck. Reads administrative bytes and package metadata."""
import datetime,hashlib,importlib.metadata as md,json,os,re,socket,stat,sys
from pathlib import Path as P
def sha(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='"'"'microseconds'"'"')
def log(event,**kw):print(json.dumps(dict(at=now(),event=event,**kw),separators=('"'"','"'"','"'"':'"'"')),flush=True)
def need(ok,tag):
    if not ok:
        log('"'"'STOP'"'"',reason=str(tag))
        raise SystemExit(1)
B=P('"'"'/home/thsxw/cl788/wf1206'"'"')
A=B/'"'"'authority'"'"'
R=B/'"'"'runs'"'"'
cfg=json.loads(sys.argv[1])
uid=os.getuid()
host=socket.gethostname()
need(host=='"'"'newslab-server-241'"'"' and uid==cfg['"'"'root'"'"']['"'"'uid'"'"'],'"'"'host or uid'"'"')
need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize,'"'"'flags'"'"')
log('"'"'host'"'"',name=host,uid=uid,flags=str(sys.flags),triples=cfg['"'"'triples'"'"'])
def directories():
    for p,ref in zip((B,A,R),[cfg['"'"'root'"'"']]+cfg['"'"'parents'"'"']):
        need(str(p)==ref['"'"'path'"'"'] and p.resolve(strict=True)==p,p)
        s=p.lstat()
        need(stat.S_ISDIR(s.st_mode) and stat.S_IMODE(s.st_mode)==0o700 and s.st_uid==uid and [s.st_dev,s.st_ino]==ref['"'"'identity'"'"'],p)
        log('"'"'directory'"'"',path=str(p),identity=ref['"'"'identity'"'"'],mode='"'"'0700'"'"')
    with os.scandir(R) as it:need(next(it,None) is None,'"'"'runs not empty'"'"')
    log('"'"'runs_empty'"'"',empty=True)
directories()
seen=set()
def read(p,h):
    need(re.fullmatch('"'"'[0-9a-f]{64}'"'"',h) and str(p) in cfg['"'"'files'"'"'] and p.resolve(strict=True)==p,p)
    pin=cfg['"'"'files'"'"'][str(p)]
    need(h==pin[0],p)
    with p.open('"'"'rb'"'"') as f:
        s=os.fstat(f.fileno())
        need(stat.S_ISREG(s.st_mode) and s.st_uid==uid and s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o600 and [s.st_size,s.st_dev,s.st_ino]==pin[1:],p)
        raw=f.read()
    actual=sha(raw)
    need(actual==h and len(raw)==s.st_size and os.path.samestat(s,p.lstat()),p)
    seen.add(str(p))
    log('"'"'file'"'"',path=str(p),sha256=actual,size=s.st_size,mode='"'"'0600'"'"',dev=s.st_dev,inode=s.st_ino)
    return raw
def runtime(t):
    exe,ver,h=t['"'"'python'"'"']
    need(t['"'"'python'"'"']==cfg['"'"'python'"'"'] and exe==sys.executable and sys.version==ver,'"'"'python identity'"'"')
    env=P(exe).parent.parent
    target=P(exe).resolve(strict=True)
    need(target==env/'"'"'bin/python3.10'"'"' and sha(target.read_bytes())==h,'"'"'python digest'"'"')
    log('"'"'interpreter'"'"',executable=exe,version=ver,digest=h,resolved=str(target))
    lib=env/'"'"'lib/python3.10'"'"'
    site=lib/'"'"'site-packages'"'"'
    need(site.resolve(strict=True)==site,'"'"'site'"'"')
    packages=[]
    for dist in sorted(md.distributions(path=[str(site)]),key=lambda x:str(x._path)):
        p=dist._path
        need(p.resolve(strict=True).is_relative_to(lib),p)
        for n in ('"'"'METADATA'"'"','"'"'PKG-INFO'"'"','"'"'RECORD'"'"'):
            need((p/n).resolve().is_relative_to(lib),p/n)
        r=p/'"'"'RECORD'"'"'
        row=[dist.metadata['"'"'Name'"'"'],dist.version,sha(r.read_bytes()) if r.is_file() else None]
        i=len(packages)
        need(i<len(t['"'"'packages'"'"']) and t['"'"'packages'"'"'][i]==row,'"'"'package '"'"'+str(i))
        packages.append(row)
    need(packages==t['"'"'packages'"'"'],'"'"'package set'"'"')
    log('"'"'packages'"'"',count=len(packages),ordered=packages)
need(len(cfg['"'"'triples'"'"'])==len(cfg['"'"'links'"'"'])==3,'"'"'arg rows'"'"')
for args,link in zip(cfg['"'"'triples'"'"'],cfg['"'"'links'"'"']):
    need(len(args)==3,'"'"'argument count'"'"')
    key,sign,owner=args
    seed=int(key)
    need(seed in (20261006,20261007,20261008) and str(seed)==key and seed==link['"'"'seed'"'"'],'"'"'seed'"'"')
    log('"'"'args'"'"',args=args)
    t=json.loads(read(B/'"'"'sign.json'"'"',sign))
    read(B/'"'"'launch241.py'"'"',t['"'"'launcher'"'"'])
    read(B/'"'"'code/launch/blindfit_launch.sh'"'"',t['"'"'shell'"'"'])
    runtime(t)
    d=t['"'"'systems'"'"'][key]
    need(all(d[k]==link[k] for k in ('"'"'binding'"'"','"'"'manifest'"'"','"'"'plan'"'"','"'"'unlock'"'"','"'"'release'"'"')),'"'"'binding pins'"'"')
    b=json.loads(read(B/(key+'"'"'.json'"'"'),d['"'"'binding'"'"']))
    need(len(b['"'"'code'"'"'])==43 and set(b['"'"'code'"'"'])==set(cfg['"'"'order'"'"']),'"'"'code set'"'"')
    measured=[]
    for name in cfg['"'"'order'"'"']:
        p=B/'"'"'code'"'"'/name
        need(p.is_relative_to(B/'"'"'code'"'"') and '"'"'..'"'"' not in p.parts,p)
        measured.append(sha(read(p,b['"'"'code'"'"'][name]))+'"'"'  '"'"'+name+'"'"'\n'"'"')
    manifest=sha('"'"''"'"'.join(measured).encode())
    need(manifest==d['"'"'manifest'"'"']==cfg['"'"'manifest_sha256'"'"'],'"'"'manifest'"'"')
    lab=b['"'"'labels'"'"']
    need(b['"'"'mode'"'"']=='"'"'real'"'"' and b['"'"'system'"'"']==seed and lab['"'"'kind'"'"']=='"'"'real'"'"' and b['"'"'runtime'"'"']['"'"'device'"'"']=='"'"'cpu'"'"','"'"'mode'"'"')
    need(lab['"'"'release_path'"'"']==str(A/(key+'"'"'.release.json'"'"')) and lab['"'"'unlock_path'"'"']==str(A/(key+'"'"'.unlock.json'"'"')) and lab['"'"'unlock_sha256'"'"']==d['"'"'unlock'"'"'],'"'"'authority links'"'"')
    rel=json.loads(read(P(lab['"'"'release_path'"'"']),d['"'"'release'"'"']))
    u=json.loads(read(P(lab['"'"'unlock_path'"'"']),d['"'"'unlock'"'"']))
    need(u['"'"'registration_path'"'"']==str(B/'"'"'plan.md'"'"'),'"'"'plan path'"'"')
    read(B/'"'"'plan.md'"'"',d['"'"'plan'"'"'])
    need(u['"'"'seed'"'"']==seed and u['"'"'purpose'"'"']=='"'"'scoring'"'"' and u['"'"'registration_sha256'"'"']==d['"'"'plan'"'"'] and u['"'"'draft'"'"'] is False and u['"'"'phrase'"'"']=='"'"'DEV-UNBLIND:scoring:'"'"'+d['"'"'plan'"'"'],'"'"'unlock'"'"')
    need(rel==dict(schema='"'"'cl449-release-v1'"'"',system=seed,binding_sha256=d['"'"'binding'"'"'],code_manifest_sha256=manifest,phrase='"'"'RELEASE-CL449-BLIND-FIT:%d:%s'"'"'%(seed,d['"'"'binding'"'"'])),'"'"'release'"'"')
    attempt='"'"'wf%d_a01'"'"'%seed
    a=json.loads(read(A/(key+'"'"'.owner.json'"'"'),owner))
    need(a['"'"'owner'"'"'] and a['"'"'signed_at'"'"'] and a['"'"'scope'"'"']=='"'"'CL1206_DEV_BLIND_FIT_ONLY'"'"' and a==dict(cfg['"'"'source'"'"'],seed=seed,attempt=attempt,binding=d['"'"'binding'"'"'],release=d['"'"'release'"'"'],sign_sha256=sign),'"'"'approval'"'"')
    need(attempt==link['"'"'attempt'"'"'] and owner==link['"'"'owner_sha256'"'"'] and sign==link['"'"'sign_sha256'"'"'] and b['"'"'run_root'"'"']==str(R/key)==link['"'"'root'"'"'],'"'"'run root or approval link'"'"')
    log('"'"'binding'"'"',link=link,code_count=len(measured),manifest=manifest,approval=True)
need(seen==set(cfg['"'"'files'"'"']),'"'"'coverage'"'"')
directories()
log('"'"'complete'"'"',unique_files=len(seen),seeds=len(cfg['"'"'triples'"'"']),launch=False)
' '{"triples":[["20261006","e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c","88416efcc72bca3d7e43d1dd547fec91c7a335a4db2583eec6510e1cbc4d6540"],["20261007","e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c","d85a8eb2815ca4ae3ba2b75ce30b76ab1b8cf6701b5d72fe7bfc93913e4ca53d"],["20261008","e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c","c1793b7c950642d6d072234b0d65cc0228eeb42cf7a83edd89e74a3818ad39bb"]],"links":[{"attempt":"wf20261006_a01","seed":20261006,"issued_line":4,"owner_path":"/home/thsxw/cl788/wf1206/authority/20261006.owner.json","owner_sha256":"88416efcc72bca3d7e43d1dd547fec91c7a335a4db2583eec6510e1cbc4d6540","sign_sha256":"e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c","binding_path":"/home/thsxw/cl788/wf1206/20261006.json","root":"/home/thsxw/cl788/wf1206/runs/20261006","binding":"a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f","manifest":"1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8","plan":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","unlock":"7a15dd83c7229f25cc6a9ef29beaf6f3d49e9d670fef4bfcdada7dfd5cf31de6","release":"91cbc34b62f8e05a285e4d36664e93dfc2a00c07fc5d388196181954b7dcf04c"},{"attempt":"wf20261007_a01","seed":20261007,"issued_line":7,"owner_path":"/home/thsxw/cl788/wf1206/authority/20261007.owner.json","owner_sha256":"d85a8eb2815ca4ae3ba2b75ce30b76ab1b8cf6701b5d72fe7bfc93913e4ca53d","sign_sha256":"e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c","binding_path":"/home/thsxw/cl788/wf1206/20261007.json","root":"/home/thsxw/cl788/wf1206/runs/20261007","binding":"6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b","manifest":"1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8","plan":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","unlock":"31146a31c7feab0cbbdf1f8a5ea5f83e9b5ad395c36fbbc6efd3a2d374782c62","release":"6c84252e9292dbb531cd2e942bf76f680a0d258b8271d94125a163f29469ea6f"},{"attempt":"wf20261008_a01","seed":20261008,"issued_line":10,"owner_path":"/home/thsxw/cl788/wf1206/authority/20261008.owner.json","owner_sha256":"c1793b7c950642d6d072234b0d65cc0228eeb42cf7a83edd89e74a3818ad39bb","sign_sha256":"e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c","binding_path":"/home/thsxw/cl788/wf1206/20261008.json","root":"/home/thsxw/cl788/wf1206/runs/20261008","binding":"4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21","manifest":"1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8","plan":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","unlock":"70628d516972e673a5914affae45d40dad386cd0270977cf0763b83bc419554a","release":"5e665a8c3df77f5113dd2bb5b08ccd5729df0bca7197c64a50125c8efe4d0e9e"}],"files":{"/home/thsxw/cl788/wf1206/sign.json":["e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c",18765,2065,43653021],"/home/thsxw/cl788/wf1206/launch241.py":["4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7",3284,2065,43653022],"/home/thsxw/cl788/wf1206/20261006.json":["a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f",7313,2065,43653023],"/home/thsxw/cl788/wf1206/plan.md":["405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e",105359,2065,43653024],"/home/thsxw/cl788/wf1206/20261007.json":["6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b",7313,2065,43653025],"/home/thsxw/cl788/wf1206/20261008.json":["4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21",7313,2065,43653026],"/home/thsxw/cl788/wf1206/code/cl449/__init__.py":["e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",0,2065,43653027],"/home/thsxw/cl788/wf1206/code/cl449/codefiles.py":["b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990",2159,2065,43653028],"/home/thsxw/cl788/wf1206/code/cl449/receipt.py":["3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef",5387,2065,43653029],"/home/thsxw/cl788/wf1206/code/cl449/wire.py":["47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913",2489,2065,43653030],"/home/thsxw/cl788/wf1206/code/cl449/supervisor.py":["9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8",15981,2065,43653031],"/home/thsxw/cl788/wf1206/code/cl449/worker.py":["15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30",19430,2065,43653032],"/home/thsxw/cl788/wf1206/code/cl449/realbind.py":["6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f",10111,2065,43653033],"/home/thsxw/cl788/wf1206/code/cl449/inputs.py":["9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9",10273,2065,43653034],"/home/thsxw/cl788/wf1206/code/cl449/truth.py":["1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc",3625,2065,43653035],"/home/thsxw/cl788/wf1206/code/cl449/fitcore.py":["90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5",13889,2065,43653036],"/home/thsxw/cl788/wf1206/code/cl449/pdiff.py":["c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957",4650,2065,43653037],"/home/thsxw/cl788/wf1206/code/cl449/seal.py":["2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f",15650,2065,43653038],"/home/thsxw/cl788/wf1206/code/frozen/cl259/cl240_core.py":["bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e",12935,2065,43653039],"/home/thsxw/cl788/wf1206/code/frozen/cl259/cl243_core.py":["5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8",3744,2065,43653040],"/home/thsxw/cl788/wf1206/code/frozen/cl259/cl244_core.py":["97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c",5066,2065,43653041],"/home/thsxw/cl788/wf1206/code/frozen/cl259/cl245_core.py":["d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb",2571,2065,43653042],"/home/thsxw/cl788/wf1206/code/frozen/cl259/cl247_core.py":["4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db",8118,2065,43653043],"/home/thsxw/cl788/wf1206/code/frozen/cl259/cl248_core.py":["2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de",3359,2065,43653044],"/home/thsxw/cl788/wf1206/code/frozen/cl259/cl253_core.py":["e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2",9447,2065,43653045],"/home/thsxw/cl788/wf1206/code/frozen/cl259/cl259_core.py":["1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68",15827,2065,43653046],"/home/thsxw/cl788/wf1206/code/frozen/cl162v12/cl162/__init__.py":["e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",0,2065,43653047],"/home/thsxw/cl788/wf1206/code/frozen/cl162v12/cl162/core.py":["9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a",42084,2065,43653048],"/home/thsxw/cl788/wf1206/code/frozen/cl162v12/cl162/features_v1.py":["7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af",24298,2065,43653049],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/__init__.py":["989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126",31,2065,43653050],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/cache_build.py":["b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3",16526,2065,43653051],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/common.py":["26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",6766,2065,43653052],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/invariants.py":["d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0",8045,2065,43653053],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/ledger.py":["45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5",11571,2065,43653054],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/lw_report.py":["a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4",6413,2065,43653055],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/model_adapter.py":["24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb",6416,2065,43653056],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/native_rows.py":["a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa",7889,2065,43653057],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/predictor_quality.py":["e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e",5367,2065,43653058],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/scoring.py":["3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231",9884,2065,43653059],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/semantics.py":["ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289",4623,2065,43653060],"/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/speed.py":["795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2",4916,2065,43653061],"/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/__init__.py":["1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782",71,2065,43653062],"/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/adapter.py":["21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a",6649,2065,43653063],"/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/history.py":["14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f",11826,2065,43653064],"/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/ledger.py":["8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a",5989,2065,43653065],"/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/storage.py":["3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65",2266,2065,43653066],"/home/thsxw/cl788/wf1206/code/frozen/scorer/ego_scorer.py":["2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5",12728,2065,43653067],"/home/thsxw/cl788/wf1206/code/frozen/scorer/reference_predictors.py":["c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb",4051,2065,43653068],"/home/thsxw/cl788/wf1206/code/launch/blindfit_launch.sh":["6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35",289,2065,43653069],"/home/thsxw/cl788/wf1206/authority/20261006.unlock.json":["7a15dd83c7229f25cc6a9ef29beaf6f3d49e9d670fef4bfcdada7dfd5cf31de6",400,2065,43653072],"/home/thsxw/cl788/wf1206/authority/20261006.release.json":["91cbc34b62f8e05a285e4d36664e93dfc2a00c07fc5d388196181954b7dcf04c",331,2065,43653073],"/home/thsxw/cl788/wf1206/authority/20261006.owner.json":["88416efcc72bca3d7e43d1dd547fec91c7a335a4db2583eec6510e1cbc4d6540",571,2065,43653074],"/home/thsxw/cl788/wf1206/authority/20261007.unlock.json":["31146a31c7feab0cbbdf1f8a5ea5f83e9b5ad395c36fbbc6efd3a2d374782c62",400,2065,43653075],"/home/thsxw/cl788/wf1206/authority/20261007.release.json":["6c84252e9292dbb531cd2e942bf76f680a0d258b8271d94125a163f29469ea6f",331,2065,43653076],"/home/thsxw/cl788/wf1206/authority/20261007.owner.json":["d85a8eb2815ca4ae3ba2b75ce30b76ab1b8cf6701b5d72fe7bfc93913e4ca53d",571,2065,43653077],"/home/thsxw/cl788/wf1206/authority/20261008.unlock.json":["70628d516972e673a5914affae45d40dad386cd0270977cf0763b83bc419554a",400,2065,43653078],"/home/thsxw/cl788/wf1206/authority/20261008.release.json":["5e665a8c3df77f5113dd2bb5b08ccd5729df0bca7197c64a50125c8efe4d0e9e",331,2065,43653079],"/home/thsxw/cl788/wf1206/authority/20261008.owner.json":["c1793b7c950642d6d072234b0d65cc0228eeb42cf7a83edd89e74a3818ad39bb",571,2065,43653080]},"order":["cl449/__init__.py","cl449/codefiles.py","cl449/receipt.py","cl449/wire.py","cl449/supervisor.py","cl449/worker.py","cl449/realbind.py","cl449/inputs.py","cl449/truth.py","cl449/fitcore.py","cl449/pdiff.py","cl449/seal.py","frozen/cl259/cl240_core.py","frozen/cl259/cl243_core.py","frozen/cl259/cl244_core.py","frozen/cl259/cl245_core.py","frozen/cl259/cl247_core.py","frozen/cl259/cl248_core.py","frozen/cl259/cl253_core.py","frozen/cl259/cl259_core.py","frozen/cl162v12/cl162/__init__.py","frozen/cl162v12/cl162/core.py","frozen/cl162v12/cl162/features_v1.py","frozen/cl131/cl131/__init__.py","frozen/cl131/cl131/cache_build.py","frozen/cl131/cl131/common.py","frozen/cl131/cl131/invariants.py","frozen/cl131/cl131/ledger.py","frozen/cl131/cl131/lw_report.py","frozen/cl131/cl131/model_adapter.py","frozen/cl131/cl131/native_rows.py","frozen/cl131/cl131/predictor_quality.py","frozen/cl131/cl131/scoring.py","frozen/cl131/cl131/semantics.py","frozen/cl131/cl131/speed.py","frozen/wfledger/wfledger/__init__.py","frozen/wfledger/wfledger/adapter.py","frozen/wfledger/wfledger/history.py","frozen/wfledger/wfledger/ledger.py","frozen/wfledger/wfledger/storage.py","frozen/scorer/ego_scorer.py","frozen/scorer/reference_predictors.py","launch/blindfit_launch.sh"],"root":{"event":"root","path":"/home/thsxw/cl788/wf1206","at":"2026-12-15T14:15:55.775230+08:00","host":"newslab-server-241","uid":1000090,"identity":[2065,43653008],"mode":"0700","line":1},"parents":[{"event":"parent","path":"/home/thsxw/cl788/wf1206/authority","at":"2026-12-15T14:15:55.937552+08:00","mode":"0700","identity":[2065,43653070],"empty":true,"line":12},{"event":"parent","path":"/home/thsxw/cl788/wf1206/runs","at":"2026-12-15T14:15:55.959760+08:00","mode":"0700","identity":[2065,43653071],"empty":true,"line":13}],"python":["/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python","3.10.22 | packaged by conda-forge | (main, Oct  6 2026, 23:02:24) [GCC 14.4.0]","181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"],"source":{"owner":"负责人","signed_at":"2026-12-15T14:07:39.636+08:00","scope":"CL1206_DEV_BLIND_FIT_ONLY","decision_path":"D:\\Codex\\2026-10-23\\task-5\\cl1271_wayformer_b_issuance\\OWNER_CL1271_B.txt","decision_sha256":"6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017"},"index_sha256":"e44a582e750e143326a35a4993e187db98f83ad30faae24d3599e047c0373f0f","manifest_sha256":"1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8"}'
