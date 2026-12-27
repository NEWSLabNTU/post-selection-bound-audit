set -eu
umask 077
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -c '"""Receive one reviewed plaintext deployment. No worker, ticket or attempt."""
import os,sys,hashlib,json,socket,stat,importlib.metadata as md
from pathlib import Path as P
def need(ok):
    if not ok: raise ValueError('"'"'placement hold'"'"')
def sha(b):return hashlib.sha256(b).hexdigest()
def directory(p):
    st=p.lstat()
    need(stat.S_ISDIR(st.st_mode) and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o700)
    fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def get(p,h):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==1000090 and p.stat().st_nlink==1)
    data=p.read_bytes()
    need(sha(data)==h)
    return data
need(socket.gethostname()=='"'"'newslab-server-241'"'"' and os.getuid()==os.geteuid()==1000090)
need(sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site and not sys.flags.optimize)
root=P('"'"'/home/thsxw/cl788/wf1302b'"'"')
out=root.with_name('"'"'wf1302b_exit'"'"')
old=root.with_name('"'"'wf1206'"'"')/'"'"'code'"'"'
for d in root.parents:
    st=d.lstat()
    need(stat.S_ISDIR(st.st_mode) and st.st_uid in (0,1000090) and not st.st_mode&0o022)
need(not os.path.lexists(root) and not os.path.lexists(out))
raw=sys.stdin.buffer.read()
need(sha(raw)==sys.argv[1])
header,raw=raw.split(b'"'"'\n'"'"',1)
cfg=json.loads(header)
files={}
for name,h in cfg['"'"'old'"'"'].items():
    files['"'"'code/'"'"'+name]=get(old/name,h)
need(len(files)==41)
sup='"'"'code/cl449/supervisor.py'"'"'
source=files[sup].splitlines(keepends=True)
pieces=[]
for a,b,n in cfg['"'"'patch'"'"']:
    if n:
        pieces.append(raw[:n])
        raw=raw[n:]
    else:pieces.extend(source[a:b])
files[sup]=b'"'"''"'"'.join(pieces)
for name,size in cfg['"'"'plain'"'"']:
    need(name not in files)
    files[name],raw=raw[:size],raw[size:]
need(not raw and files.keys()==cfg['"'"'final'"'"'].keys())
for name,data in files.items():
    need(all(x not in ('"'"''"'"','"'"'.'"'"','"'"'..'"'"') for x in name.split('"'"'/'"'"')) and name.split('"'"'/'"'"')[0]!='"'"'runs'"'"')
    need(sha(data)==cfg['"'"'final'"'"'][name])
s=json.loads(files['"'"'sign.json'"'"'])
exe,ver,h=s['"'"'python'"'"']
need(exe==sys.executable and ver==sys.version and sha(P(exe).resolve(strict=True).read_bytes())==h)
lib=P(exe).parent.parent/'"'"'lib/python3.10/site-packages'"'"'
pkgs=[]
for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
    need(dist._path.resolve().is_relative_to(P(exe).parent.parent))
    r=dist._path/'"'"'RECORD'"'"'
    pkgs.append([dist.metadata['"'"'Name'"'"'],dist.version,sha(r.read_bytes()) if r.is_file() else None])
need(pkgs==s['"'"'packages'"'"'])
print('"'"'SOURCE_RUNTIME'"'"',len(pkgs),len(files),sha(header),flush=True)
os.umask(0o077)
dirs={root,out,root/'"'"'runs'"'"'}
for name in files:
    for d in (root/name).parents:
        if d==root:break
        dirs.add(d)
for d in sorted(dirs,key=lambda p:(len(p.parts),str(p))):
    d.mkdir(mode=0o700)
    directory(d)
for name,data in sorted(files.items()):
    p=root/name
    with p.open('"'"'xb'"'"') as f:
        need(f.write(data)==len(data))
        os.fchmod(f.fileno(),0o400)
        f.flush()
        os.fsync(f.fileno())
for d in sorted(dirs,key=lambda p:-len(p.parts)):directory(d)
fd=os.open(root.parent,os.O_RDONLY|os.O_DIRECTORY)
try:os.fsync(fd)
finally:os.close(fd)
for name,h in sorted(cfg['"'"'final'"'"'].items()):
    p=root/name
    need(get(p,h)==files[name] and stat.S_IMODE(p.stat().st_mode)==0o400)
    print('"'"'READBACK'"'"',name,h,sha(files[name]))
print('"'"'PLACED'"'"',len(files),sha(header),'"'"'NO_TICKET_NO_RUN'"'"')
' d725ae9efa9b32d841237ed034376fbb4fce1d8dba26d232e39b2dba7846b167 <<'WF_PLAIN_DEPLOY'
{"final":{"20261006.json":"3419b2a2eea5b31b101f9639eae018260c16ff43adfc514119bf34e1296a98ab","20261007.json":"41d3b33f984491234dba7fbe25508c95bc6c5609d5ad1a734d759a3c52303cbd","20261008.json":"53bb10a3043ae9afc0f4cedd9a244f469475abd3e49a8824753191402c799e68","authority/20261006.owner.json":"351cad1d150e5f372c3246278b71a39e1ad13fb8c08124e3659574d5d4669e91","authority/20261006.release.json":"693f25e1a0f81100fb00cd99c42ed905e0dc5202b642e5086fc7e334ee26ae2b","authority/20261006.unlock.json":"5cda56eab0e4d282c06f08a4a3c8a19e6f44a39de103df756375df5eac764717","authority/20261007.owner.json":"363e40848e46b8fdfa753aab6fae210b2488ad4bb1fd8778d241ad652e142e6c","authority/20261007.release.json":"ff06e2629d3a7fb85cb73d71e4cc228d2e1310c98e5a4c1ced412781626b5074","authority/20261007.unlock.json":"a7b539c529ec12ef1d6f1f802d5fe20a7df421445442e573f7b85b65c3315f86","authority/20261008.owner.json":"ab1213f2b1552c42fa3542d8ad2bbc7a09d409658b4af5693e3f6dd85057e6f7","authority/20261008.release.json":"88c9ad971d762f5b5842a2ed871379925e3be688f221b837e23176d3bc4a6f64","authority/20261008.unlock.json":"2b82712fbf421a32fb575bc8a758d105bcf48a08ed933f77865aee2b753de39b","code/cl449/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","code/cl449/codefiles.py":"b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990","code/cl449/fitcore.py":"90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5","code/cl449/inputs.py":"9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9","code/cl449/pdiff.py":"c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957","code/cl449/realbind.py":"5786c69334299b5159f740175d412414a80630770c1cf8b8561446ffd0329e7e","code/cl449/receipt.py":"3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef","code/cl449/seal.py":"2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f","code/cl449/supervisor.py":"158b5f43274438c540b743b6070bee68c3a16d7e0ee73ac956b4334bcc050db0","code/cl449/truth.py":"1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc","code/cl449/wire.py":"47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913","code/cl449/worker.py":"15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30","code/frozen/cl131/cl131/__init__.py":"989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126","code/frozen/cl131/cl131/cache_build.py":"b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3","code/frozen/cl131/cl131/common.py":"26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa","code/frozen/cl131/cl131/invariants.py":"d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0","code/frozen/cl131/cl131/ledger.py":"45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5","code/frozen/cl131/cl131/lw_report.py":"a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4","code/frozen/cl131/cl131/model_adapter.py":"24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb","code/frozen/cl131/cl131/native_rows.py":"a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa","code/frozen/cl131/cl131/predictor_quality.py":"e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e","code/frozen/cl131/cl131/scoring.py":"3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231","code/frozen/cl131/cl131/semantics.py":"ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289","code/frozen/cl131/cl131/speed.py":"795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2","code/frozen/cl162v12/cl162/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","code/frozen/cl162v12/cl162/core.py":"9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a","code/frozen/cl162v12/cl162/features_v1.py":"7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af","code/frozen/cl259/cl240_core.py":"bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e","code/frozen/cl259/cl243_core.py":"5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8","code/frozen/cl259/cl244_core.py":"97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c","code/frozen/cl259/cl245_core.py":"d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb","code/frozen/cl259/cl247_core.py":"4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db","code/frozen/cl259/cl248_core.py":"2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de","code/frozen/cl259/cl253_core.py":"e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2","code/frozen/cl259/cl259_core.py":"1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68","code/frozen/scorer/ego_scorer.py":"2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5","code/frozen/scorer/reference_predictors.py":"c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb","code/frozen/wfledger/wfledger/__init__.py":"1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782","code/frozen/wfledger/wfledger/adapter.py":"21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a","code/frozen/wfledger/wfledger/history.py":"14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f","code/frozen/wfledger/wfledger/ledger.py":"8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a","code/frozen/wfledger/wfledger/storage.py":"3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65","code/launch/blindfit_launch.sh":"ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22","launch241.py":"4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf","plan.md":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","review/CODE43.projected.sha256":"d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87","review/RECHECK.tsv":"4ab83041fad58bf6d93eeab66544a5d857f00bc0226c5429444b32ef2a54c97c","review/arguments.tsv":"d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b","review/caller241.py":"2b5f647d3e94fb47c15ad7d6184d9993ce9842bad8c5fb67c5db493a21971c50","review/decision.txt":"a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22","review/desktop.py":"e3be987a91f9038c03c9f9cf0a575147ceccbf6b65cf454a2e755b066464c95b","review/entry.py":"05ca658abaf111871e068fe0c15ed366bebc6269fdd7da8e06bf54ebb2397377","review/outer.py":"008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb","review/outer.template.py":"c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f","review/unbound.py":"4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48","review/verify_binding.py":"15902728808b2907135b821494367fbdd00c561b68171c7fd22cc1bb491020bf","sign.json":"d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09"},"old":{"cl449/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","cl449/codefiles.py":"b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990","cl449/fitcore.py":"90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5","cl449/inputs.py":"9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9","cl449/pdiff.py":"c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957","cl449/receipt.py":"3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef","cl449/seal.py":"2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f","cl449/supervisor.py":"9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8","cl449/truth.py":"1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc","cl449/wire.py":"47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913","cl449/worker.py":"15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30","frozen/cl131/cl131/__init__.py":"989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126","frozen/cl131/cl131/cache_build.py":"b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3","frozen/cl131/cl131/common.py":"26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa","frozen/cl131/cl131/invariants.py":"d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0","frozen/cl131/cl131/ledger.py":"45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5","frozen/cl131/cl131/lw_report.py":"a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4","frozen/cl131/cl131/model_adapter.py":"24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb","frozen/cl131/cl131/native_rows.py":"a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa","frozen/cl131/cl131/predictor_quality.py":"e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e","frozen/cl131/cl131/scoring.py":"3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231","frozen/cl131/cl131/semantics.py":"ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289","frozen/cl131/cl131/speed.py":"795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2","frozen/cl162v12/cl162/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","frozen/cl162v12/cl162/core.py":"9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a","frozen/cl162v12/cl162/features_v1.py":"7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af","frozen/cl259/cl240_core.py":"bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e","frozen/cl259/cl243_core.py":"5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8","frozen/cl259/cl244_core.py":"97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c","frozen/cl259/cl245_core.py":"d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb","frozen/cl259/cl247_core.py":"4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db","frozen/cl259/cl248_core.py":"2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de","frozen/cl259/cl253_core.py":"e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2","frozen/cl259/cl259_core.py":"1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68","frozen/scorer/ego_scorer.py":"2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5","frozen/scorer/reference_predictors.py":"c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb","frozen/wfledger/wfledger/__init__.py":"1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782","frozen/wfledger/wfledger/adapter.py":"21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a","frozen/wfledger/wfledger/history.py":"14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f","frozen/wfledger/wfledger/ledger.py":"8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a","frozen/wfledger/wfledger/storage.py":"3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"},"patch":[[0,172,0],[0,0,2191],[172,175,0],[0,0,62],[175,343,0],[0,0,45],[347,355,0]],"plain":[["20261006.json",7340],["20261007.json",7340],["20261008.json",7340],["review/arguments.tsv",447],["authority/20261006.owner.json",538],["authority/20261006.release.json",331],["authority/20261006.unlock.json",401],["authority/20261007.owner.json",538],["authority/20261007.release.json",331],["authority/20261007.unlock.json",401],["authority/20261008.owner.json",538],["authority/20261008.release.json",331],["authority/20261008.unlock.json",401],["code/cl449/realbind.py",10192],["review/outer.py",7875],["review/decision.txt",690],["sign.json",17106],["plan.md",105359],["launch241.py",3759],["code/launch/blindfit_launch.sh",290],["review/RECHECK.tsv",12824],["review/desktop.py",3116],["review/verify_binding.py",2693],["review/caller241.py",11277],["review/unbound.py",10021],["review/outer.template.py",7848],["review/CODE43.projected.sha256",4014],["review/entry.py",19143]]}
def _strict_archive(root, system, pending):
    """Private, exclusive run tree required. No listing or file open of any result."""
    import stat
    import socket
    name='s%d'%system
    old='pending_'+name
    if pending != os.path.join(root,'private',old):
        raise ValueError('archive identity')
    walk=os.O_PATH|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC
    parent=os.open(root,walk)
    try:
        src=os.open('private',walk,dir_fd=parent)   # 0300; no read access assumed
        try:
            dst=os.open('sealed',os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC,dir_fd=parent)
            try:
                # Destination absence plus OS-enforced sole writer for both directories.
                try:os.stat(name,dir_fd=dst,follow_symlinks=False)
                except FileNotFoundError:pass
                else:raise ValueError('archive conflict')
                held=os.open(old,walk,dir_fd=src)
                try:
                    identity=os.fstat(held)
                    if not stat.S_ISDIR(identity.st_mode) or stat.S_IMODE(identity.st_mode)!=0o300:
                        raise ValueError('pending identity')
                    os.rename(old,name,src_dir_fd=src,dst_dir_fd=dst)
                    def match():
                        got=os.stat(name,dir_fd=dst,follow_symlinks=False)
                        if not os.path.samestat(identity,got):
                            raise ValueError('archive identity')
                        return stat.S_IMODE(got.st_mode)
                    match()
                    os.chmod(name,0,dir_fd=dst)
                    if match()!=0 or stat.S_IMODE(os.fstat(held).st_mode)!=0:
                        raise ValueError('archive mode')
                finally:os.close(held)
                os.fsync(dst)                 # strict; a failure or close error prevents the packet
            finally:os.close(dst)
        finally:os.close(src)
    finally:os.close(parent)
    with socket.socket(fileno=61) as ch:
        ch.setblocking(False)
        payload=b'ARCHIVE_COMPLETE'
        if ch.send(payload,socket.MSG_NOSIGNAL)!=len(payload):
            raise ValueError('archive not attested')


    os.set_inheritable(61,False)   # never pass to the worker
    _strict_archive(run_root,system,pending)
{"code":{"cl449/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","cl449/codefiles.py":"b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990","cl449/fitcore.py":"90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5","cl449/inputs.py":"9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9","cl449/pdiff.py":"c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957","cl449/realbind.py":"5786c69334299b5159f740175d412414a80630770c1cf8b8561446ffd0329e7e","cl449/receipt.py":"3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef","cl449/seal.py":"2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f","cl449/supervisor.py":"158b5f43274438c540b743b6070bee68c3a16d7e0ee73ac956b4334bcc050db0","cl449/truth.py":"1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc","cl449/wire.py":"47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913","cl449/worker.py":"15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30","frozen/cl131/cl131/__init__.py":"989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126","frozen/cl131/cl131/cache_build.py":"b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3","frozen/cl131/cl131/common.py":"26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa","frozen/cl131/cl131/invariants.py":"d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0","frozen/cl131/cl131/ledger.py":"45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5","frozen/cl131/cl131/lw_report.py":"a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4","frozen/cl131/cl131/model_adapter.py":"24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb","frozen/cl131/cl131/native_rows.py":"a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa","frozen/cl131/cl131/predictor_quality.py":"e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e","frozen/cl131/cl131/scoring.py":"3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231","frozen/cl131/cl131/semantics.py":"ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289","frozen/cl131/cl131/speed.py":"795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2","frozen/cl162v12/cl162/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","frozen/cl162v12/cl162/core.py":"9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a","frozen/cl162v12/cl162/features_v1.py":"7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af","frozen/cl259/cl240_core.py":"bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e","frozen/cl259/cl243_core.py":"5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8","frozen/cl259/cl244_core.py":"97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c","frozen/cl259/cl245_core.py":"d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb","frozen/cl259/cl247_core.py":"4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db","frozen/cl259/cl248_core.py":"2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de","frozen/cl259/cl253_core.py":"e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2","frozen/cl259/cl259_core.py":"1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68","frozen/scorer/ego_scorer.py":"2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5","frozen/scorer/reference_predictors.py":"c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb","frozen/wfledger/wfledger/__init__.py":"1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782","frozen/wfledger/wfledger/adapter.py":"21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a","frozen/wfledger/wfledger/history.py":"14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f","frozen/wfledger/wfledger/ledger.py":"8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a","frozen/wfledger/wfledger/storage.py":"3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65","launch/blindfit_launch.sh":"ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22"},"expected_fold_counts":[[10,47,940,466],[9,34,680,454],[9,27,540,378],[7,23,455,385],[5,15,300,232]],"fixture":null,"inputs":{"cache_dir":"/home/thsxw/cl788/full01_20261130_s05/full/cache","cache_index_sha256":"7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d","checkpoint_sha256":"aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f","eval_window_list":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv","eval_window_list_sha256":"f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb","features_dir":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features","features_files":{"columns_v1_0.csv":"576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a","eval_windows.csv":"f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb","hcv_m_i.npy":"4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6","hcv_m_o.npy":"6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db","index_oi.npy":"ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312","windows_index.csv":"a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127","x_o.npy":"c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4"},"features_manifest_sha256":"47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267","folds_csv":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv","folds_csv_sha256":"7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf","ledger_batch_size":128,"ledger_dir":"/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal","ledger_header_sha256":"147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b","ledger_index_sha256":"0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95","ledger_model":{"checkpoint_sha256":"aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f","config_sha256":"15c9bc888dad5d11dfbe55351c66365865c43bb012443ff501b5d6d3bc53574c","deterministic":true,"device":"cuda:0","epoch":150,"model":"Wayformer","precision":"float32/highest","source_sha256":"f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c","torch":"2.11.0+cu128"},"run_id":"formal-s20261006-v1","split":"dev"},"labels":{"groups_path":"/home/thsxw/cl812_s06_production_01/groups.json","groups_sha256":"9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c","h5_path":"/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5","h5_sha256":"b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560","kind":"real","release_path":"/home/thsxw/cl788/wf1302b/authority/20261006.release.json","unlock_path":"/home/thsxw/cl788/wf1302b/authority/20261006.unlock.json","unlock_sha256":"5cda56eab0e4d282c06f08a4a3c8a19e6f44a39de103df756375df5eac764717"},"max_runtime_s":28800,"mode":"real","publish_delay_s":900,"publish_period_s":900,"run_root":"/home/thsxw/cl788/wf1302b/runs/20261006","runtime":{"cublas_workspace_config":":4096:8","cuda":"12.8","cuda_visible_devices":"0","device":"cuda:0","device_name":"NVIDIA GeForce RTX 5090","numpy":"2.2.6","threads":4,"torch":"2.11.0+cu128"},"schema":"cl449-blindfit-binding-v1","system":20261006}
{"code":{"cl449/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","cl449/codefiles.py":"b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990","cl449/fitcore.py":"90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5","cl449/inputs.py":"9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9","cl449/pdiff.py":"c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957","cl449/realbind.py":"5786c69334299b5159f740175d412414a80630770c1cf8b8561446ffd0329e7e","cl449/receipt.py":"3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef","cl449/seal.py":"2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f","cl449/supervisor.py":"158b5f43274438c540b743b6070bee68c3a16d7e0ee73ac956b4334bcc050db0","cl449/truth.py":"1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc","cl449/wire.py":"47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913","cl449/worker.py":"15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30","frozen/cl131/cl131/__init__.py":"989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126","frozen/cl131/cl131/cache_build.py":"b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3","frozen/cl131/cl131/common.py":"26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa","frozen/cl131/cl131/invariants.py":"d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0","frozen/cl131/cl131/ledger.py":"45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5","frozen/cl131/cl131/lw_report.py":"a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4","frozen/cl131/cl131/model_adapter.py":"24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb","frozen/cl131/cl131/native_rows.py":"a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa","frozen/cl131/cl131/predictor_quality.py":"e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e","frozen/cl131/cl131/scoring.py":"3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231","frozen/cl131/cl131/semantics.py":"ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289","frozen/cl131/cl131/speed.py":"795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2","frozen/cl162v12/cl162/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","frozen/cl162v12/cl162/core.py":"9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a","frozen/cl162v12/cl162/features_v1.py":"7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af","frozen/cl259/cl240_core.py":"bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e","frozen/cl259/cl243_core.py":"5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8","frozen/cl259/cl244_core.py":"97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c","frozen/cl259/cl245_core.py":"d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb","frozen/cl259/cl247_core.py":"4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db","frozen/cl259/cl248_core.py":"2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de","frozen/cl259/cl253_core.py":"e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2","frozen/cl259/cl259_core.py":"1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68","frozen/scorer/ego_scorer.py":"2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5","frozen/scorer/reference_predictors.py":"c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb","frozen/wfledger/wfledger/__init__.py":"1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782","frozen/wfledger/wfledger/adapter.py":"21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a","frozen/wfledger/wfledger/history.py":"14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f","frozen/wfledger/wfledger/ledger.py":"8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a","frozen/wfledger/wfledger/storage.py":"3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65","launch/blindfit_launch.sh":"ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22"},"expected_fold_counts":[[10,47,940,466],[9,34,680,454],[9,27,540,378],[7,23,455,385],[5,15,300,232]],"fixture":null,"inputs":{"cache_dir":"/home/thsxw/cl788/full01_20261130_s05/full/cache","cache_index_sha256":"7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d","checkpoint_sha256":"1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f","eval_window_list":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv","eval_window_list_sha256":"f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb","features_dir":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features","features_files":{"columns_v1_0.csv":"576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a","eval_windows.csv":"f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb","hcv_m_i.npy":"4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6","hcv_m_o.npy":"6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db","index_oi.npy":"ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312","windows_index.csv":"a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127","x_o.npy":"c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4"},"features_manifest_sha256":"47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267","folds_csv":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv","folds_csv_sha256":"7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf","ledger_batch_size":128,"ledger_dir":"/home/thsxw/cl812_s07_rehearsal_01/ledgers/formal","ledger_header_sha256":"cb7754bba1cf8f3278c03325d96041d6cd7d06951864b46f24a773e73dee75f2","ledger_index_sha256":"e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59","ledger_model":{"checkpoint_sha256":"1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f","config_sha256":"b47c2cae1398e14bb14744bebfd4894cad923667446191d62d54e84e50fe7be0","deterministic":true,"device":"cuda:0","epoch":150,"model":"Wayformer","precision":"float32/highest","source_sha256":"f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c","torch":"2.11.0+cu128"},"run_id":"formal-s20261007-v1","split":"dev"},"labels":{"groups_path":"/home/thsxw/cl812_s06_production_01/groups.json","groups_sha256":"9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c","h5_path":"/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5","h5_sha256":"b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560","kind":"real","release_path":"/home/thsxw/cl788/wf1302b/authority/20261007.release.json","unlock_path":"/home/thsxw/cl788/wf1302b/authority/20261007.unlock.json","unlock_sha256":"a7b539c529ec12ef1d6f1f802d5fe20a7df421445442e573f7b85b65c3315f86"},"max_runtime_s":28800,"mode":"real","publish_delay_s":900,"publish_period_s":900,"run_root":"/home/thsxw/cl788/wf1302b/runs/20261007","runtime":{"cublas_workspace_config":":4096:8","cuda":"12.8","cuda_visible_devices":"0","device":"cuda:0","device_name":"NVIDIA GeForce RTX 5090","numpy":"2.2.6","threads":4,"torch":"2.11.0+cu128"},"schema":"cl449-blindfit-binding-v1","system":20261007}
{"code":{"cl449/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","cl449/codefiles.py":"b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990","cl449/fitcore.py":"90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5","cl449/inputs.py":"9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9","cl449/pdiff.py":"c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957","cl449/realbind.py":"5786c69334299b5159f740175d412414a80630770c1cf8b8561446ffd0329e7e","cl449/receipt.py":"3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef","cl449/seal.py":"2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f","cl449/supervisor.py":"158b5f43274438c540b743b6070bee68c3a16d7e0ee73ac956b4334bcc050db0","cl449/truth.py":"1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc","cl449/wire.py":"47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913","cl449/worker.py":"15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30","frozen/cl131/cl131/__init__.py":"989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126","frozen/cl131/cl131/cache_build.py":"b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3","frozen/cl131/cl131/common.py":"26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa","frozen/cl131/cl131/invariants.py":"d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0","frozen/cl131/cl131/ledger.py":"45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5","frozen/cl131/cl131/lw_report.py":"a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4","frozen/cl131/cl131/model_adapter.py":"24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb","frozen/cl131/cl131/native_rows.py":"a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa","frozen/cl131/cl131/predictor_quality.py":"e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e","frozen/cl131/cl131/scoring.py":"3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231","frozen/cl131/cl131/semantics.py":"ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289","frozen/cl131/cl131/speed.py":"795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2","frozen/cl162v12/cl162/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","frozen/cl162v12/cl162/core.py":"9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a","frozen/cl162v12/cl162/features_v1.py":"7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af","frozen/cl259/cl240_core.py":"bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e","frozen/cl259/cl243_core.py":"5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8","frozen/cl259/cl244_core.py":"97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c","frozen/cl259/cl245_core.py":"d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb","frozen/cl259/cl247_core.py":"4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db","frozen/cl259/cl248_core.py":"2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de","frozen/cl259/cl253_core.py":"e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2","frozen/cl259/cl259_core.py":"1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68","frozen/scorer/ego_scorer.py":"2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5","frozen/scorer/reference_predictors.py":"c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb","frozen/wfledger/wfledger/__init__.py":"1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782","frozen/wfledger/wfledger/adapter.py":"21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a","frozen/wfledger/wfledger/history.py":"14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f","frozen/wfledger/wfledger/ledger.py":"8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a","frozen/wfledger/wfledger/storage.py":"3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65","launch/blindfit_launch.sh":"ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22"},"expected_fold_counts":[[10,47,940,466],[9,34,680,454],[9,27,540,378],[7,23,455,385],[5,15,300,232]],"fixture":null,"inputs":{"cache_dir":"/home/thsxw/cl788/full01_20261130_s05/full/cache","cache_index_sha256":"7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d","checkpoint_sha256":"112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5","eval_window_list":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv","eval_window_list_sha256":"f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb","features_dir":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features","features_files":{"columns_v1_0.csv":"576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a","eval_windows.csv":"f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb","hcv_m_i.npy":"4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6","hcv_m_o.npy":"6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db","index_oi.npy":"ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312","windows_index.csv":"a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127","x_o.npy":"c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4"},"features_manifest_sha256":"47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267","folds_csv":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv","folds_csv_sha256":"7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf","ledger_batch_size":128,"ledger_dir":"/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal","ledger_header_sha256":"1be7a84deff43cd1240aff553b448d025aaf30ebd476bee349a81a07233fa6ba","ledger_index_sha256":"23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798","ledger_model":{"checkpoint_sha256":"112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5","config_sha256":"84d056990f0d3de4269d1d86c7dfdb3cf2202e535f9030032615aff0174a6bdf","deterministic":true,"device":"cuda:0","epoch":150,"model":"Wayformer","precision":"float32/highest","source_sha256":"f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c","torch":"2.11.0+cu128"},"run_id":"formal-s20261008-v1","split":"dev"},"labels":{"groups_path":"/home/thsxw/cl812_s06_production_01/groups.json","groups_sha256":"9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c","h5_path":"/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5","h5_sha256":"b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560","kind":"real","release_path":"/home/thsxw/cl788/wf1302b/authority/20261008.release.json","unlock_path":"/home/thsxw/cl788/wf1302b/authority/20261008.unlock.json","unlock_sha256":"2b82712fbf421a32fb575bc8a758d105bcf48a08ed933f77865aee2b753de39b"},"max_runtime_s":28800,"mode":"real","publish_delay_s":900,"publish_period_s":900,"run_root":"/home/thsxw/cl788/wf1302b/runs/20261008","runtime":{"cublas_workspace_config":":4096:8","cuda":"12.8","cuda_visible_devices":"0","device":"cuda:0","device_name":"NVIDIA GeForce RTX 5090","numpy":"2.2.6","threads":4,"torch":"2.11.0+cu128"},"schema":"cl449-blindfit-binding-v1","system":20261008}
seed	sign_sha256	owner_sha256
20261006	d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09	351cad1d150e5f372c3246278b71a39e1ad13fb8c08124e3659574d5d4669e91
20261007	d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09	363e40848e46b8fdfa753aab6fae210b2488ad4bb1fd8778d241ad652e142e6c
20261008	d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09	ab1213f2b1552c42fa3542d8ad2bbc7a09d409658b4af5693e3f6dd85057e6f7
{"attempt":"wf20261006_a01","binding":"3419b2a2eea5b31b101f9639eae018260c16ff43adfc514119bf34e1296a98ab","decision_path":"/home/thsxw/cl788/wf1302b/review/decision.txt","decision_sha256":"a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22","owner":"\u9646\u4e00\u94ed","release":"693f25e1a0f81100fb00cd99c42ed905e0dc5202b642e5086fc7e334ee26ae2b","scope":"CL1206_DEV_BLIND_FIT_ONLY","seed":20261006,"sign_sha256":"d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09","signed_at":"2026-12-20T19:53:49.264+08:00"}
{"binding_sha256":"3419b2a2eea5b31b101f9639eae018260c16ff43adfc514119bf34e1296a98ab","code_manifest_sha256":"d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87","phrase":"RELEASE-CL449-BLIND-FIT:20261006:3419b2a2eea5b31b101f9639eae018260c16ff43adfc514119bf34e1296a98ab","schema":"cl449-release-v1","system":20261006}
{"draft":false,"phrase":"DEV-UNBLIND:scoring:405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","purpose":"scoring","registration_path":"/home/thsxw/cl788/wf1302b/plan.md","registration_sha256":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","registration_source":"cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md","seed":20261006}
{"attempt":"wf20261007_a01","binding":"41d3b33f984491234dba7fbe25508c95bc6c5609d5ad1a734d759a3c52303cbd","decision_path":"/home/thsxw/cl788/wf1302b/review/decision.txt","decision_sha256":"a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22","owner":"\u9646\u4e00\u94ed","release":"ff06e2629d3a7fb85cb73d71e4cc228d2e1310c98e5a4c1ced412781626b5074","scope":"CL1206_DEV_BLIND_FIT_ONLY","seed":20261007,"sign_sha256":"d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09","signed_at":"2026-12-20T19:53:49.264+08:00"}
{"binding_sha256":"41d3b33f984491234dba7fbe25508c95bc6c5609d5ad1a734d759a3c52303cbd","code_manifest_sha256":"d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87","phrase":"RELEASE-CL449-BLIND-FIT:20261007:41d3b33f984491234dba7fbe25508c95bc6c5609d5ad1a734d759a3c52303cbd","schema":"cl449-release-v1","system":20261007}
{"draft":false,"phrase":"DEV-UNBLIND:scoring:405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","purpose":"scoring","registration_path":"/home/thsxw/cl788/wf1302b/plan.md","registration_sha256":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","registration_source":"cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md","seed":20261007}
{"attempt":"wf20261008_a01","binding":"53bb10a3043ae9afc0f4cedd9a244f469475abd3e49a8824753191402c799e68","decision_path":"/home/thsxw/cl788/wf1302b/review/decision.txt","decision_sha256":"a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22","owner":"\u9646\u4e00\u94ed","release":"88c9ad971d762f5b5842a2ed871379925e3be688f221b837e23176d3bc4a6f64","scope":"CL1206_DEV_BLIND_FIT_ONLY","seed":20261008,"sign_sha256":"d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09","signed_at":"2026-12-20T19:53:49.264+08:00"}
{"binding_sha256":"53bb10a3043ae9afc0f4cedd9a244f469475abd3e49a8824753191402c799e68","code_manifest_sha256":"d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87","phrase":"RELEASE-CL449-BLIND-FIT:20261008:53bb10a3043ae9afc0f4cedd9a244f469475abd3e49a8824753191402c799e68","schema":"cl449-release-v1","system":20261008}
{"draft":false,"phrase":"DEV-UNBLIND:scoring:405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","purpose":"scoring","registration_path":"/home/thsxw/cl788/wf1302b/plan.md","registration_sha256":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","registration_source":"cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md","seed":20261008}
EXPECTED = {20261006: {'expected_fold_counts': [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]], 'inputs': {'cache_dir': '/home/thsxw/cl788/full01_20261130_s05/full/cache', 'cache_index_sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d', 'checkpoint_sha256': 'aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f', 'eval_window_list': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv', 'eval_window_list_sha256': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'features_dir': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features', 'features_files': {'columns_v1_0.csv': '576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a', 'eval_windows.csv': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'hcv_m_i.npy': '4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6', 'hcv_m_o.npy': '6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db', 'index_oi.npy': 'ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312', 'windows_index.csv': 'a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127', 'x_o.npy': 'c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4'}, 'features_manifest_sha256': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267', 'folds_csv': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv', 'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf', 'ledger_batch_size': 128, 'ledger_dir': '/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal', 'ledger_header_sha256': '147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b', 'ledger_index_sha256': '0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95', 'ledger_model': {'checkpoint_sha256': 'aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f', 'config_sha256': '15c9bc888dad5d11dfbe55351c66365865c43bb012443ff501b5d6d3bc53574c', 'deterministic': True, 'device': 'cuda:0', 'epoch': 150, 'model': 'Wayformer', 'precision': 'float32/highest', 'source_sha256': 'f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c', 'torch': '2.11.0+cu128'}, 'run_id': 'formal-s20261006-v1', 'split': 'dev'}, 'runtime': {'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}, 'schema': 'cl449-blindfit-binding-v1', 'system': 20261006, 'run_root': '/home/thsxw/cl788/wf1302b/runs/20261006', 'labels': {'kind': 'real', 'h5_path': '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5', 'h5_sha256': 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560', 'groups_path': '/home/thsxw/cl812_s06_production_01/groups.json', 'groups_sha256': '9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c', 'unlock_path': '/home/thsxw/cl788/wf1302b/authority/20261006.unlock.json', 'unlock_sha256': '5cda56eab0e4d282c06f08a4a3c8a19e6f44a39de103df756375df5eac764717', 'release_path': '/home/thsxw/cl788/wf1302b/authority/20261006.release.json'}, 'mode': 'real', 'fixture': None, 'publish_delay_s': 900, 'publish_period_s': 900, 'max_runtime_s': 28800}, 20261007: {'expected_fold_counts': [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]], 'inputs': {'cache_dir': '/home/thsxw/cl788/full01_20261130_s05/full/cache', 'cache_index_sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d', 'checkpoint_sha256': '1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f', 'eval_window_list': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv', 'eval_window_list_sha256': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'features_dir': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features', 'features_files': {'columns_v1_0.csv': '576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a', 'eval_windows.csv': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'hcv_m_i.npy': '4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6', 'hcv_m_o.npy': '6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db', 'index_oi.npy': 'ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312', 'windows_index.csv': 'a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127', 'x_o.npy': 'c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4'}, 'features_manifest_sha256': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267', 'folds_csv': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv', 'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf', 'ledger_batch_size': 128, 'ledger_dir': '/home/thsxw/cl812_s07_rehearsal_01/ledgers/formal', 'ledger_header_sha256': 'cb7754bba1cf8f3278c03325d96041d6cd7d06951864b46f24a773e73dee75f2', 'ledger_index_sha256': 'e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59', 'ledger_model': {'checkpoint_sha256': '1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f', 'config_sha256': 'b47c2cae1398e14bb14744bebfd4894cad923667446191d62d54e84e50fe7be0', 'deterministic': True, 'device': 'cuda:0', 'epoch': 150, 'model': 'Wayformer', 'precision': 'float32/highest', 'source_sha256': 'f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c', 'torch': '2.11.0+cu128'}, 'run_id': 'formal-s20261007-v1', 'split': 'dev'}, 'runtime': {'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}, 'schema': 'cl449-blindfit-binding-v1', 'system': 20261007, 'run_root': '/home/thsxw/cl788/wf1302b/runs/20261007', 'labels': {'kind': 'real', 'h5_path': '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5', 'h5_sha256': 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560', 'groups_path': '/home/thsxw/cl812_s06_production_01/groups.json', 'groups_sha256': '9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c', 'unlock_path': '/home/thsxw/cl788/wf1302b/authority/20261007.unlock.json', 'unlock_sha256': 'a7b539c529ec12ef1d6f1f802d5fe20a7df421445442e573f7b85b65c3315f86', 'release_path': '/home/thsxw/cl788/wf1302b/authority/20261007.release.json'}, 'mode': 'real', 'fixture': None, 'publish_delay_s': 900, 'publish_period_s': 900, 'max_runtime_s': 28800}, 20261008: {'expected_fold_counts': [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]], 'inputs': {'cache_dir': '/home/thsxw/cl788/full01_20261130_s05/full/cache', 'cache_index_sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d', 'checkpoint_sha256': '112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5', 'eval_window_list': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv', 'eval_window_list_sha256': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'features_dir': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features', 'features_files': {'columns_v1_0.csv': '576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a', 'eval_windows.csv': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'hcv_m_i.npy': '4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6', 'hcv_m_o.npy': '6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db', 'index_oi.npy': 'ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312', 'windows_index.csv': 'a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127', 'x_o.npy': 'c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4'}, 'features_manifest_sha256': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267', 'folds_csv': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv', 'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf', 'ledger_batch_size': 128, 'ledger_dir': '/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal', 'ledger_header_sha256': '1be7a84deff43cd1240aff553b448d025aaf30ebd476bee349a81a07233fa6ba', 'ledger_index_sha256': '23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798', 'ledger_model': {'checkpoint_sha256': '112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5', 'config_sha256': '84d056990f0d3de4269d1d86c7dfdb3cf2202e535f9030032615aff0174a6bdf', 'deterministic': True, 'device': 'cuda:0', 'epoch': 150, 'model': 'Wayformer', 'precision': 'float32/highest', 'source_sha256': 'f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c', 'torch': '2.11.0+cu128'}, 'run_id': 'formal-s20261008-v1', 'split': 'dev'}, 'runtime': {'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}, 'schema': 'cl449-blindfit-binding-v1', 'system': 20261008, 'run_root': '/home/thsxw/cl788/wf1302b/runs/20261008', 'labels': {'kind': 'real', 'h5_path': '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5', 'h5_sha256': 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560', 'groups_path': '/home/thsxw/cl812_s06_production_01/groups.json', 'groups_sha256': '9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c', 'unlock_path': '/home/thsxw/cl788/wf1302b/authority/20261008.unlock.json', 'unlock_sha256': '2b82712fbf421a32fb575bc8a758d105bcf48a08ed933f77865aee2b753de39b', 'release_path': '/home/thsxw/cl788/wf1302b/authority/20261008.release.json'}, 'mode': 'real', 'fixture': None, 'publish_delay_s': 900, 'publish_period_s': 900, 'max_runtime_s': 28800}}
def real_binding_ok(b, run_root):
    want = EXPECTED.get(b.get('system'))
    return bool(want and want['run_root']==run_root and {k:v for k,v in b.items() if k!='code'}==want)
"""Offline review draft. Import by the approved custodian only. No CLI or launch authority."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import socket
import stat
import time

BASE = Path("/home/thsxw/cl788/wf1302b")
OUT = BASE.with_name("wf1302b_exit")
HOST = "newslab-server-241"
SH = BASE / "code/launch/blindfit_launch.sh"
SH_SHA = "ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22"
ARGS_SHA = "d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b"
SHA = lambda data: hashlib.sha256(data).hexdigest()


def check(ok):
    if not ok:
        raise ValueError("stop")


def row(raw, seed):
    check(SHA(raw) == ARGS_SHA)
    records = list(csv.reader(io.StringIO(raw.decode("ascii")), delimiter="\t"))
    check(records[0] == ["seed", "sign_sha256", "owner_sha256"])
    lines = [r for r in records[1:] if r[0] == seed]
    check(len(lines) == 1 and len(lines[0]) == 3)
    return lines[0]


def persist(dirfd, name, item):
    # Only the private outer directory. No open of runs or its descendants.
    raw = (json.dumps(item, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")
    fd = os.open(name, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,
                 0o600, dir_fd=dirfd)
    try:
        buf = memoryview(raw)
        while buf:
            n = os.write(fd, buf)
            check(n > 0)
            buf = buf[n:]
        os.fsync(fd)
    finally:
        os.close(fd)
    os.fsync(dirfd)
    return SHA(raw)


def terminal(raw_status):
    if os.WIFEXITED(raw_status):
        rc = os.WEXITSTATUS(raw_status)
        state = {0: "EXIT_ZERO", 2: "EXIT_TWO_ORIGIN_UNPROVED"}.get(rc, "EXIT_OTHER")
        return dict(state=state, wait_status=raw_status, exit_code=rc, signal=None)
    if os.WIFSIGNALED(raw_status):
        return dict(state="SIGNAL", wait_status=raw_status,
                    exit_code=None, signal=os.WTERMSIG(raw_status))
    raise ValueError("no terminal wait status")


def run_once(custody, seed):
    """Only the launch-side evidence of B. Custody = original authenticated dispatch.
    The reviewed controller separately authenticates sources, reservation and desktop.
    No local event is an independent acknowledgment or permission to proceed."""
    check(seed in ("20261006", "20261007", "20261008"))
    check(socket.gethostname() == HOST)
    os.umask(0o077)
    attempt = "wf" + seed + "_a01"
    # The PC generates raw_args via the reviewed derive.py. The site verifies exact bytes.
    raw_args, ticket = custody.authenticated_inputs(attempt)
    args = row(raw_args, seed)
    check(SHA(SH.read_bytes()) == SH_SHA)
    d = os.open(OUT, os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY)
    try:
        info = os.fstat(d)
        check(info.st_uid == os.geteuid() and stat.S_IMODE(info.st_mode) == 0o700)
        # Exclusive intent owns this attempt even if a subsequent write is interrupted.
        identity = dict(schema="wf-outer-1", attempt=attempt, host=HOST, args=args,
                        args_sha=ARGS_SHA, script_sha=SH_SHA, parent=os.getpid(),
                        ticket_sha=SHA(ticket))
        check(custody.verify_directory_and_ticket(info, identity, ticket) is True)
        intent = persist(d, attempt + ".intent.json",
                         dict(identity, state="BEFORE_SPAWN", utc_s=int(time.time())))
        identity.update(intent_sha=intent)
        receiver = sender = None
        empty = dict(pid=None, wait_status=None, exit_code=None, signal=None)
        try:
            # This operation must receive positive acknowledgment or return no permit.
            check(custody.consume_and_arm(identity, ticket) is True)
            receiver,sender=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)
            receiver.shutdown(socket.SHUT_WR)
            sender.shutdown(socket.SHUT_RD)
            check(sender.fileno()>2 and sender.fileno()!=61 and not os.get_inheritable(sender.fileno()))
            check(receiver.fileno()!=61 and not os.get_inheritable(receiver.fileno()))
            argv = ["/bin/bash", str(SH), *args]
            env = {"LANG": "C.UTF-8", "PATH": "/usr/bin:/bin"}
        except Exception:
            result = dict(empty, state="NOT_INVOKED")
        else:
            try:
                pid = os.posix_spawn(argv[0], argv, env,
                        file_actions=[(os.POSIX_SPAWN_OPEN, i, "/dev/null", os.O_RDWR, 0)
                                      for i in (0, 1, 2)]+[
                                      (os.POSIX_SPAWN_DUP2,sender.fileno(),61),
                                      (os.POSIX_SPAWN_CLOSE,sender.fileno())], setsid=True,
                        setsigdef=(1, 2, 3, 13, 15, 17), setsigmask=())
            except OSError:
                result = dict(empty, state="SPAWN_UNCONFIRMED")
            else:
                # A failure to log spawn must not strand an unwaited child.
                spawned = None
                try:
                    spawned = persist(d, attempt + ".child.json",
                                      dict(identity, pid=pid, state="SPAWNED",
                                           utc_s=int(time.time())))
                except Exception:
                    pass
                try:
                    got, status = os.waitpid(pid, 0)
                    check(got == pid)
                    result = dict(terminal(status), pid=pid)
                except (OSError, ValueError):
                    result = dict(empty, state="WAIT_UNCONFIRMED")
                    result["pid"] = pid
                result["child_record_sha"] = spawned
        if sender is not None:
            sender.close()
        result['archive_declaration']='UNCONFIRMED'
        if receiver is not None:
            try:
                receiver.setblocking(False)
                data,ancillary,flags,_=receiver.recvmsg(17)
                if (data==b'ARCHIVE_COMPLETE' and not ancillary and not flags and
                    receiver.recv(1)==b'' and result.get('child_record_sha') and
                    result.get('exit_code')==0 and not result.get('signal')):
                    result['archive_declaration']='DECLARED'
            except OSError:
                pass
            finally:
                receiver.close()
        digest = persist(d, attempt + ".json", dict(identity, **result, utc_s=int(time.time())))
        # Only a positive, independent durable acknowledgment can close record custody.
        # An exception here is an unknown delivery. Never retry the launch.
        # A sealed outer record is only the server half. No continuation or second launch.
        return dict(server_evidence=digest,independent_status="PENDING")
    finally:
        try:
            if 'receiver' in locals() and receiver is not None:receiver.close()
            if 'sender' in locals() and sender is not None:
                sender.close()
        finally:
            os.close(d)


def reconcile_exit(observation, trusted):
    """Pure classification AFTER independent authentication. No permission to continue."""
    if trusted.link_lost:
        return "COMMUNICATION_LOST_HOLD"
    if not trusted.outer_records_complete or observation is None:
        return "MISSING_OR_CONFLICT_HOLD"
    state = observation["state"]
    if state == "NOT_INVOKED":
        return "PARENT_DID_NOT_CALL_SPAWN_HOLD"
    if not observation.get("child_record_sha"):
        return "INCOMPLETE_CHILD_CHAIN_HOLD"
    if state == "EXIT_TWO_ORIGIN_UNPROVED":
        if (trusted.reviewed_launcher_exit_two_origin and trusted.root_absence_confirmed
                and trusted.no_contradiction):
            return "LAUNCHER_2_BEFORE_ROOT_HOLD"
        return "TWO_UNRESOLVED_HOLD"
    return state


if __name__ == "__main__":
    raise SystemExit("Review source only. No launch adapter or command-line authorization.")
同意按 REQUEST_WF241_CUDA.md 第 1–4 项执行，限 wf20261006_a01、wf20261007_a01、wf20261008_a01。允许科研（10）直接联系主线总表独审及原执行端。以本答复和实际时间生成最终绑定，授权独审确认机械派生字节及接线，核符后直接启 06。07、08 各自核清前序并分别预记放行，不再逐颗问我。只改 P_diff 设备，保留原数值环境。每颗启动前按实测满足 7,449 MiB 显存及主存要求即可，不等整卡空闲，不挤占 DenseTNT。首次成功即锁，异常或未知停在原号，不自动重试。仅限开发集盲拟合，留出、第 13 项、142 前向和开封均不在本次范围。
{"launcher":"4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf","packages":[["aiohappyeyeballs","2.7.1","7442e0d54b959311e093107d09a824f00af39403f600af13e6305a67f58433c2"],["aiohttp","3.14.5","d33e5527bebc023b413f5fbba86f8f8b90c65e816d669a385df90011ab4398cd"],["aiosignal","1.4.0","2de89cdfb08b7835526d5267bcb32b513e18987454ae0512872e7ccbc5e84310"],["annotated-types","0.8.0","fdba84175c23174fbc72dbed163264690ba87561491166e4b48ab39b5c8eb0ff"],["antlr4-python3-runtime","4.9.3","2d0fbcecae0b7107ad86224f5bb17e14e77d5010a6280e150122c38b6aefbee6"],["anyio","4.15.1","3a121514543f9b0528c746a0e31fba1da972caae4a4d57684b59fae48444059a"],["argcomplete","3.7.2","b2482efb1bc09d0bfa55e3fce98c4802fae16517b6cddccfd05f96222ceab6c5"],["asttokens","3.0.2","de2c982667430a607ba85113698c7666483e755970da57768d0568ed9d3873e1"],["async-timeout","5.0.1","bb94535e2816ef310a86518cfb88e94069189cc1b3574e0cc5983200413cfe95"],["attrs","26.1.0","54341b8c2856b0fced870ed87fc7b2e782e7707f8e6cd09a090a34c98413e16b"],["av","17.1.0","fcf53f5ca9cf6d41857d577457b8647b45e7c4b577c0325008f3c7d0574c191f"],["av2","0.3.6","13c0f8a623d72620931b9cf38a6afd2fd1d06ad5520e390a9f9bf003c40ecc58"],["certifi","2026.7.22","9ada6a943d4067c8dab8f4a56522b710502405492907915403d3d57f9b168908"],["charset-normalizer","3.5.2","00e43bf88c44f061915998772c346019f192471a354e5624be91ed7a3e396c60"],["click","8.5.0","b2a4964cb72ab96f61b555b008fa6ca2ea2dada048d7158bc432dcf220ac1875"],["click-plugins","1.1.1.2","fc3f961b3102feb4356f95b278d0c5fec52ec5a60cf03c29393f5cc00df21b96"],["cligj","0.7.2","9889ff112db582d001fcc2341c32556ba8c9af05c1587721d0a68c897b1eacce"],["cloudpickle","3.1.2","eba18f2bbc071b32144ab944c5e1a9097ef52ac22918af568dd7ea814199130f"],["colorlog","6.12.0","a33f220a060abe7d4e498c8583eae08e52a6178186401d95cbed62a0c6c835b0"],["contourpy","1.3.2","084bc0c7c2c9f3dd30b251dddfcccdd19971b76cbe369689f4245ecadb510eaf"],["cuda-bindings","12.9.7","7e08988dce6be903a9c9c8e35014e209a9cb89716b33285e751acb225eba8c01"],["cuda-pathfinder","1.6.0","cf0c92be91859fe66b05505070c88e844a38d2d18257a6bf5fda50054be86f23"],["cuda-toolkit","12.8.1","8a25fcbb2bcc51414f8968aaed9e27253a34814c5ef5067fb062169667eaddc6"],["cycler","0.12.1","cc7e94d56e5f6d77f3fc63948b54dccb481f6970595ee8ab6eda43d868e22261"],["decorator","5.3.1","e88d544eaad85db227ad1370df7734722ff7502ce0d22c7b89fe87c3df5d8dae"],["dependency-groups","1.3.2","c80cdb582a8df1677ac01a406f54a03e551884861978691960eeeddd982daa51"],["distlib","0.4.3","f5266404308f4e16e0040dcc2678adbfa1a68b2aa02fc8b509727c5279353392"],["easydict","1.13","08795473c671eb65b22c4ed47ba3484d75ee2322dda2875e24edbcc5ab613cda"],["einops","0.8.2","408ba972607236299a836ce7c72e5c0134e61915951c45f24104409d5cc69e23"],["exceptiongroup","1.3.1","669a02cf632e1e4e1896c7b3680be256683aea53e11a0ed823c90501030dd746"],["executing","2.3.0","8c98302fad49cb89453012a1e5b5538c679387be4954770a4fdb4fa7c22f9ebd"],["Farama-Notifications","0.0.6","9127d3c729f8ec68bfcc97895579e9d7f5ef1528036ee2f0ced32691a79892c8"],["filelock","3.32.3","6a979fa0763c35d8fc614ebca027de9f665fbfc4a9bf3e8214cb633e3ef7fc06"],["fiona","1.10.1","9f9a577fb3b85f53e824d68cafe42fe1c78d18c8040a1a892340f2b8c016663b"],["fonttools","4.65.0","a609f5084d77e4481670b9dd2085f555cac4dd3b31ee99c2488fd774e97acaa0"],["frozenlist","1.8.0","8193601ecc4390e165624942bb81fb2b8471dcd60cdb8ce638a38a9f077dd720"],["fsspec","2026.7.0","eda3028cbb124322c8d7cd103470d6bbfbc0018d85393a970076df503bd16803"],["geopandas","0.14.4","668c3b079aface6d8c3be0bf016dccdfd9197989af44e6e117e0e2fc089fe922"],["googleapis-common-protos","1.75.5","7adb3954af3a3c26085a59a53def67f6385c6d13a4a9c700964343398d48ae8b"],["gymnasium","1.4.0","5aa2c6ba1936beac1a31ee71ea91728a21d09fb981c53eeb5a8e088b325fdb09"],["h11","0.16.0","fb9ce0853bf149aa7cbe868c1c128e8408ae933145e032b102d384759fd7a4ed"],["h5py","3.16.0","72dc04c8d88656b24fc9e34a63c83a5a77322d71dce767e647777c956f95b93e"],["hf-xet","1.7.0","a34bca3263dc3a4b2ac000f56d28053ec441bb33686ab60db7970eaa535cd70d"],["httpcore2","2.13.1","c304583bf2b028df089f52661fbf812eb44f815a6def5e40cd4c9f4729c715c0"],["httpx2","2.13.1","479e638303e17090f3c86ce0e785c74d84d5270798b77e74c863a7a07dfd5119"],["huggingface_hub","2.2.0","bc5bbadbf9063bc2303776de4033e16f21eb0add387187db5f53d9f1a5e275ec"],["humanize","4.16.0","3af92917d5a29af1400bd5c199bc6ff254743c61b782407b38c7c9ec44d8ce09"],["hydra-core","1.3.7","a44abf42b8ab216862c013b930097b04d524d0fc03ee6838eee231973f66a358"],["idna","3.20","507cd570587a168b0e458c08e40a1c72e5a4915ae98c5fed28c1303cf44f8531"],["ipython","8.39.0","8c11ef2a4f01579de400b58d3c1f3f860eae6df62fe0f0c315379246e8cf170d"],["jedi","0.20.1","8bcbba8d4f6cf5dc41c81f82c14e3d96a498bc573a6e91047541b565683e5b94"],["Jinja2","3.1.6","9b5a86efc4f4a4d9fce05c6586c1d7d36358add798cfd99135247a2e4908ab09"],["joblib","1.6.0","9a2d310f19e38cff06d9d87c0558ddae0278790d695e2752e2a83a2e9788e6ef"],["kiwisolver","1.5.1","392d964303ba7cdf8cd67c2f9cadc4ea97fc0531f7a9ea40e91adaaffc8bf59b"],["kornia","0.8.2","0885d1598d01dca52709f9812d785cf35bd5e327d457f28665e04cddd85cdc25"],["kornia_rs","0.2.0","280030d9d7d5b61bd1dc4cd36aeb829851fc9830add8807b785db3a6c630037e"],["lightning-utilities","0.15.3","ed28d1e80e34ddf74660a64141a1c775b199398d02f122a71b4783240c371429"],["llvmlite","0.50.0","972b52b56feceb88bfaf567e8408887ca6e48b721ef8bd97da3538c92614242e"],["lxml","6.1.3","20549404ef7c101f46fc29916a89d2b3a08bb9d0b37527ae103e21920ef9f57e"],["markdown-it-py","4.2.0","f1d078518a760556f92eca7b2b52bc904ea8ac5cd61bbac19d932ab84e1d6e6a"],["MarkupSafe","3.0.3","e4b9ef2a396d23539ec5695a589216366d63053a5f3971325a8fa6881f49c91f"],["matplotlib","3.10.9","c2bebd3b8fcf7f7f1e641ef8009dca19dc0179ac9c57642f0ba5fd03e4def1fc"],["matplotlib-inline","0.2.2","30dea88f28cd3aa083b1975b7517e319e54d283e6cbc8c4c12408f1e1ab6c746"],["mdurl","0.1.2","ac75482cb541d9fb7b1aeb97099113d3bf4a81618a25f5361b7434921ea7b484"],["mediapy","1.2.7","b9d92cb16a65f57ad30d5590b80de078242f568dfab630371fcca7bf2480a2e9"],["metadrive-simulator","0.4.3","8ffd7a39774aa0f73aaa8a2788eccfaae32e69e003b2a73fa4c5b80065825032"],["mpmath","1.3.0","205c72eaa5058bc221713222d6533b28218df8104321e6fb945137b639a06527"],["multidict","7.1.0","69af9a61bc60da9d0f3fe778eb039822b64cacdfb6404dadcb120e303d542194"],["networkx","3.4.2","441c9c9d2aeac36e6e07f100f389b7b266d885482602bdda189ea2463353299f"],["nox","2026.8.17","8852c851ab99d8ca7ae6b00f9fbdfc266383d2e1e9816367b97ecdbbc713c629"],["numba","0.68.0","948e017f3b9041fba3f22038b223eb67fb9a189142553174c3bb3b285ecc3fc1"],["numpy","2.2.6","f442b742aa1b061f8cc276ceaf277dd0088ca1fad8204378df66c584534dba79"],["nvidia-cublas-cu12","12.8.4.1","4ec4f3c03688c2b9798c8283891889924c912d9f10249ea738d49a8b059b4992"],["nvidia-cuda-cupti-cu12","12.8.90","eee5867e3555171204aea4c25670dec828740846bed8417005f634eba1613ec4"],["nvidia-cuda-nvrtc-cu12","12.8.93","77c610ac1e6e27a1d070abb956a608cd09fe929973932a715152254e25896bd4"],["nvidia-cuda-runtime-cu12","12.8.90","ba1368540d79d023f71652b7379b842f43cbfa320d75ce338b7b1e0fc741e8fa"],["nvidia-cudnn-cu12","9.19.0.56","9daa20b61a743c551003c62b7528bf3f3038cafd555b1cdd241ceac24c6d8ce5"],["nvidia-cufft-cu12","11.3.3.83","03af0be1f3d62e90bd7d544eaa2cf815cd0738aaeb55af896b5731c9fc0ba375"],["nvidia-cufile-cu12","1.13.1.3","e6c35c5f837625a9262dae1e75ecf5b1a1d497143e05d7f3db467c8825a76368"],["nvidia-curand-cu12","10.3.9.90","f6fe4f221e481bc11d8cb35de6dd681b37ac561b6ddb811941cd6b9aebe2ed74"],["nvidia-cusolver-cu12","11.7.3.90","e5340dcd8c243d629c4419406bde2c4352ed7d6505f1245b9d260991a28941b0"],["nvidia-cusparse-cu12","12.5.8.93","ce6105d4b51ac515ac3689216b4173d78b5a2c8ccc671de1ac2d9fca4042282c"],["nvidia-cusparselt-cu12","0.7.1","2646b45c57b97659cd6ab998cde6728cbb6b196f899408e28e983ccaf6ad6e4e"],["nvidia-nccl-cu12","2.28.9","2e3a6fe2eafb8cfde1ce4552bb88e33349a90fd63957f7cca113a181a5f7e14b"],["nvidia-nvjitlink-cu12","12.8.93","4ae53e483ec1748b81718c79ba2ed9289dcafe6d4c3db3e029084096f7e504dd"],["nvidia-nvshmem-cu12","3.4.5","12176171d4cfd65f00c475be8738756709082f5ba9dcc5819f762aebc8bbd7c4"],["nvidia-nvtx-cu12","12.8.90","6f7d114109df1fdcd24855c60a1c57abf5b39a0e7bfbb4dae04a9a709d3011b4"],["omegaconf","2.3.1","19b8f36bd68b88d4c7831de090b0db2f411ae439049d442d229861d0e821fedc"],["opencv-python","5.0.0.93","9d962921dda3bcd35262bfe8bf5a561ed166ead54ae3e5a034cbea700bc42133"],["opentelemetry-api","1.45.1","58c35fde8b3a4381a847f22f79b912499143d2048f84601e3184cadc1a113c7c"],["opentelemetry-exporter-http-transport","0.66b1","42010f122cb846288a708a2f569ad4582c6696f36fdcd896cfb9852aa82a1f16"],["opentelemetry-exporter-otlp-common","0.66b1","7ca7f36aaa878479bd2fd924bb3e22f99d05846649560d3b438cc6f1edbff189"],["opentelemetry-exporter-otlp-proto-common","1.45.1","3a94362a2278c795d39240187ad534f8342c6accea547d9fa14febe4e73be993"],["opentelemetry-exporter-otlp-proto-http","1.45.1","96ab6ae485a1dabf922f0467d8825ab6189730eaab9c61cb183ef02db61a8b4b"],["opentelemetry-proto","1.45.1","81b25264ad57afe93a4d878da79eb95dfae65461f017078de568660812697951"],["opentelemetry-sdk","1.45.1","cb070ebac0056f783d4242e24a52721b24bd853c9560911fded74c83495e4d77"],["opentelemetry-semantic-conventions","0.66b1","81b4820d5b2beaa38e73a62a7ae1036e48ca3cde631658486949b9d750100a51"],["packaging","26.3","39ed13b31ccdb768c1f1a205e5fbb4e75f76f49ffafebc9e768a207c07060dc7"],["Panda3D","1.10.16","e17d3c791d571422a603b6c5d7171b445a9dcb930fcf719a8e4ea75b7dfb6b98"],["panda3d-gltf","0.15.0","5c90d93995cc266c8f0f1430c9afb3980c4cbdff28fab28fe7d4d79aeb66b213"],["panda3d-simplepbr","0.10","e961f08d142b4965b951faa042f3cf3d52b5a5a576a21a73f92b09a0787944a7"],["pandas","2.3.3","5c3d57ba0ed652ed33bc3ffd407f46b87eb661a1fd697872e275247b4a7032dc"],["parso","0.8.7","a9fc9efbc52dbb6fda9472ed8f72b59aaf4b51279c7b311772d246811f2df7c4"],["pathlib_abc","0.5.2","9365af642dbea7ad808c391f483b104a7d21fee0be484bff4f3eb82e92cc23cd"],["pexpect","4.9.0","2092ca7580cc6f18a8d049cf01472c7f65a3080d161a335c965a0e11178e92c6"],["pillow","12.3.0","d178cdf25e90513ac168a18762712b6737d467e49909b8145e9a7fa194fbbb72"],["pip","26.2.1","1967e7a61aee10a86cbbb8234e02975a2527f81c5f6ffe19f612ba7ba0fe6440"],["platformdirs","4.12.4","a3ffc624fb118366ba1693a96c34775f72aed1a3e96ca4b960f93743f72b6a99"],["polars","2.0.0","72ef8f9edbfd9d7718bba226bf33d9aed5708aa6166d7a4f0231824981fec03d"],["polars-runtime-32","2.0.0","53327b6f683ed71e768fab09a315edef48b372149dabdb2bc7088fa3e3bb61bb"],["progressbar","2.5","335674e9dcc4a054db14758a946f8e7fdf336ff4544951c98951ed5c1d3735ab"],["progressbar2","4.6.0","40bf6267c00f39ca7868774ca1ba0856cb745fe59aa3c4bb13f36e8fe421aec2"],["prompt_toolkit","3.0.53","1dd9abeaa697aa5cea54318ea63e3ad6ee65bc2b3e4e4c5874b31a0cd065e475"],["propcache","0.5.4","c02ad6606ba21aa21f201feec3c5713c584223e007a6fece064a55a497c79e54"],["protobuf","7.36.2","0cfc94a1f7667a968ed080dc9470fb023d31d5478589c2c323c5e9057d4ca416"],["psutil","7.2.2","d67f605c727f4a4e46d7618a4bfc86cac945a5495e37c4c4a61ee86fed22df68"],["ptyprocess","0.7.0","e7863a967aa86fd4a9c9f59882bd562f67918f7fc3b48e5cf8a52901e38d9fc3"],["pure_eval","0.2.4","dd2bef24ecd65b720113eb809e93b582d74905b9500dd6fb094b233c8e5586dd"],["pyarrow","25.0.1","c2dcf2fa7b2b8dc34341d235932b7329941deac039cd754385cf68de2ef04583"],["pydantic","2.14.1","30bca09ef8da65f37c4fa9c3690f0b90a04e2d57662588c418c0818a6f11ab64"],["pydantic_core","2.50.1","042bb83f35118973c0f85955fb1d48626ce34267e4a684a27e63648f0f45678f"],["pygame","2.6.1","9a3c3a6225e0860b8a4205dd8675f81b871b986ea3cc2d918bdf5bec956b17d2"],["Pygments","2.21.0","c7ad4b8e47e9a46d6bf375441eceaf1cfe001b96b3a409dd72398bb9d16b3fc7"],["pyogrio","0.13.0","a3ceff18fac19ca3b3b6e8c051bc5b9c9b44e90c565beca29a47fadbf43e6444"],["pyparsing","3.3.3","b7f0ed8782592b2c3e714c0a508aa39e99ca2b88fc18206e404e2af237d26b50"],["pyproj","3.7.1","a2b8ea27e3e29be4c003850e655391009a34bf93a2b9aaf8de6d6e3a103741bd"],["python-dateutil","2.9.0.post0","1876f5982b4e1f1137988181f354b10fe2f28886dbe4ee638a96f5ed0e02a70e"],["python-discovery","1.6.3","00ae7f0ef0458b02ef047339e4fe4f578d102ca0cfbf5656e5b153fcd846a7ea"],["python-utils","4.1.2","4c93a37d2862bec309f0340e2dd823b7a66e8a1a880fd23e73e88853031189e2"],["pytorch-lightning","2.6.6","024410e21b2d64489e89836f62603ad1ad0d5af97af5d3779d4f0af253cd687c"],["pytz","2026.5","90e394a2191424d1bdcd43a24580e67d1201df31de9aef2bec1fdc11fd9ca2f3"],["PyYAML","6.0.3","cb890276e02f3e482232f5c91a958e43830ffe7d7f9c26109ce7d6249607c735"],["requests","2.34.2","a47be584947e4de680d12f7ffb7f18dbeaa11616c63df937130b2a854ff47e63"],["rich","15.0.0","89f352b7d5635a572c4d7541189ef9f82c1ae4b5e7f468a03ae35cd680fb4ee8"],["safetensors","0.8.0","0bd272a413cbb8dcfb68ba3a42ef97f73e98dcc9a70785dcbb366036ead31c4c"],["scenarionet","0.0.1","fa36cf0263d0d3a9a9b45a4731495f0a5a88ccf46110da9066ff235d25e7fd5b"],["scikit-learn","1.7.2","58fa16f3e8b676f61862bd3b44046ddad7b85de0fc455b14038c54e055f155d2"],["scipy","1.15.3","e5372c6fe03595e9d3dd6960d3fa23f0db13dfd6c26713f99e1c03ccb7fa1e68"],["setuptools","78.1.0","041646535c96187f8702f727708f8fc44d85ffeb5c1ca190b8e18bdb71733030"],["shapely","2.1.2","aabfbc3318856ab4e9121c5f0f7235b0783a56a99772a344f1339b69bed41163"],["six","1.17.0","5fa0bbc20b0426d59bd09f011e1c92cdc63216baa92ca252550d3518a6ce4f2d"],["stack-data","0.6.3","6d92455fc3d319f15c1f7923b6143b7a97820881a64b7e47b3aaa57a4cb0595a"],["sympy","1.14.0","182823834510fd6a2ba388909a6ddd9b381d2aaf2671345e52b30837f0897ff0"],["threadpoolctl","3.7.0","4c16b467882e5df4e73d66e3168fe80cb217d33c9fd872abafa6544f2c1cb3c3"],["timm","1.0.30","235deb7526b71a43d78722cbc982cf663c73994208fefe04fe11f85e3a9239ba"],["tomli","2.5.0","f7aa6ac753c285d76eed71ba65e7a47fd18636c311e073df8dfd8f73b3d9ce2b"],["torch","2.11.0+cu128","3a19d922651aba2b8ef1ed70963f2668a73ee09a3b81dd347cbe5fe760c58240"],["torch-geometric","2.8.1","51a600bbb951f4564b4ad512be6876abaf7fc2693f67255b657470c261a6cf25"],["torchmetrics","1.9.0","8661b43df89bf19358858c2a9d170141cf25610091d3304d00e03abf40cba185"],["torchvision","0.26.0+cu128","c245ac36feaef17c9d49dcc8cec5a9732d3f5586a550fec4609e438569daca5f"],["tqdm","4.70.1","8074421818a7cbf729aa1d5663f29ba54592c4989f6db85706c1ace3f8e1e39c"],["traitlets","5.16.1","aa4c02c1e9b8c9e326ce103138a886e432593a711c3aea313af56a5abb6c9f68"],["triton","3.6.0","ba8ce6ebde073c751bf19ec5815f563b72e7e8d3de1484b01e21271d6922c787"],["truststore","0.10.5","00eb4ea0f99fa0d83f65e9747d6eaa2d15529d6fb3600ba8d7328e9222a0a41b"],["typing_extensions","4.16.0","64951562feccc6ed53bc5bab5a8a471e7bff2fa704eb84308e1bcb5255f4121d"],["typing-inspection","0.4.4","0522c53935908afea08df2c7dc8c0965d859b0d72d0641ccb56271a1fccdda47"],["tzdata","2026.5","424b4f6007cc7d8c96214c6db655cbe643334a99607a5e8d9f77bb8c23a28bee"],["universal_pathlib","0.3.10","560a33e6d6a3f115ca7d57c6d421dad366b483c90f2ea41d2839a8efb337d385"],["urllib3","2.8.0","4744cd4239c0c46c5881c2f4fe6a3dcc3ebf4a9520db9a74d9a215bd6511edf0"],["virtualenv","21.14.8","85f7a0863362430a3df7aead13f5d32d5d918dbf40e1dee6641ba0c3651f0fe4"],["wandb","0.30.0","585f59db85960a9f21b64db6b4cf75e7e297926f345e4826cf5c8e64ba3772ce"],["wcwidth","0.9.2","17d7a5e46356765444eb0434cfc5df75b01c359fb17222796c779c29d23c71be"],["wheel","0.48.0","ec113dc809e0b7c7cb0a5a86b665b17dd7ba5d624b92af3f0cc663754e8d6619"],["xxhash","4.0.1","d094957b3215e0cba8db69470a113ba7f645d95bf445ea1d8b3f42ce393cac95"],["yapf","0.43.0","0583c1f58ca91f4ad7ae24e3ccad754db851cd52be102f63e9a3d3f1d3214902"],["yarl","1.25.1","6e77d981e949b14d07d0612c1a48044da4f4625778300379bf70b09c8f4495b1"]],"python":["/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python","3.10.22 | packaged by conda-forge | (main, Oct  6 2026, 23:02:24) [GCC 14.4.0]","181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"],"schema":"wf1302b-cuda-review-1","shell":"ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22","systems":{"20261006":{"binding":"3419b2a2eea5b31b101f9639eae018260c16ff43adfc514119bf34e1296a98ab","draft":"ec711fd5da869831cb9db8e20b68c1943f8b3a5bd52f381d6935b87c50ef4f49","manifest":"d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87","plan":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","release":"693f25e1a0f81100fb00cd99c42ed905e0dc5202b642e5086fc7e334ee26ae2b","unlock":"5cda56eab0e4d282c06f08a4a3c8a19e6f44a39de103df756375df5eac764717"},"20261007":{"binding":"41d3b33f984491234dba7fbe25508c95bc6c5609d5ad1a734d759a3c52303cbd","draft":"074d38d605c6f89ec95cb78542cd0c50778fccac3374c8a091bda4b2e3656735","manifest":"d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87","plan":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","release":"ff06e2629d3a7fb85cb73d71e4cc228d2e1310c98e5a4c1ced412781626b5074","unlock":"a7b539c529ec12ef1d6f1f802d5fe20a7df421445442e573f7b85b65c3315f86"},"20261008":{"binding":"53bb10a3043ae9afc0f4cedd9a244f469475abd3e49a8824753191402c799e68","draft":"2e711103d81517a3347c81f32486d90b0e5d60b261063b48757e73c62ff392b3","manifest":"d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87","plan":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","release":"88c9ad971d762f5b5842a2ed871379925e3be688f221b837e23176d3bc4a6f64","unlock":"2b82712fbf421a32fb575bc8a758d105bcf48a08ed933f77865aee2b753de39b"}}}
# Wayformer 次要复现计划 v1.0 · nuPlan（冻结候选）第二稿

**范围与签署。** AutoBot（K=14）承担主确认研究。Wayformer（K=31）本次只登记 nuPlan，覆盖同一批录制的两轮清单，暴露重训按 §2.3 的明确裁定除外。两模型逐项并列，差异只收窄结论。负责人裁定“现在只登记 nuPlan；WOMD 以后单独登记，并标明登记时已经知道哪些结果”。〔A:88；V:16–32；Late:12,19；R0049:13,24〕 本文件为第二份冻结候选稿。负责人批准本文件的确切字节，并将其 SHA-256 推送至外部时间戳仓库后，计划方告冻结。

**正式种子。** 负责人先定“nuplan种子数：3颗”，于 2026-11-21 12:05 再定“种子编号确定，与autobot相同。”依次为 20261006、20261007、20261008，以下称种子 1、2、3。〔Late:11,18,25；G3:4–5；R1205:7,11,15〕

**证据时点。** v0.2 已披露旧 mini Wayformer 的探索；这里的“标签前”专指本次正式 Wayformer。AutoBot 的 dev 已参与设计，包括 N6 的筛选、S 的 F0 版本、第 27 轮参照与分层。它们在 AutoBot 的历史地位照录，在 Wayformer 上须先锁定再测。本文没有核验任何运行完成状态。两道截止线为 AutoBot 留出揭示与首个正式 Wayformer 标签产生，以较早者为准；草稿、哈希或已有 AutoBot 时间戳均不等于本计划获批。〔V:6,10–21；R:3,7–15,179,286–300；D:5–9〕

**表的读法。** “同”沿用定义、粒度、网格、顺序、容差、失败分支和读法；运算对象始终是本系统。“改”只替换表中点明的模型输入、身份或常数。“待”表示照字面无法执行，待确认事项见 Open。在“标签前”栏，“是”表示本次须在产生正式标签前指定规则，并非数值已经算出；“待签”表示未获准，不能事后补称事先指定。“来源代号:行”唯一对应文末 Source register 的文件及哈希；表中短述与逐字句的出处共同构成定义。所有识别符与计数以本模型无标签对账为准。

## 1　nuPlan 第一轮

评估使用同一 2,915 个 dev 锚点（选择哈希见 V:26）、40 个车日及同一 matched 子集；留出侧同一 243 段录制，资格过滤前每车日一段。训练用 AutoBot 实际建成并用于训练的同一批记录：20 根训练 H5 共 705,832 条，比批次计划的目标集 A（705,826 个目标）多 6 条，即 AutoBot 构建在批次 0002、0003、0005、0008、0013、0019 各接受的 1 条类 I ego 轨迹（A 仅因 `trajectory_filter_vehicle_moving_distance_lt_2m` 排除，原生写入器写入）。Wayformer 各建原生 H5，逐批与 AutoBot 同批根的实际记录键集合相等，逐批对 A 的差只能是这 6 条；dev ego 豁免移动距离的覆盖以逐键核对为准。〔X:249；DEV:30；CL447:42–47〕收益正号表示相对参照降低误差，主指标为 ego 在 +0.1 至 +3.0 s 的 Top-1 ADE，单位 mm。窗→录制→有合格窗的车日逐层等权，结构零保留，空日 NA 并计数，条件量只在原定支持上聚合。〔V:25–31,58–64；RD:37–45；A:70–82,109–129,254–265；R:19–29〕

### 1.1　策略、参照与终点

| 项目 | 冻结出处（文件代号:行） | Wayformer 的处理 | 本模型标签前 |
|---|---|---|---|
| S0 原生输入 | P:98；V:25–28 | 改。用 Wayformer 原生 31 槽基线，原生概率选首个最高模态。 | 是 |
| R_swap | P:100,120,192 | 改。31L 个合法替换均匀精确期望，无阈值；不可替换窗零扩展。 | 是 |
| H_cv 调阈值 | P:102–107,162 | 改。31 槽选最近接近距离最大的 o，候选取最小 i；评分资格与并列照原文。几何无拟合，阈值用本系统收益选择。 | 是 |
| H_cv 原始参照 | P:107,179 | 同。固定 τ=0，不另调。 | 是 |
| G_direct | P:109,124–135,145–168 | 改。111 列重建，回归本系统 D(o,i)，本系统嵌套选 T、τ。 | 是 |
| P_del | P:111,118–119 | 改。仅 N>31（L>0）生成 31 条策略删除训练行。在合法槽中取首个最高预测分，独立选 T、τ，其他窗弃权。 | 是 |
| 同门随机删除 Del_rand | P:115–119 | 改。只在同一 P_del 出手窗取 31 项均值。N=31、L=0 时亦弃权，该窗对 θ1、θ2 的贡献及策略 Hdel 均为零。 | 是 |
| G_direct 强制出手 | P:113 | 同。用同一折的 G_direct 标准化、权重与预算，只改 τ=−∞。 | 是 |
| G_rank | P:136–141 | 同。成对排序损失，原抽样、0.01 mm 忽略带及损失权重；单列 dev 探索表。每步抽 64 窗，每窗抽 512 有序对，分数无单位，无 P7.9 或留出角色。 | 是 |
| V-add | P4:15–29,36–51 | 改。训练侧 31×L 表取行均值＋列均值−总均值，L=1 原标签；用目标系统真标签选 T、τ、评估。 | 是 |
| V-loso | P4:24–34 | 同。三颗各作目标，以另两颗原 D 的平均为训练目标。 | 是 |
| V-add 诊断读法 | P4:38–49 | 同。U、Del、F、双口径出手率、对主 G_direct 的逐日配对 U 差和名义带；U 对 Δ 只判点。 | 是 |
| V-loso 诊断读法 | P4:38–51 | 同。与 V-add 同列 P4 的全部输出；逐系统报告，正差只与共享结构相容，拟合失败不删系统。 | 是 |
| θ1 | A:70；P:119 | 同。P_del 的 U。 | 是 |
| θ2 | A:70；P:118–119 | 改。同门下所选删除减 31 槽均匀删除。 | 是 |
| θ3 | A:70；P:117–119 | 改。G_direct 的 F_excess，所选替换减同一 o 行全候选均值。 | 是 |
| θ4 | A:70；P:117–119 | 同。G_direct 的 F，所选替换减删除所选 o。 | 是 |
| 阳性对照 | P:44,194；PROT:97–98；R:11,72 | S0（零）、R_swap（精确期望）、调阈 H_cv、G_direct、P_del（后三项嵌套 OOF）各取三系统全窗 U 均值，最大值严格大于 Δ_WF 才通过。必需拟合失败记未完成；完成但未通过执行原 workshop／preprint 降级，保留主次架构定位，第二轮仍按登记只读一次。 | 是 |
| B* 描述基线 | P:196 | 同。matched 上按嵌套 OOF 选 Top-1 ADE 最低，严格同值依 S0、R_swap、H_cv、G_direct 顺序；本模型重选。 | 是 |

### 1.2　oracle、描述表与重复项

| 项目 | 冻结出处（文件代号:行） | Wayformer 的处理 | 本模型标签前 |
|---|---|---|---|
| B1 替换 oracle 与 regret | A:267–274 | 改。H=max(0,max D)，主表按策略并列 H、U、H−U、U/H。另列 H>0 的窗数份额和三级等权指示均值。B1 全窗表包含 R_swap；另见 §1.3 的 P7 专表。 | 是 |
| B1 策略合法删除参照 | A:269–273 | 改。Hdel 只在 N>31 时取合法删除与 0 的最大值；P_del 用本动作域的 regret。 | 是 |
| B1 合并参照 | A:273 | 改。Hcomb 为同域删除、替换与 0 的最大值，只作尺度参照。三种指标各自的策略合法删除、全占用删除、合并及同模态 H 的均值均按 A1:18–25 配名义 98.75% 带，缺预定城市层则无带。 | 是 |
| B2 最坏替换 W | A:280 | 改。31L 表上含弃权取最大损失。逐日并列 H_d、W_d、动作覆盖与缺失，平均秩 Spearman；保留结构零日，任一变量恒定则无定义，失败保持缺失。未搜全的极值标明仅为已评动作集所观测。〔A:80,175–183；EA:16–22〕 | 是 |
| B2 边界替换 | A:281；A1:8–27 | 改。最外占用对最近合法外部，按登记资格、缺失和距离差三档报告。在距离可定窗报 D 与绝对值均值、绝对值分布；列最近并列、最近与次近差 <10⁻⁴ m、边界距离差为负和距离未定义各自窗数。最近并列取账本首位。 | 是 |
| B2 随机替换分布 | A:282 | 改。精确期望和窗内标准差，后者 ddof=1。窗内 SD 的均值仅报点。 | 是 |
| B2 跨种子原生差 | A:283 | 同。逐对列同窗 J 绝对差，并给三种子 SD。 | 是 |
| B2 基线离散度 | A:284–293 | 同。日均与窗级 J 的 SD；H 与 W、边界和跨种子差并列，两类冻结解释无数值线。 | 是 |
| B3 窗口 H 秩相关 | A:295–298 | 同。三对种子分别在可替换域及含结构零域计算。 | 是 |
| B3 窗内 D 秩相关 | A:299 | 改。对每对种子按共同动作键配对。 | 是 |
| B3 oracle 动作迁移 | A:300,305 | 同。三颗各有向对，弃权记 0；比值近 1 或近 0／负按原文读。按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| B3 选择器迁移 | A:301；P:205 | 同。三颗完整 H_cv、G_direct、P_del 各 3×3 矩阵。 | 是 |
| B4 模态切换 | A:307–316 | 同。切换率、H 贡献份额、同模态上界、前二概率差分布。正 H 窗的切换份额列原始比例与三级等权指示均值；列最大值并列数和并列赢家在切换上不一致数。 | 是 |
| B4 概率加权 ADE | A:315–316 | 同。用原生六概率重算 H、W、B1；据连续指标限定 Top-1 读法。每条动作包括受扰动作均用其自身存储的模态概率。〔A:315；A1:27〕 | 是 |
| B4 minADE@6 | A:315–316 | 同。六模态最小 ADE，作同一组重复。 | 是 |
| B5 L 分层 | A:318–324；V:46 | 改。结构零单列，正 L 三档用本模型可替换 dev 窗的三分位，打分前无标签写定，按 §3 已裁定的第 7 型及 AutoBot 无标签复现检查执行。 | 是 |
| B5 速度分层 | A:321–324 | 同。锚点速度三档，每档 J、H、W、U、窗数及日数。 | 是 |
| B5 补齐窗分层 | A:322–324 | 同。按 ego 移动豁免的来源分组，只作描述；各档少于 30 窗或 5 日只列计数。 | 是 |
| B6 ego 基线 | A:326–331 | 同。Top-1 ADE 与 minADE@6，在本模型原生 H5 上按日等权。 | 是 |
| B6 非 ego VEHICLE 基线 | A:326–331 | 同。先录制内按目标记录平均，再按日；另有下列非自车动作实验。B6 基线 ADE 对每颗正式 checkpoint 计算。 | 是 |
| B7 全表可加性 | A:333–348 | 改。31×L 的全表拟合、R²>0.9 份额、F 表拆分及校正交互占比；L≥2。D、F 全表分别报 SS_o/SST、SS_i/SST、SSE/SST、自由度校正交互、R² 和 SST=0 数。另列可加拟合最佳／最差命中、H>0 的实际收益/H 与 H=0 数、拟合对真表的窗内 Spearman、行效应对删除收益的 Spearman 及 Pearson。逐窗存档，报登记分布、三级等权点均值及 L 档／最优动作模态切换层的窗数；按 A 覆盖 ADD 的权重与带，次指标为概率加权 ADE 与 minADE@6。〔ADD:10–25,40–45；A:335–348〕按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| B7 十字设计 | A:337–343 | 改。31+L−1 格，登记子流的模型名为 wayformer。按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| B7 随机连通设计 | A:337–344 | 改。m∈{31+L−1,2(31+L)}，上限 31L；树、余格、排序及验证照原文。分列已拟合格的精确最大值与 E-add 验证过的最大值。B7 分层用 B5 签定的 L 界。按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| B8 E-rand | A:352–358 | 改。均匀无放回预算，期望命中、兑现和验证代价按冻结定义。命中与首个极值代价取解析期望，兑现比例用 1,000 抽。按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| B8 E-add | A:342,348,352–358 | 改。拟合格与后验验证格分别计；只称验证过的下界。按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| B8 E-prox | P:200–204 | 改。按 m(o)−m(i) 排序，无分数列后；好坏两侧分别核。按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| B8 E-sel | P:200–204 | 改。用本系统 G_direct 外层 OOF 的阈前动作分；次指标沿用同排序。B7/B8 均只报点。B8 依各方法可用量列 L≥2 且有定义的窗内秩相关、可评分动作份额、精确命中率、兑现比例、首个经验证极值的代价；最好与最坏两侧、模态切换×L 分档及登记次指标重复均列，保留六个预算标签。〔A:335–356；P:200–205；P2:20–22,28〕命中、兑现及代价的好／坏侧分别用 H>0／W>0 域，秩相关另用 L≥2 且有定义域，列排除数。六预算分列未截零的验证收益／损失；E-add 代价含拟合格及新增验证格，与同总成本方法比较。两个次指标重复第 1–3 项。〔A:342,354–356；P2:20–22〕按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| B9 结构零及全槽删除 | A:361–365 | 改。N≤31 替换及策略删除记 0；全槽删除参照另含所有占用槽，空槽域为 0。结构零同时报原始窗比与三级等权指示均值。 | 是 |
| B10 不变量与 T6 | A:367–383；V:59–64 | 改。各末轮 checkpoint 单做 T1–T5，计分后解释前做 T6。同输入对照失败停止归因；可重现的 T3 填充差报告受影响结果，仍可打分。T5、置换或改批超差先调查后解释。 | 是 |
| B10 写回与地图并列 | A:367–386；V:59–63 | 改。31 槽压紧／原位写回、固定置换分别绑定。403 条记录的新旧地图顺序对照仅用种子 2（20261007）做一次。〔A:97,373–385〕按审查方提出的分工，CL137 写回只用种子 2，比较已绑定测速名单上的全部替换。固定置换与改批测试每颗末轮 checkpoint 均做；T3 补查全部未满槽 S0 及名单上全部删除。31 槽输入及名单均在无标签期限绑定。〔A:97–99,369–385；WFReview:202〕 | 是 |
| B11 日级相关 | A:387–397；P:190 | 同。调阈值 H_cv、G_direct 各自的 H_d 与 U_d 的平均秩相关，依原适用组合、常数与缺日规则。在 confirmation 独立重复已登记的 H_d/U_d 表，列有效日与缺失日。〔A:390–394〕 | 是 |
| F1 2A 按车辆编号聚类 | I:22–49；A:226 | 同。与按车日重抽的 SE／方差比较。随表披露 Boston 仅一车辆 ID，本结果没有增加其独立车辆证据，也不估计该城专属依赖。 | 是 |
| F1 2B 按日期聚类 | I:22–49；A:226 | 同。原单位、退化及 NA，同列方差比。 | 是 |
| F1 2E 留一 | I:50–57 | 同。逐单位留一范围；不启用正式推断。列最大变化的具体编号或日期。 | 是 |
| D-dev 依赖诊断 D2 | A:74,196–212；R:181 | 同。训练后、7b 前完成并审定；结果不自动开启总体推断。 | 是 |

### 1.3　策略报告表与 dev 补充

下表应用 P:174–196 的逐策略适用范围。R_swap 单列窗内精确期望及动作级份额；V-add、V-loso 只用 P4 的穷尽清单。依 P1:11–17，出手窗口域随系统而异时，各系统的条件均值保留其带，三系统平均只报点。若任一必需系统未定义，三系统平均记 NA。θ 相对平均 S0 损失仅作辅助背景。〔P1:13–15；I:19〕

**P7 的适用范围与带。** 调阈与固定 τ=0 的 H_cv、G_direct、P_del 及强制 G_direct 各列十一项中适用者。R_swap 仅列全窗期望 U、分量、三个动作级事件的窗内份额（结构零补 0 后三级等权），以及按逐窗期望收益算的第 6–8 项；可替换窗另列 U、oracle、regret、兑现比及分量。每个域列保留窗、录制、日；比值为同域均值之比，零分母计数记 NA；空条件域记 NA，已定义的零扩展量保留。〔P:175–192；P1:13–15；P2:18–25〕

不分层标量 U、适用分量、θ、regret、次指标收益以及 P7.8／7.9 条件均值和相应差值，各系统及共同支持三系统均值配名义 98.75% 城市分层学生化日带。B≡1，合并时先配对平均日贡献；五个预定层含未认证层，层不足依冻结规则记不可用。出手域因系统而异时沿用上段逐系统带／均值仅点规则。Oracle 标量依 A:259–263、A1:18–25，包括边界收益 D 与其绝对值、W 和精确随机期望。SD、比值、份额、相关、分层值、分位、集中度、去日范围及 B7/B8 仅点。〔P:176–177；P1:13–15；P2:18–25〕

| 项目 | 冻结出处（文件代号:行） | Wayformer 的处理 | 本模型标签前 |
|---|---|---|---|
| P7.1 U | P:179–180 | 同。全部窗口日等权，mm。 | 是 |
| P7.2 动作率 | P:181 | 同。原始窗数比与日等权动作指示均值。 | 是 |
| P7.3 regret、兑现比 | P:182 | 改。分别对本动作域的 H 或 Hdel，分母 0 记 NA。R_swap 限可替换窗报 regret，依 P2:25，仅 P7 全部窗口不报该项，B1 依 §1.2。 | 是 |
| P7.4 分量 | P:115–120,183 | 改。Del、F、F_excess 按臂报告。 | 是 |
| P7.5 有害／有益与尾部 | P:179,184,192；P2:25 | 五个适用策略报收益 <0、<−Δ_WF、>Δ_WF 的全窗日等权指示均值及出手窗原始份额。合并外折、出手窗等权，报第 7 型 1%、5%、10%、50%、90% 分位和最小值。R_swap 只报前述三个动作级窗内份额的全窗均值，不列出手窗份额、分位或最小值。 | 是 |
| P7.6 正贡献集中度 | P:185 | 同。前 1%、5%、10% 及不重拟合的逐日留一范围。 | 是 |
| P7.7 次指标 | P:186 | 同。相同动作在概率加权 ADE、minADE@6 下兑现。 | 是 |
| P7.8 两种窗口域 | P:187 | 改。全窗、可替换窗各用同域 oracle 和分母。 | 是 |
| P7.9 预测与实现 | P:188 | 同。MSE 两臂仅出手窗，预测均值、实现均值及差。 | 是 |
| P7.10 L 与速度档 | P:189；A:318–324 | 改。L 分档套用 §3 的开发集切点；速度用缓存值。 | 是 |
| P7.11 日级排序 | P:190；A:387–397 | 同。按第一轮 B11 的策略范围。 | 是 |
| P6 完整选择表 | P:154–170 | 同。全部候选 U 与动作率，最终非嵌套选择后 U 单列偏乐观。十二个阈值行保留重复；H_cv 无 T，并列按全窗 U 与日等权动作率判。 | 是 |
| 好动作宽度 | A2:4–7；PH:12–21；PH1:27–32 | 改。全动作分布、阈值份额与前二 gap，两个分母照原定义。报相对 gap、H≤m 数、f_pos=0 数；H>m 以可替换窗和全部窗分别作分母，各有原始比、日等权两列。列 f_pos、f_neg、f_mid、gap 与窗内 D 的 q10/q50/q90/q99；H>m 另列 f_90、f_50、n_90、n_50 及相对 gap。依 PH:14–20、PH1:23–32 列各量有效窗／日、三级均值及指定量的五数分布。 | 是 |
| 候选个数对齐 | PH:22–29；PH1:33–37；V:71 | 改。n 网格与随机流见第 3 节；共同支持和各自支持均列。与最优删除并列。共同及各自支持均列 H、W 两曲线；原生 J 三分位内也列两曲线、全菜单 H/W、窗数和日数，用原无放回抽法。未按 J 分层的共同 L≥32 总表另列全菜单 H、W。 | 是 |
| 最优动作拆解 | PH:31–42；PH1:39–43 | 改。最优动作的删除、补入两项零扩展后与 H̄ 对账；四种符号各列窗数、贡献和份额。列最佳删除槽与赢家换出槽相同数及份额。最佳行／列均值与零取大得 R、C，两种口径均报；仅在零扩展域报 R̄/H̄、C̄/H̄。赢家所在行／列的有符号均值只在 H>0 上报。 | 是 |
| 三指标交叉评价 | PH:43–48；PH1:44–49 | 同。同一所选动作在三个指标上分别兑现。五个动作选择（各指标最优、同模态最优、策略合法最优删除）×三指标，列非弃权与亏损窗数。 | 是 |
| 集中度 | PH:49–55；PH1:50–55 | 同。冻结的排序、支撑、去日计算。 | 是 |
| 极端个案核查 | PH:56–62；PH1:14,56–57 | 同。固定前 20、并列和查核对象，只核不剔除。 | 是 |
| 替换／删除／并集 | A3:10–13；PH3:11–20 | 改。含两种删除域。列两种正部差、按 m 的四类别、H−Hd 分布及两种删除域。四个 m 类别在可替换域／全窗全槽删除域各列分母、窗数、原始比例及日等权份额。 | 是 |
| 最坏替换分解 | PH3:22–37 | 改。换出、补入、修复／放大及行列参照。同时用最佳与最差删除行作修复／放大参照。列四个最差动作符号组各自窗数、对 W 的贡献和份额、最差删除槽一致性，以及截零的最差行／列损失、两种口径和与 W̄ 的均值之比。 | 是 |
| 次指标约束下的空间 | PH3:39–49；A7:15–18 | 改。本系统度量取值，所有原容差版本并列。九个约束×容差格逐格列收益、比与计数；CL155/158 另列三颗数值表，不作解释。〔A7:13–20〕 | 是 |
| S0 不确定性相关表 | A4:5–10；PH4:15–28 | 同。用本系统六模态算 u1–u5。只用种子 2（20261007）。 | 是 |
| S0 不确定性捕获曲线 | PH4:30–34 | 同。与 v0、L、实现 J 及贡献上限参照并列。只用种子 2（20261007）。对 H、W 各曲线并列随机排序期望捕获份额。 | 是 |
| S0 不确定性分层相关 | PH4:35 | 同。三档内相关。只用种子 2（20261007）。 | 是 |
| S0 不确定性条件均值 | PH4:37 | 改。u4、u1 五等分分别报告；m 用本模型种子 2 的 dev S0 日等权 Top-1 ADE 的 1%。只用种子 2（20261007）。 | 是 |
| 跨种子换出与换入排序 | A5:16–24；A6:10–15 | 同。各指定种子对在共同有限非退化支持报告 r_out、r_in、配对差及各自名义带、分布、L 分层和共同支持排除数。三对均列同表，另列三对各项登记均值的点平均。〔A6:13–18〕按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| 赢家处可加记账 | A5:26–37；A6:10–15；V:73 | 改。自身及指定种子对两方向分别列 μ、换出、换入、交互、L=1 五项与带，五项和与目标 Wayformer 独算的有向迁移或 H 对账至 10⁻⁹ mm。保留原日权与各表支持。〔A5:20–37；A6:12–16〕完整列六个迁移方向和三个自身核对，每窗全表最大值依同一弃权规则对账该种子的 H。按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| 非自车 R1 中心与覆盖表 | NE:55–85,93 | 改。每窗哈希最小的合格中心，无效不补抽；重建该中心 31 槽，核验身份及相同对象全集。R1 有中心 2,742、无中心 173 须对账，动作数按 K=31 重算。列指定模式成功、原生回退成功、两者都失败；后两类分失败字段。键或中心身份断言失败即停，先于回退。列合格中心数分布、L 分布及 T1 两种模式与失败数。〔NE:83–85,93〕按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| 非自车 oracle 主表 | NE:94–100 | 改。S0、H、Hdel、全槽删除、W、精确随机、相对比例、H_same。按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| 非自车全表可加性 | NE:101 | 改。只报指定的 R²、校正交互与换出／入平方和份额。SST=0 单列数，有效 L≥2 支持报三级均值、加权四分位。按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| 非自车种子对表 | NE:14,102–108,116 | 同。整个非自车实验仅用 20261007/08；列相同赢家窗数、双向迁移均值及其带、比值与目标侧拆分。在可替换窗／全有效窗各报配对 H Spearman，另报同窗动作秩 Spearman。包装器的 m 只作接口核对，不输出 m 分类。〔NE:102–108〕按 §1.3 绑定的 Wayformer 版本执行。 | 是 |
| 非自车涉及 ego 的动作 | NE:109–110 | 改。计数、赢家是否涉及 ego、排除这类动作的 H。分别列涉及 ego 的删除／替换动作数及各自赢家涉及 ego 的窗数，另报排除涉及 ego 的替换后 H。赢家分母分别为 H>0 以及 L≥1 且策略 Hdel>0 的窗。 | 是 |
| 非自车中心历史 | NE:111 | 同。21 帧是否全有效。各层报中心数与 H。 | 是 |
| 非自车中心速度 | NE:112 | 同。中心最后两帧差分，有效性不足归未知。各层报中心数、S0 与 H。 | 是 |
| 非自车与同窗 ego | NE:113–116 | 改。两侧重新聚合到抽中中心的有效共同窗；无非自车策略或 Δ 判读。同窗并列 S0、H、策略 Hdel、全槽 Hdel 及登记的相对量。〔NE:93–99,113〕 | 是 |
| A13 城市表 | A:240–241 | 同。四参数分别按登记城市。来源未认证组另列数量、贡献及限制。 | 是 |
| A13 连通块表 | A:240–241 | 同。按冻结图的块。 | 是 |
| A13 历史日期表 | A:241；R:322 | 同。日期曾见于 dev 或训练；独立于 O18 同城日期。 | 是 |
| A13 日收益分布 | A:242 | 同。中位数及双侧各截 ⌊0.05n_eff⌋ 日的均值。 | 是 |
| A13 影响最大五日 | A:243 | 同。按距均值绝对差降序，平手按车日键。五日各自的贡献逐日列出。 | 是 |
| A13 窗数及窗等权均值 | A:244 | 同。保留日等权主估计。 | 是 |
| A13 正收益份额 | A:245 | 同。按日、编号、日期分别统计。 | 是 |

非自车的共同覆盖和停止线照 NE:59–87,118–143：无合格中心、缓存无效、评分掩码不全依序排除不补抽；中心选择允许用资格字段，决策张量仍限历史。有效窗少于 2,400 或任一车日没有有效窗则停。历史文件的 K=14 动作总数不能作 K=31 的硬核对目标，要先按相同 R1 映射以无标签计数重建。结论只及两颗指定种子、该中心抽样和 oracle 层；不一致时把规律限回 ego。〔NE:116–125,145–149〕 两颗均须 batch 128、full store、highest 与确定性，已定的 ego 全输出留存方案不改此约定。逐日分原因列排除、有效窗／录制／日。R1 计数和有效总体两门逐项验收；动作键／账本头或断言不符也停。掩码预读前修复须按版本重测并重封，预读后发现错误停止报告，恢复须另裁、另版并取时间戳。〔NE:55,59–62,72–85,91–116,120–125〕

非自车动作实验在策略报告完成或策略阶段触发停止后开始。两颗限制只用于该实验，B6 基线用三颗正式 checkpoint。〔NE:12,14；A:326–331〕

For Wayformer, bind model-specific versions of every frozen program reused by this plan that fixes the AutoBot slot count, slot layout, swap count, L tiers, m or printed English, at the existing pre-read code-freeze points: (i) the cl131 toolkit constants and the modules that import them (`common.py:11–12`, `semantics.py`, `ledger.py`, `scoring.py`, `cache_build.py`, `native_rows.py`) and `s0_readonly_stats.sh`; (ii) the CL152 description, the CL168 transfer wrapper and reader, the CL169 store, and the CL172/CL176 additivity runner, sampler, readers and wrappers; (iii) the CL155, CL158 and CL160 post-hoc scripts and the CL169 wrappers; (iv) the CL137 writeback test and the CL143 T3 script; (v) the CL162 v1.1 policy pipeline and the CL173 label converter; (vi) the CL240/CL244/CL253/CL259/CL290 functions reused by the blind final fit and its entry under F2:23,28,87,102,126; (vii) the CL286 noise production, gates and analysis. Record the implementation and dependency SHA-256 values. Use 32 total slots including the target, 31 non-target slots on replaceable windows, one native row, one deletion per occupied slot, 31L ordered swaps, 31 policy-deletion rows, rank o/31 and rᵢ = 31 + place, 31-slot context means, 992 aligned N1b draws, the Wayformer development L cuts from §3, the m values from §3 and the signed Wayformer English of the signing table. Replace each model-specific AutoBot count assertion, including the 423 underfull windows, the 1,647,996 draws and the fold replaceable counts, by the corresponding Wayformer label-free count recorded before labels. Rebind model-specific digest assertions to the expected SHA-256 values of the corresponding Wayformer artifacts and verify them at the registered stages. Reconcile each input against its own Wayformer ledger and full-precision reference tables. Preserve the frozen action identities, tie and abstention rules, signed gains, aggregation, reporting domains, tolerances and failure branches, including the independent transfer and self checks. Where a frozen text requires the original code unchanged or only wrapped (A7:14, NE:40, P3:5, A6:17, NC:56, A:377), record this binding as a disclosed model substitution that changes no computation other than the listed constants. Rebind the per-seed scoring unlocks of F2:112 to this plan and the Wayformer seeds. Keep the non-ego wrapper threshold as an interface argument under NE:104.

原第一轮的 SR-error 只作开发探索（A:185–189；P:35），E-grad 推迟且无已冻结的执行定义（A:352）。跨架构迁移动作没有共同动作域，按 v0.2 不作跨架构动作迁移；若另作动作重定义须另行先登；同一架构内跨种子迁移仍按登记处理。

## 2　nuPlan 第二轮

本轮冻结的是 R 的留出问题。在 Wayformer 上直接指定 N6、S 和以下参照，不以本模型的 dev 收益重做六选一或更换特征族。冻结历史中曾比较、最后未进入该读数的 S⁺、T1、T2、偏移库及废止的挑战者没有留出席位。旧 dev 规格用于精确定义已绑定的臂；关闭后的实施边界见 R:9–15,197,203 和 X:52–59。

### 2.1　全 dev 终拟合、留出动作与对比

| 项目 | 冻结出处（文件代号:行） | Wayformer 的处理 | 本模型标签前 |
|---|---|---|---|
| C-med（P10 校准参照） | C:12–18；R:58–60；F2:28–30 | 同。用本系统可替换训练窗的有符号原生误差逐时逐坐标取中位数。空十分位回退同训练侧 P3，再空即停；应用到全体合格窗。 | 是 |
| N6(F0) | N:52–57；R:62,219–226；F2:29–35 | 改。本系统交叉排除残差上重拟 F0 岭、P10 层有向未中心化第一右奇异向量、幅度中位数；重选 α、κ、τ。 | 是 |
| S(F0) | S:73–79；R:64；F2:32–35 | 改。独立重拟 F0 岭及 α、λ、τ。先验 λr̂，伪目标 Y₀−λr̂，在 31L 菜单取首个最佳；过门把该动作相对原生的位移加到校准预测。 | 是 |
| N6-1se | R:123–125,207–211；F2:34 | 同。复用选中 N6 行零扩展 float64 窗增量，以 fsum 求录制均值，再以 fsum 对有窗录制求日均值；含全零日，按绑定的日索引递增组成连续 float64 向量。SE=float(np.std(day_means, ddof=1) / math.sqrt(m))。固定选中 α、κ，使用该原行 U*，在 U≥U*−SE 的原 12 行先取最低全窗日等权出手率，再最小编号，零附加容差。m<2 只令此臂及依赖量未定义。 | 是 |
| M1 | M:59；R:121；F2:34,49 | 同。固定本系统 N6 出手窗、步长，换全 r̂ 方向，g=0 保留 N6；无独立拟合。 | 是 |
| M2 | M:60；MF:36；R:121,324–335 | 同。固定本系统 N6 参数，以同 P3 其他车日的秩近邻供体 r̂ 对受体轴重过门；有限性、原索引、平手和 −1 弃权照 O19，标签前封存映射。 | 是 |
| P_diff | R:131–133,174–175；F2:83–91 | 改。每系统采用首份成功封存的 P_diff，训练中断按 §5 同种子从第 0 步重来，用本系统原生 J 学习难度；无 dev 表现、阈值搜索或择种。 | 是 |
| W-N6 系统级 | R:135–139 | 同。有限 P_diff 且有去门 N6 动作，在整批以难度降序匹配本系统 N6 的出手数。 | 是 |
| W-N6 录制内 | R:135–141 | 同。每段录制匹配本系统 N6 的名额。 | 是 |
| W-S 系统级 | R:135–139 | 改。同法取本系统 S 的有限去门赢家，整批匹配 S 名额。 | 是 |
| W-S 录制内 | R:135–141 | 改。只在该录制的 S 池内匹配。 | 是 |
| A-S | R:145 | 改。固定 S 自身出手窗，对本窗全部 31L 动作在校准基线上的收益取精确均值。 | 是 |
| N6 − C-med | R:29–36,70–76,99–105；X:226 | 同。主终点，双带，对 0 与 Δ 分别读。按合格日数报严格正日收益数，另报前列正贡献占全部正贡献的份额；零分母计数并记 NA。负责人已确认沿用 P7.6 及本节表后五条计算细节。AutoBot 开发期截尾另标历史。〔P:185；R:191–193；R1205:11,17,23–36；R1236:11,16〕 | 是 |
| S − N6 | R:70–76,99–105 | 同。关键次要，双带，对 0 与 Δ 分别读；保留混合弃权。 | 是 |
| S − C-med | R:72,115 | 同。描述，双带，分别对 0、Δ；同支撑上是前两差之和。 | 是 |
| N6-1se − C-med | R:34,40,207–211 | 同。O3 留出配对点、两种动作率与原网格号，无带。 | 是 |
| N6-1se − N6 | R:34,125–127,207–211 | 同。仅配对点，不据此换主臂。表注 “no band was specified for this contrast”。 | 是 |
| N6 − M1 | R:127,248–266 | 同。描述双带，仅对 0，固定表注。 | 是 |
| M2 − C-med | R:127,248,266–270 | 同。描述双带、固定表注，无方向句。 | 是 |
| N6 − W-N6（系统） | R:139,147 | 同。双带，整批干预次数相同。 | 是 |
| N6 − W-N6（录制） | R:141,147 | 同。双带，录制内匹配开窗率。 | 是 |
| S − W-S（系统） | R:139,147 | 同。双带，整批干预次数相同。 | 是 |
| S − W-S（录制） | R:141,147 | 同。双带，录制内匹配开窗率。 | 是 |
| S − A-S | R:145–147 | 同。双带，相同 S 门下选动作之差。 | 是 |
| N6 分配差 | R:141,337 | 同。W-N6 录制内减系统级，双带只对 0。 | 是 |
| S 分配差 | R:141,337 | 同。W-S 录制内减系统级，双带只对 0。 | 是 |
| C-med − S0 | R:238–244 | 同。点值与计数、原表注，条件句依原条件；不与 Δ 比。 | 是 |
| N6 − S0 | R:238–244 | 同。原生总收益背景；同支撑恒等式核对。 | 是 |
| S − S0 | R:238–244 | 同。原生总收益背景，无带。 | 是 |
| H_cv（第二轮） | R:68,173 | 改。第一轮自身封存的几何阈值，只描述。第一轮登记要求处同时部署固定 τ=0 版本，仍只描述。〔P:107,209；F2:103〕 | 是 |
| G_direct（第二轮） | R:68,173 | 改。第一轮自身封存的模型及阈值，只描述。相应第一轮报告另部署同一冻结拟合的强制 G_direct 诊断。〔P:113,209；F2:103〕 | 是 |
| P_del（第二轮） | R:35,68,173 | 改。第一轮自身封存的模型及阈值，只描述。原 θ 四参数族仍独立报告。 | 是 |

**留出 N6 诊断细节。** 负责人于 2026-11-21 12:36（UTC+08:00）确认以下五条，逐项照录 R1205:32–36，适用于 AutoBot 与 Wayformer。〔R1236:7,11,16,20–21〕

R:36 已定前列正贡献／全部正贡献及零分母；P7.6 给出具体步骤；X:226 已定逐系统后等权平均。A13 规定有效日与正收益日口径，无独立集中度定义，A:259 规定份额只报点。〔R:36,193；X:226；P:185；A:231–245,259〕

- 逐系统计算。把 P7.6 里的 U_w 换成该系统该窗的 gN = J(C-med) − J(N6)（弃权与不可替换窗为 0）；α_w 为该窗在“窗→录制→有合格窗的留出车日”三级等权聚合里的份量。c_w = α_w · max(gN_w, 0)，按 c_w 降序、并列按 window_id 的 UTF-8 字节序，取前 ⌈q × 合格评估窗口数⌉ 个，q = 1%、5%、10%，报告它们的 c_w 之和 ÷ 全部 c_w 之和；分母为 0 记 NA 并计数。
- 去掉任一合格车日后在其余车日上重算 gN 的三级均值（不重拟合、不重选），报告最小值与最大值。
- 改善日数：该系统日均 gN 严格大于 0 的合格车日数，分母为合格车日数。
- 三系统一行：三个系统各自数值的等权算术平均；任一系统为 NA 则该行 NA 并注明。只报点值，不设门槛，不进入任何判读。
- 这是对冻结文本已有指向的展开，不新增任何量。对 AutoBot，须在读留出集之前随外部时间戳推送。

弃权和结构零按已定义的冻结回退处理；连接后缺少必需损失仍按 R:29,58–60、X:226 保持总体、列原因及依赖量 NA。AutoBot 开发期截尾仅作历史披露。

### 2.2　难度、选择与覆盖表

| 项目 | 冻结出处（文件代号:行） | Wayformer 的处理 | 本模型标签前 |
|---|---|---|---|
| 总体及掩码表 | R:19,29–54,339–343 | 同。候选、部分有效排除、合格、可替换、无合格窗日，跨系统键对账。各城市逐列申请、建成、失败录制及原因，候选、合格、可替换窗、有效日与无评估窗日。 | 是 |
| O3 选择表 | R:40,207–211 | 同。N6 与 N6-1se 的原编号、有效天数、SE、两种动作率；区分选中 +∞ 与未定义。每系统报有序的两原格号，未定义的对应格留白、给 m 和原因；原始与日等权出手率皆保留。均值行按种子顺序并列三对 (N6, N6-1se) 编号及相应空位，不平均编号；列两臂各自相对 C-med 的收益和两口径动作率。m<2 时保留其他臂，不报该未定义臂的选中率，依赖的三系统量记 NA。 | 是 |
| O4 盲难度切点 | R:213–215；F2:102 | 改。各系统 P_diff 的有限可替换窗五分位及成员在接标签前封存；随之封存的五分位 × L 计数用 §3 的 Wayformer 开发切点 (0,c₁]、(c₁,c₂]、(c₂,+∞)，替换 F2:102 的 1–26、27–52、≥53。 | 是 |
| O5/O13 P_diff × L | R:43,217,274–284 | 改。L 档用 §3 的 Wayformer 开发切点，替换 R:149、R:284 的 1–26、27–52、≥53；各格与边际各量按自身支持；计数、J、H、校准、两臂动作率及两差，30 窗且 5 日才显示。 | 是 |
| O5/O13 实际 J × L | R:43,149,213–217,274–284 | 改。L 档同上行；唯一连接后算实际 J 分位，独立支撑和同列输出；不以 J 挑窗。 | 是 |
| O8 速度三档表 | R:44,232 | 同。全部合格窗含弃权与 L=0，缺速度单列，逐量套显示门。速度与难度表逐统计量列覆盖、未过显示门及缺失的格。 | 是 |
| O10 P_diff 排序精度 | R:45,236 | 同。每系统以接标签后的有限配对算 Spearman 再平均，常数／不足时 NA。分别列非有限分数和非有限 J 的排除数及窗／录制／日支持，须 30 窗且 5 日，任一必需系统不可用则平均亦 NA。 | 是 |
| O16 去门可用性 | R:41,314 | 同。空桶、投影不可用、恰零、有限非零四类，③/(③+④)、非空桶及 S 最佳分非有限数。计训练桶非空的窗；四类互斥，各给 n、n/N、日等权指示均值。±0 都归③，有限非零含次正规数归④；零占比以③+④为分母，S 非有限数用全 N。 | 是 |
| O19 供体使用 | R:42,324–335 | 同。无供体（含受体无效速度）、不同供体数、最大复用次数，含门前分配。 | 是 |
| 匹配缺口、分歧与交集 | R:39,135–143,337 | 同。名额零选空；不足则相应参照及其分配差 NA，不补窗；平手按 window_id UTF-8。每个参照对指定臂分别列分歧、交集和实际匹配名额，分歧分母为指定策略出手数，系统级／录制内参照交集分母为两者相等的匹配数；零分母 NA。各臂按其支持另列原始与日等权出手率。仅匹配所用难度非有限，排除该窗的对应使用，保留其他评分；另有必需量无效则走 R:58–60。 | 是 |
| 第二轮 B1 调整相关 | R:46,153,228–230 | 同。每对以两侧 H 秩回归两 J、L、v₀ 秩及截距；同窗残差 Pearson。 | 是 |
| 第二轮 B1 分格相关 | R:47,153 | 改。种子对平均 J 五分位 × §3 的 Wayformer L 三档内 H 秩相关，按有效格窗数加权；每格 30 窗，无 5 日门。 | 是 |
| O17 未调整对照 | R:46,153,316；R1157:7,11,21 | 审查方依负责人“第2、3件事如果你对你的建议有把握的话，那就照办”办理。原开发历史仅列 AutoBot 登记基准、原种子对次序、原支持和出处。Wayformer 填 “no corresponding development-history value”，开发 B3 仍单列。留出调整与未调整相关在完全相同的有限窗评估，每对列 n，各自独立判可用及 30 窗／5 日显示门，不算开发与留出差。 | 是 |
| 第二轮 B2 N6 出手难度 | R:48,155 | 同。实际 J 与 P_diff 两个分数分别算三级加权 ROC AUC，平分计半；一类权重为零则 NA。 | 是 |
| 第二轮 B2 S 出手难度 | R:48,155 | 同。以 S 出手为标签；每种分数独立有限支持。 | 是 |
| 第二轮 B3 H 与 J | R:49,157 | 同。逐系统可替换窗边际 Spearman。 | 是 |
| 第二轮 B3 H 与 L | R:49,157 | 改。逐系统 H 与本模型 L 的边际 Spearman。 | 是 |

**共同表头与读法。** 主点为 NA 也列合格日及录制数；关键次要独立判可用。点存在时分别登 R:78、80 各一次，三个系统及均值用有符号三位小数，依未舍入值取 R:95 的正／负／零后缀，只述这些录制。五项新增参照、速度／难度档和条件描述注明“AutoBot 开发后设计，Wayformer 事前指定”；B1／B3 注明源自未调整的开发期分析。〔R:15,29–54,76–95,147,153–157,191,232〕

**O4／O5／O13。** P_diff、原生 J 和种子对平均 J 的有限值各用第 7 型五分位，等号归低档，重复界保留空格，常数均入 Q1 标退化，无有限输入记 NA。难度×L 两表列每个五分位跨全部正 L 档、每个 L 档跨全部五分位两组边际。列盲封成员、连接后有限成员、排除（含 L=0）、各系统抑制格数及其窗／日覆盖。窗、录制、日计数及 J、H、C-med−S0、N6/S 各自原始与日等权出手率、N6−C-med、S−N6 各按所需字段独立取支持。每量每格及边际 ≥30 窗且 ≥5 日才展示，否则只列数，空支持 NA；同名三系统格全可展示才报均值。H 只作原生尺度，同域 S−C-med 已由两差相加，不另列。〔R:43–45,54,213–217,274–284〕

**O8／O10 与 B1–B3。** O8 每系统及摘要各速度层列窗、录制、日、原生 J、N6/S 各自两口径出手率、C-med−S0、N6−C-med、S−N6；含 L=0 及弃权，缺速度只列数，每量独立过 30 窗／5 日门。O10 分列盲封有限分与连接后有限配对。B1/O7/O17 计缺速度排除数，依截距、rank(Jₐ)、rank(Jᵦ)、rank(L)、rank(v₀) 顺序列保留／删除列、p、n。先留截距，常量列或投影残差平方和／中心化平方和 ≤10⁻¹⁰ 删列；n<p+2、任一响应恒定或残差零方差则调整值 NA。未调整值在相同窗独立判定。分格 B1 列分格前非有限排除、按原因列未纳入格数与窗数；<30 窗或 H 恒定者权重 0，无贡献格则 NA。B2 每臂×分数列纳入与排除；B3 每有限配对列 n，n<2 或任一变量恒定记 NA。B2／B3 均不套 O5 显示门。〔R:44–49,153–157,228–236,316〕

**O16／O19／O20。** 核四类之和=N，正分母且无事件报 0，零分母报 NA。无供体中另列受体速度无效数；过门前统计不同已分配供体数与最大复用数，无分配时两者都为 0。匹配请求数、可用数、短缺数在接标签前封存；表列选中数、实际评估数及两口径率，选择相同给精确零点及由此产生的日带退化。〔R:38–42,137–143,314,335–337〕

O1 在 nuPlan 排除 C-train；O2 是 S 的有限性规则，O6 是终拟合，O7 属调整相关，O9/O12/O15 是第 6 节的文字及缺带分支，O14 是 7b 凭据，O18 是下表的四个边际，O20 是两项分配差，O21 是单机重建。均以 R:201–343 的实际条款为准。

### 2.3　暴露检验

负责人于 2026-11-21 00:30 裁定：“不重训，只做不需要训练的那几层（历史普查、留出集按暴露分层），并在计划里写明重训层没有复现。没时间”。因此只复现历史普查和第四层留出分层及其登记的命中剔除；依据是时间与裁定，未用任何结果。共同观测、同日、同编号、同一路网的描述仍按 X 定义。〔Late:12,19,26；X:26–57,224–237〕

| 项目 | 冻结出处（文件代号:行） | Wayformer 的处理 | 本模型标签前 |
|---|---|---|---|
| 第一层 历史锚点普查 | X:41–44,61–73 | 复现。m0 用 Wayformer 实际训练名单（与 AutoBot 同一批记录的录制）；mX、mY 沿用 AutoBot 暴露重训的两张保留名单，只为与 AutoBot 普查同表，Wayformer 不训练这两臂。紧／宽各档及 X/Y/其余各块列不同命中训练录制数、命中／核实未命中／不可定的窗数、日数、两种总分母与占比（日分母 16/10/14）。按绝对时钟跨午夜查找并标异日期匹配；列 X 中 mX=1 及 Y 中 mY=1 的残余命中。名单归属与安全身份须核验，仅保存安全键。 | 是 |
| 第一层 dev 命中剔除 | X:44,65–73 | 不复现。剔除 m0 命中后需首对两模型的 J/H/Hdel，不能生成对应差值或覆盖对照。 | 是 |
| 第二层 M_X | X:94–116 | 不复现。不训练 M_X。 | 是 |
| 第二层 M_Y | X:94–116 | 不复现。不训练 M_Y，无配对样本／更新差或暴露比。 | 是 |
| 第二层 J 主域 | X:120–152 | 不复现。无配对 J、e_X、e_Y、e、δ、c、c−δ 或 D5 带。 | 是 |
| 第二层 H 主域 | X:126–152 | 不复现。无配对 H 六列或 D5 带。 | 是 |
| 第二层 Hdel 主域 | X:126–152 | 不复现。无策略合法 Hdel 六列或 D5 带。 | 是 |
| 已知城市敏感性 | X:153,155 | 不复现。无已知城市模型差与 13 日 c 的带。 | 是 |
| 未认证三日 | X:154 | 不复现。无未认证三日的模型差点值。 | 是 |
| 逐编号留一 | X:143,156 | 不复现。无逐编号留一对比。 | 是 |
| 逐日期留一 | X:143,157 | 不复现。无逐日期留一对比。 | 是 |
| 正式种子安慰剂 | X:158,161–167 | 不复现。不做 placebo，无 a_s 或三组 e_ij、δ_ij、c_ij。该安慰剂原可由三颗常规 checkpoint 的表计算，本计划依两层范围裁定排除。〔X:46,54,163–167；Late:12,19〕 | 是 |
| 首对／追加对及合并 | X:159,169–200 | 不复现。不做 T3，无首对半宽触发、追加对、四模型共同支持或合并精度结论。 | 是 |
| 第三层 选择器暴露 | X:55–57,214–218；R:161 | 不复现。原登记第三层即跳过，维持原处置。 | 是 |
| 第四层 编号在 dev | R:162,318–322；X:228–235 | 复现。按车日分别列见／未见侧。 | 是 |
| 第四层 编号在预测器训练 | R:162,318–322 | 复现。按本模型训练名单验证。 | 是 |
| 第四层 日期在 dev | R:162,318–322 | 复现。未知状态独立计数。 | 是 |
| 第四层 同城同日训练 | R:162,318–322；X:228–235 | 复现。仅认证同城；不能判定则未知。 | 是 |
| 四指标联合支持 | R:51,322 | 复现。各车日入一格，保留每个未知分量，仅计数。 | 是 |
| 紧档剔除敏感性 | R:52,162–165；X:237 | 复现。≤100 m 且 ≤10 s；同键剔除，重算 J、H、N6−C-med、S−N6，点与覆盖。 | 是 |
| 宽档剔除敏感性 | R:52,162–165；X:237 | 复现。≤300 m 且 ≤60 s；单独重算，不合并两档。 | 是 |

第四层先报合格全集，再按四标志各列 J、H、N6−C-med、S−N6 与 C-med−S0 背景；每侧 30 窗且 5 日才显示，两侧各至少两个相应单位且均可显示才列“未见−见过”。各侧及各联合格列唯一窗、录制、日、ID、日期数，各侧另列城市构成。单单位侧标明，仍独立显示过门的侧值，差值抑制。同城标志不能构造则该比较 NA。两档命中剔除各列原始、命中、不可判、保留四组窗／录制／日，剔除后重算权重并再验显示门。按审查方对负责人两层裁定的 7b 解释（Late:26），Wayformer 自己的 7b 只核此处保留的普查、分层准备及其余原定回执，不以 Wayformer 暴露重训、安慰剂或 T3 为门；AutoBot 自己的 7b 仍需其原重训及 T3 回执。〔R:51–52,159–165,177–179,292–295,318–322；X:224–237；Late:12,19,26〕

### 2.4　噪声对照（nuPlan dev）

负责人原话“噪声对照必做，要做足”。依审查方对实验范围的补充（Late:27），三颗正式 checkpoint 均须完成 N1 四幅、N1b 四幅、N2 两幅、方案 C、全部零幅核对及正幅封存；nuPlan 的 Open 8 已关闭。此处实验编号与残差修正臂分别依各自规格。〔Late:13,20,27；NC:28–61；NC1:15–22；NC3:33–43〕

| 项目 | 冻结出处（文件代号:行） | Wayformer 的处理 | 本模型标签前 |
|---|---|---|---|
| N1 单对象平移 | NC:28–42,44–49 | 改。每占用非 ego 槽 L 次，每窗 31L 次；δ=0.1/0.3/1.0/3.0 m。 | 是 |
| N1b 全对象平移 | NC:43–49 | 改。每次 31 个独立方向、每窗同样 31L 次，联合位移模长 √31·δ；与单对象保留同一搜索次数。 | 是 |
| N1/N1b 搜索曲线 | NC:44–49；NC1:38–43 | 同。每幅 P、ρ、均匀抽取平均收益、最坏损失、P 与 H 秩相关，系统均值仅点。 | 是 |
| 固定 U32 对照 | NC:49；NC2:7–15；R0121:9,14,18 | 改。在固定 L≥32 窗，N1 每槽取抽次 0…31，N1b 取头 992 次；复用同种子同支持的 CL155 系列 200 抽 H^(32)，不重算。候选数六行比较也固定在 L≥32 的共同支持。 | 是 |
| N2 重测 | NC:51–61 | 改。ε=0.01/0.1 m；占用及外部每对象每窗唯一向量，重走全部原生、删除、替换。 | 是 |
| N2 保留／稳定性表 | NC:56–61；NC3:33–41 | 同。原赢家在扰动菜单兑现／扰动 H 均值、H/H′ 秩相关、窗内 D/D′ 秩相关、同赢家份额、原生误差变化。 | 是 |
| N2 入向迁移参照 T、S | NC:93–95；NC3:33–43 | 改。T 是另两颗原赢家对本颗的两项有向迁移比均值；S=(R(0.1 m)−T)/(1−T)。 | 是 |
| 方案 C 扰动目标 T′、S′ | NC3:35–45 | 改。两原来源在同扰动目标同键兑现；以 H̄′ 为分母，S′=(R−T′)/(1−T′)，两幅均列 T′、S′ 与带，H̄′/H̄ 仅点。 | 是 |
| 搜索读法 | NC3:9–29 | 改。六带齐全才判；先任一方法三颗下界均 >0.50，再两方法三颗上界均 ≤0.20，否则仅数值。高分支点名合格方法，列另一方法各颗比值与带。固定 U32 及较大幅度无措辞门槛。31L、√31 用文末已签句。 | 是 |
| 重测读法 | NC3:31–79 | 改。零幅逐位一致且三颗 R(0.01)≥R(0.1) 后，0.1 m 上任一已定义 S/S′ 上界 <0 优先，仅按见证输出原诊断句；否则六带下界均 ≥0.80、均 ≥0.50、均含 0 且上界 ≤0.20 依次，余下仅数值。缺数不能借用另一来源。 | 是 |

随机流用 PCG64/SeedSequence [20261117,实验号,幅度序号,窗序号]，N1/N1b/N2 的实验号为 1/3/2，窗序号按全部评估 window_id 的 UTF-8 字节序从零编号，同窗同抽次跨 checkpoint 配对。P 核对全部零幅输入抽取；R 将零幅生产的每行与原生参照对齐，查全部 6×60 xy、报模态概率最大差，轨迹最大差 >1e−4 m 须查明，>1e−3 m 或 Top-1 改变不通过。V 对 N2 零幅全部动作逐位核对。T 核每一实际正幅输入改动，U 独立重算各正幅随机向量；K 核全套键经过装批、存储、读回，含最后不满批。用构造轨迹和 S0 伪真值核对打分；所有正幅预测在读取噪声真值前逐文件取 SHA 封存。按种子 N1/N1b 共一次，N2 两幅各两次，三颗共 15 次。〔NC:28–34；NC1:15–22,26–32,45–50；NC3:33–43〕

均值用城市分层、学生化的名义 98.75% 日级带。比值用同一批 10,000 次配对日重抽（20261021）逐抽重算分子、分母、两入向比及归一化量，再取线性百分位 .00625/.99375。必需抽次比无定义则对应带 NA，保留可用点及独立量；H̄′=0 的实测核实按 nuPlan 包装停止，T′=1 时 S′ 无定义。跨窗 P 对 H、H 对 H′ 秩相关仅点；窗内 D 对 D′ 给有定义窗的均值及动作不足、任一侧常数的排除数。赢家一致率分母含全部可替换窗，同时弃权不计分子；原生误差绝对变化包括 L=0 的全部可评分窗。N2 报 R 与 1−R，区分可列的迁移参照差值与登记归一化端点 S、S′。〔NC:32–34,55–61；NC1:38–43；NC3:35–43〕

**生成与验收。** 只平移指定对象有效历史 xy、obj_trajs_pos 与 obj_trajs_last_pos 的 xy，掩码、地图、地图掩码、预测目标索引、ego、无效帧及其余字段保持原值。角度、三角函数、坐标加法以 float64 计算，写回时转回源 dtype。N1 先槽后抽次，N1b 先抽次后槽；各用本种子账本 batch、实际尾批、不跨窗、不加陪同行。N2 先占用槽后 cand_ids，同一对象向量跨动作复用，按正式账本的动作顺序与分批重放。N1/N1b 对原 S0 算收益，结构零补 0；N2 每个 D′ 对本颗本幅 S0′ 算。冻结代码前 P/T/U/K/R/V、构造轨迹及伪真值须通过：以 S0 作伪真值时原生误差 0、动作收益均 ≤0。T 核每一正幅输入及每窗始末两次 S0 缓存摘要；K 核全批次往返及 32／992 前缀。R 依前述调查线／失败线记录。〔NC:28–35,39–61；NC1:15–32；NC2:7–15〕CL286 的生产、门与读数按 §1.3 绑定的 Wayformer 版本执行。

**N2 表与判读。** For each seed and amplitude, use the Wayformer-bound CL152 description to produce the perturbed table, including mean H′ and mean policy-legal Hdel′. Use the Wayformer-bound CL168 wrapper and reader specified in §1.3. Report the original-to-perturbed direction with the original seed ID as source and the corresponding perturbed ID as target (for example, `20261006` and `20261006-eps0`). Bind the two actions tables, two windows tables, their four expected SHA-256 values and the respective T1_B1 tables. A missing required action key is an integrity failure. T 的两个原来源比在目标原账本上各除 H̄，T′ 的两个原来源比在目标扰动账本上各除 H̄′。每幅列 R、T′、S′ 及其带和仅点 H̄′/H̄；仅 0.1 m 产生不带撇的 S。零分母只使依赖点／抽次无定义；一条必需抽次无定义即使该量带 NA；实测 H̄′=0 按包装停止。所有噪声汇总的三种子算术均值只报点。N2 前提失败或缺失则停止判读并调查；通过后按种子次序、同颗先 S 后 S′，逐一输出上限 <0 的见证，即使其他带缺失。无负见证且所需带不全只列数。〔NC:55–61；NC1:38–43；NC3:33–79〕

**十五次读取与存储。** 每颗一次共享进程为 N1/N1b 的四幅打分；每颗每幅 N2 两个进程依次作标准评分、CL152 描述，逐次登记，合计 3+3×2×2=15。原 checkpoint 与账本只读；241 保存标准评分表、跨种子逐窗表（含逐窗／动作 ADE 标量），桌面只留聚合量。真值坐标、逐帧误差向量、稀疏格分位不落盘。任何接真值后改码须披露偏离、并列两套结果。受限输出如变更主机须明载处置；243 的提前建缓存裁定仅及训练缓存。〔NC1:22,45–50；NC3:79；Late:14,21〕

**nuPlan 噪声预测的历史归属。** These are the originally attributed AutoBot forecasts. For Wayformer they are historical benchmarks only. 负责人原话“nuPlan 噪声对照的那批预测只在Autobot上面做，我觉得不算 Wayformer 的事前预测。”下表十项只保留原作者、区间及缺项。审查方与 Codex 的逐种子区间、Fable 的三颗均值区间和相对实测均值的单颗 1.3 倍核对，均属 AutoBot 原登记。Wayformer 不计算命中数。〔NC:65–82；NC3:85,91；R1157:11,16,25〕

| 项目 | 冻结出处（文件代号:行） | Wayformer 的处理 | 本模型标签前 |
|---|---|---|---|
| ρ(0.1 m) | NC:69,82 | AutoBot 历史。审查方 ≤ 0.15；Codex 0.04 [0.012, 0.10]；Fable 0.03 [0.01, 0.08]。 | 仅列历史 |
| ρ(0.3 m) | NC:70,82 | AutoBot 历史。审查方 ≤ 0.30；Codex 0.10 [0.035, 0.22]；Fable 0.07 [0.03, 0.15]。 | 仅列历史 |
| ρ(1.0 m) | NC:71,82 | AutoBot 历史。审查方 ≤ 0.60；Codex 0.25 [0.10, 0.46]；Fable 0.15 [0.07, 0.28]。 | 仅列历史 |
| ρ(3.0 m) | NC:72,82 | AutoBot 历史。审查方 未写；Codex 0.42 [0.19, 0.72]；Fable 0.30 [0.15, 0.50]。 | 仅列历史 |
| ρ(δ) 随 δ 不减 | NC:73,82 | AutoBot 历史。审查方 成立；Codex 隐含；Fable 隐含。 | 仅列历史 |
| R(0.01 m) | NC:74,82 | AutoBot 历史。审查方 ≥ 0.95；Codex 0.99 [0.969, 0.999]；Fable 0.985 [0.96, 0.995]。 | 仅列历史 |
| R(0.1 m) | NC:75,82 | AutoBot 历史。审查方 ≥ 0.85；Codex 0.93 [0.83, 0.98]；Fable 0.90 [0.80, 0.96]。 | 仅列历史 |
| 窗内 D 与 D′ 的 Spearman 均值，ε = 0.1 m | NC:76,82 | AutoBot 历史。审查方 ≥ 0.80；Codex 0.88 [0.72, 0.96]；Fable 0.80 [0.62, 0.93]。 | 仅列历史 |
| 最优替换相同的窗口占比，ε = 0.1 m | NC:77,82 | AutoBot 历史。审查方 未写；Codex 0.51 [0.31, 0.70]；Fable 0.55 [0.35, 0.75]。 | 仅列历史 |
| ρ_b(0.1 m)（N1b） | NC:78,82 | AutoBot 历史。审查方 0.10 [0.04, 0.25]（v0.3 新写）；Codex 未问；Fable 未问。 | 仅列历史 |

## 3　模型取值、无标签来源与重拟合

“无标签”只指推导形状、计数或切点时所能用的输入。Δ、偏差表、残差轴及选中的阈值均依赖真实误差；能先固定的是它们的算法。切分、额度、文件身份、门及真实输出适配须先核对。取值有分歧者以第 7 节为准。

| 常数或拟合物 | AutoBot → Wayformer 及执行规则 | 取值来源（标签状态） |
|---|---|---|
| 对象预算与原生地图 | AutoBot K=14／总槽 15 → Wayformer 31／32（目标单独计）；地图按正式 Wayformer 配置，range 100、384 条路、每条 30 点。 | 模型配置 CFG:7,32–38；RD:37–39,159。 |
| 动作身份与 N,L | 1–14→1–31，n_occ 为实际占用数；历史合法候选决定 L；正常截断时 L=max(0,N−31)，N>31 才可替换。先删压紧再补最后占用槽；o 升序、候选 ID UTF-8 升序，正最大并列取首，最大≤0 弃权。 | 历史与键，逐窗登记；V:40–45,64；A:92–100；A1:14–17；P:48–52。 |
| 动作数与结构零 | 每窗账本 1 条原生、n_occ 条实际删除、31L 条替换。仅 N>31（L>0）有 31 条策略删除训练行、合法 P_del 及同门均匀均值。满 31 槽但 L=0 仍弃权，该窗对 θ1、θ2 的贡献及策略 Hdel 为 0。全槽参照取所有占用槽。 | 7a 按实际键独立枚举；A:152–166,269–282,361–365；P:42,48,115–120；V:41–45。 |
| rank / ctx | o/31；rᵢ=31+外部距离名次，其余除以 N 的相对名次及 N/100、L/100 不变。外部排名先排锚帧有效候选（距离再 ID 字节），再排无效候选（只按 ID 字节）。候选账本顺序与距离名次分别构造；ctx=31 槽 h 的均值 16 列＋ego 差分速率和路径长。 | 可替换窗决策时历史；P:63–90；F2:23。 |
| G_direct / P_del | 先绑定三颗共用的一份仅历史特征表与日折表，ID 只用于排序与连接。核对各折的日／录制／全窗数，重算 K=31 可替换数；锚帧 ego 无效、必需特征非有限或训练权重和为零即停。每次回归按日→录制→全窗的份量平分本窗动作，在全训练表归一；保存派生种子与训练表摘要。〔P:48–59,84–94,124–135〕111=5+64+18+24；43=3+16+18+6，不随 K 增加。按 K=31 重建列清单和每槽跨 i 逐位相同检查。每次拟合用本系统训练表权重重算标准化和常数掩码（SD<1e−6，截 ±10）；真实收益训练网络，不搬权重。 | 形状由历史列定义，拟合数值由训练支持；P:84–94,124–134。 |
| 原生输出与六模式 | 配置 num_modes=6，仍为 minADE@6。ego 账本留存完整六模态输出（每动作 6×60×5、六模态概率及 Top-1 身份）。原生轨迹 [B,6,T,5]，取前 30 帧 xy，模式概率用原生 logits 经一次 softmax 后的 [B,6]；取首个最高，保留原序，不把 logits 当概率、不二次 softmax。标签前入口只用历史张量，等价核对绕开含真值的 loss 路径。 | CFG:7；OUT:34–35,145–155,160–185；F2:23,28；A1:27；R0121:10,14,18。 |
| F0 / P_diff | F0=36：18 ctx、N/100、L/100、缓存锚点 v₀、各系统自身 15 个 S0 摘要。六概率用存储序，前二差 1，Top-1 在 1/2/3 s 的 xy 共 6，3 s 六终点横纵总体 SD 共 2。P_diff 只取前 20；不同于额外缓存 v₀，也不用后 15 列。 | 本系统无标签 S0、历史；F2:21–24；CC:46–56。 |
| L 三档 | Open 3 已关闭。审查方依负责人“第2、3件事如果你对你的建议有把握的话，那就照办”写定算法。标签前固定同一段代码，先在 AutoBot 可替换 dev 窗的正 L 无标签计数上复现切点 26、52 及三档窗数 837／818／800，任一不符即停止报告，不换算法。本计划未执行该检查。对 Wayformer 相应正 L 按窗等权取 Hyndman–Fan 第 7 型 p=1/3、2/3 分位数；打分前记录未取整的 c₁、c₂。L=0 单列，正档为 (0,c₁]、(c₁,c₂]、(c₂,+∞)，等号入低档，重界时中档为空。无正 L 则列可替换窗 0、正切点及正档未定义。B5、B7 和留出表沿用同一对开发切点。 | A:164,320,347；V:46；R:149,284；R0121:9,18；R1157:7,11,19–20。 |
| 速度与难度 | P3 v₀<0.5、[0.5,5)、≥5 m/s 不变；P10 为训练侧可替换窗窗等权线性十分位，等号入高层；C-med 回退 P3。P_diff 五分位仅留出有限盲分数，实际 J/双系统 J 分位在唯一接标签后；R 的等号归低档。 | 历史锚点速度、模型输出、标签后三类出处不同；F2:29；R:213–217,232。 |
| Δ、m 与训练侧误差 | Δ_WF = 0.01 × 三颗登记的 Wayformer 系统（20261006、20261007、20261008）各自 dev 原生 S0 Top-1 ADE 日等权均值的算术平均，单位 mm。必须在查看任何 Wayformer 策略收益前锁定，比较用全精度，展示用三位小数。依 A7 与 PH3 作模型替换，补充分析主 m 取 Wayformer 20261007 同口径基线的 1%，辅 m 取各自种子的 1%；CL158(c) 两个容差各取本颗对应次指标 S0 日等权均值的 1%。原暴露 T3 的精度参照映射为 Δ_WF；§2.3 已裁定不复现重训层，本模型不计算 T3 半宽或触发追加。Wayformer 自车跨种子 CL168 运行及 N2 包装的 `--m-mm` 均取上述主 m（Wayformer 20261007 同口径基线的 1%），CL168 表 4 第 2 项按此 m 报告；非自车仍按 NE:104 只作接口核对。 | V:54–56；A:73；R:25,95；A7:15–18；PH3:39–49；X:173；Late:12,19；R0121:8,18。 |
| 第一轮拟合与网格 | 按城市的 vehicle-day 哈希轮转五折，未认证层单独保留。P5 网络 LN→64→32→1，SiLU、MSE、目标 /100、两回归臂每步 8192 行、AdamW FP32、无梯度裁剪；T={1000,3000,10000}。阈值原序 +∞，ρ=.01,.02,.05,.10,.15,.25,.35,.50,.75,1（最后为−∞），0。第 7 型，严格 >τ，不打散并列。Umax−U≤1e−6 mm 后低日等权率、小 T、小编号。保留所有重复行；无有限分时全弃权。 | 选择候选不依赖本次标签，T* 与数值 τ 依本系统内层 OOF 收益；P:40,122–168；P2:7–9,26–27。 |
| 第一轮预算与候选数对齐 | B8 的 1、5、10、⌈5%M⌉、⌈10%M⌉、⌈25%M⌉ 以 M=31L；B7 E-add 未抽格按定义截断去重，P8 报告保留六个预算标签。CL155 n={1,2,4,8,16,32}，每窗每 n 无放回抽 n 候选 200 次，全部 31 个 o。固定随机流 [20261113,155,窗口序号,n]；六行的共同支持固定 L≥32；各自支持表仍用 L≥n。噪声 U32 复用固定 L≥32 同支持行。 | A:337–356；P2:20–22；PH:22–29；NC2:9–15；V:71；R0121:9,14,18。 |
| 第二轮岭与门槛 | α={0.1,10,10³,10⁵,10⁷}；κ={0.05,0.1,0.2,0.3,0.5,0.75,1}；λ={0.1,0.2,0.3,0.5,0.7,1,1.5,2}。每组合原 12 门，N6 420 行，S 480 行。先 U 容差 1e−6 mm，再小 κ 或 λ、大 α、低动作率、小编号。空分数时 12 行均 +∞。 | 网格与平手固定；各系统各家族独立选，数值来自本模型；N:52–57；S:73–79；F2:29–35。 |
| 第二轮拟合物 | P10 各层中位轨迹 30×2、九切点、P3 后备、占用标记；同排除集用训练窗交叉校准残差，F0 岭在共同索引顺序的训练行以 float64 计算列均值和总体 SD，仅保留计算值 SD>0 的列；舍弃列的安全除数为 1，每次应用均将其标准化值置零。每个岭独立保存列均值、安全除数、保留掩码、60 维目标均值及 36×60 系数；N6 层轴和幅度、S 独立 α/λ。N6-1se 只改阈值，M1/M2 只继承已选本系统 N6。 | 误差由本系统 dev 授权生成；绝非无标签常数。F2:28–35,41–53；R:58–66,121–125。 |
| P_diff 单独拟合 | 20 列每可替换窗一行，目标 J/100；全窗三级份额先确定，保留后一次归一，无 1/(31L)。每系统只用首份成功封存的拟合，中断按 §5 披露，100s+55，LN→64→32→1、MSE、AdamW lr=.001、8192 行有放回、3000 步，无搜索／裁剪。 | 输入为决策时历史；标准化、掩码与权重为本系统 dev 拟合物。F2:83–91；R:131–133。 |
| 数值门与名义带 | T5 重复前向轨迹≤1e−5 m、分差≤1e−6、Top-1 相同；置换／批次翻转≤1e−3 m 且 Top-1 相同。评估 highest、确定性。概率加权用存储概率，和偏离 1 超过 1e−6 即停。nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0。各读数保留其登记水平与单位。 | 规则固定；本模型重新验收，不以另一模型通过替代。A:79–81,133–143；A1:27；X:122。 |
| 训练预算、运行身份 | nuPlan 100→150 epoch，最后一轮，原生 AdamW eps=1e−4、OneCycleLR max_lr=2e−4，按 epoch 步进，pct_start=.02，div_factor=100，final_div_factor=10。换本模型 checkpoint、配置／缓存／工具／列／账本摘要。数据构建的无标签试跑报告实测显存后、训练启动前锁定 batch、精度及训练主机；workers 等设置见 Open 5；训练精度与评估 highest 分开。 | G2:7–9；V:55–58；RD:48–66；OUT:187–193。 |

## 5　冻结、拟合、封存及读取的先后

| 节点 | 准入条件与交付 | 依据 |
|---|---|---|
| 两条共同截止线 | 科学细节与逐字措辞已由负责人确认；其中 Late:26–28、WFReview:202、R0049:30 的审查方解释与提议，以及 §2.3 将安慰剂归入排除范围的读法，在原记录中为待确认，由负责人批准本文件确切字节时一并采纳，批准记录逐项列出。依登记（V:6）已对冻结候选 v1.0（`e8c0ab09…`）完成跨模型族复审（`cl457_plan_candidate_gate/CROSS_FAMILY_REVIEW_WAYFORMER_PLAN_CANDIDATE.md`）；各 MUST 项的处置写入修订记录，改后全文对候选稿的差异经核对后，由负责人批准确切字节并将摘要推送至外部时间戳仓库。保留版本、时间、SHA。nuPlan 的签署不得等到 AutoBot 留出揭示之后；本模型计划也须早于首个正式 Wayformer 标签。另保留 AutoBot 放行所需的第三模型方案回执。 | V:6,14,92；H2:7–11；A:85–88；R:179,286–292；SCOPE:25–28；D:5–9 |
| 训练 H5 的三个门 | ① 原开工时点是 AutoBot 三颗 dev 打分、可加性与策略阶段全部完成。② 原 PROT §2.6 要求完成长期保留及逐项获准删除旧 train H5 才建下一模型缓存。负责人 2026-11-21 00:30 原话“批准提前建数据，243上磁盘空间更多，可以建在243，到时候服务器之间互传也方便”；现准在 243 提前建。依审查方关于并存及采样的解释（Late:28），允许与仍用于 AutoBot 重训的 H5 并存。偏离仅限缓存时序，采样不变；不授权删除原件或提前训练。Wayformer 活动 train+dev H5 ≤2.25 TB、243 `/mnt/disk1` 空闲 ≥4.00 TB（十进制）。③ 全量生产前须新做固定样本门，292 个训练身份逐项相同、8/8 个场景 SDC→ego 映射一致。开建前按原构建身份核清 batch 0006 两副本，不凭目录推断。CL441 是摸底，训练主机另裁。AutoBot 暴露重训及 T3 只门控其 7b，不门控本计划冻结、建缓存或正式训练。 | H1:6–13；H2:7–11；RD:40–41,80,204；V:90–95；R:161,177,179,292–295；Survey:14–15,105–110；Gate:27–39；Late:14,21,28 |
| nuPlan 训练及标签前验收 | 逐种子使用固定末 epoch，核对 H5 身份、相同锚点、无标签 S0／动作身份、列与折表、压紧及置换测试。7a 计算 K=31 的逐窗计数和数据依赖常数；依 §3 已裁定的 L 算法及其复现门记录无标签数值。依访问门在 matched 作 F3，再按登记打分、T6、描述、基线 Δ、一次策略运行。7a 分全部、原缓存与补齐窗列 n、零 L 份额、L 中位数／90 分位／最大及满槽名义动作总数；对账原生／删除／替换实际数、未满槽、满槽无候选、N=0、锚帧无效候选、逐日窗数与零 L 覆盖。测速或账本前向前锁确定性测速名单 SHA。固定 H5 样本验收不证明训练与评估 ego 预处理等同。各颗 oracle 描述可按登记查看并记录；三颗全部到齐才选阈值、B* 和冻结策略。真实 Δ 在任何策略收益前确定，显式传给已登记真实标签入口。 | V:55–64,90–96；A:74–86,369–383；P:38–55；P3:3–8；A:145–166,426,438–439；P:38–44 |
| nuPlan 开发阶段 | 本系统分别运行 P5/P6 的五折嵌套 OOF。每次标准化、训练、选门及报告均在相应排除集；生成最终策略时才以 40 天五折分数选 T*、数值 τ，再全 dev 拟合。策略真实标签前，以合成输入通过特征、训练、选择、报告全流程并冻结入口、分析代码与列哈希。重跑前记录原因、保留旧输出。V-add／V-loso 单列 dev 诊断、逐日 U 配对差及失败记录。〔P:38–44；P4:17–20,33,38–44〕非自车另按 NE:127–136，掩码预读即第一次真值访问。 | P:145–170,207–209；P4:17–20；NE:11–14 |
| 暴露与放行 | 按 §2.3 完成历史普查、准备四项暴露标志和两种命中键；保存裁定及覆盖。依审查方的 7b 解释（Late:26），Wayformer 自己的 7b 不等待 M_X、M_Y、placebo 或 T3。原 AutoBot 释放仍按 X 的独立记录。 | Late:12,19,26；X:52–57,224–237；R:161,177,292–295 |
| nuPlan 全 dev 盲终拟合 | 40 天不重开 dev 比较。每系统用逐折校准排除集对全部候选取得一次折外分，选择后以全量重拟 C-med、独立的 N6/S 岭、层参数，封存各臂数值 τ 及原编号、状态、特征、权重、参照和分析代码。P_diff 每系统只用首份成功封存的结果，中断依下文重启并披露，不看 dev 精度或输出。外部只见退出状态、哈希、规定的五折计数、P10→P3 回退数、非有限标志及 m；所有选中值、全弃权标志和候选表现私封。 | R:66,131–133,173–175,219–226；F2:26–60,83–91；X:225 |
| nuPlan 唯一留出读 | 自己的 7b 逐项核实 D2、模型方案、§2.3 保留的暴露项目及其余回执，明载批准人与绑定摘要。批准前不列、不读 confirmation；sealed 始终封闭。换机时先按登记核对 dev 子集身份；7b 批准前据允许的无标签计数或允许输入的估算登记完整六模态账本容量预算；需受保护构建才能取得的计数留在批准后，批准后在一机重建同一 243 段，独立逐键比对与全 30 帧掩码核验。无标签前向；先封存动作、参照选择、难度分及切点/格子、M2 供体图、匹配名额缺口、共同键、四标志与两套历史命中键，之后唯一接标签。先全集再边际／剔除表。连接后必需损失非有限保留分母，受影响对比 NA，不重读。 | R:19–29,58–60,159–165,286–302,339–343；F2:93–106；R0121:10,14,18 |

**7b 的十三项回执。** 每项列工件、日期及 SHA-256（R:288–300）。第 1–12 项供批准，第 13 项记录批准本身。

1. 独立登记的冻结版本、摘要及修订日志。
2. D2 执行及审定。
3. 盲终拟合与无标签套用入口的版本／SHA，各系统 N6、S 分存的拟合物及许可日志。选中数值 τ（含 +∞）、原编号及未定义 N6-1se 的空字段等在受保护进程内核验，公开回执只含许可字段。
4. 各 P_diff 封存件与未读 dev 输出声明。
5. checkpoint 摘要与独立计划揭盲前锁定的凭据。AutoBot 的第三模型及暴露重训所需 WOMD 第三种子按其原回执；本计划依 nuPlan 单独登记及两层暴露裁定执行。〔R:161,292；X:54；Late:12,19,26；R0049:13,24〕
6. 启封前须补办的登记及办理情况。
7. 暴露设计版本／SHA、历史普查、四指标和命中剔除准备；重训、安慰剂、T3 及原跳过层逐项注明范围处置。
8. 全六模态账本保留项目及批准前预算，区分允许输入的估算与批准后实数。
9. 绑定独立枚举器、时间网格／场景配置、键序列化、独立比较器、写入器、机器及输入清单摘要，含换机 dev 子集与字节不一致处置。
10. 日带薄调用层版本／SHA、分析代码摘要和合成数据端到端凭据。
11. 绑定并记录先后顺序：批准、受保护构建与键／掩码核验、无标签前向与账本、各分数／动作／参照／切点／供体图及摘要、封存、唯一接标签。
12. 批准前未读、未列 confirmation 数据或结果的声明。
13. 批准人、时间及确切批准摘要集合。

**批准后的构建与核验。** 一台机器按整场景处理所有中心与对象，仅 SDC 享移动豁免；原条件适用的非 ego 车辆移动 <2 m 排除，恰好 2 m 通过。记录主机、CPU、软件、写入器和输入摘要。独立枚举器从获批录制与冻结配置导出预期录制／锚点时间／轨迹键，双方查重复，双向比对遗漏／多余、核全部 30 位评分掩码，前向前交比较器回执。只向决策进程投影许可字段；各城报 §2.2 的请求、建成、失败及窗日覆盖，无替补录制。完整构建可按登记在同机续跑；连接前构建故障停止记录，修复后同机整份重建。唯一连接后维持总体和分母，披露故障。〔R:339–343；F2:95–104〕

**盲终拟合回执（v0.2）。** 每系统、每个实际必需的（校准表键，窗口）P10 查找只计一次 miss，复用不重复计，两层皆空在赋值前停止，不为计数额外探测；启动前绑定不完整执行的编码。部署进程内完成拟合并读回实际序列化交接件，将数值 τ、原格号、独立 α、继承参数和 N6-1se 的 SE 或 null／状态、m、原因与选中行及拟合物逐一核对。带日期的 SHA 同时覆盖数值和解释元数据。7b 核被验证入口版本、整体状态及完整摘要。O2 依负责人“O2 封存边界就按照你的建议来”已定：进程边界，封存后去掉读权限，摘要推送时间戳，论文照实写“封存后未打开”。〔F2:29–30,54–62,128–130,156,164；Lead:8,13〕

文件大小、存在性、发布时间、回执时间、监督进程的状态及时间、失败输出均受同一可读边界约束。逐次将实际真值访问（含中断）记入只追加日志；绑定字段来源、可见性及可能识别结果的摘要如何发布，与尚有效的 CL286 预检协调快照。旧加载器的路径切换、返回对象、比较专用 exit 4 和失败目录／文件均须关闭；真值摘要相等性、内存计数、逐窗分数及 hook 比较留在进程内。封住置换伙伴、子集大小、子集外指示、空白浮点值语义、模型与标准化器、快照、索引、预测、强制动作、得分向量、选中 U 及其导出／哈希。替身测试须实际走交接件读回与外部可观察输出检查。〔F2:62,68–71,73,76,101,114–118,128–130,136,156,165〕

**盲终拟合中断与重启（O4 已裁定）。** (a) 读标签前未开始拟合且绑定相同，可首次真实启动；(d) 复用身份匹配且完整有效的 P_diff 封存件。读过标签后、封存成功前失败，允许重启，不设次数上限；P_diff 训练中途发生中断，用同一种子从第 0 步重来。负责人裁定的五个条件逐字如下。〔R0049:11–12,17–23；F2:169–174〕

> 只在退出状态非成功时重启，绝不因为某个可读字段的取值而重启；
>
> 第一份封存成功的结果即为定案；
>
> 未封存的部分输出不读、直接删除；
>
> 每次启动都记入访问记录，并在论文里计数；
>
> 真实拟合之前，先在替身标签上启动两次，两次的输出摘要须逐位相同。

发生过中断时，论文不得无条件写“每系统拟合一次”，必须披露中断及重启。审查方建议的披露句如下（R0049:30），随本文件确切字节签署；s、k 按实际系统及中断启动次数填写。〔R0049:11,17,30〕

> One P_diff fit per system was completed, sealed and used (fixed seed, 3,000 steps, no search). For system s, k launches were interrupted and restarted from step 0 under a ruling timestamped before the first launch; no output of an interrupted launch was read or kept.

**盲终拟合修复（已裁定）。** 负责人于 2026-11-21 12:05 确认“同意你的盲终拟合的修复规则”。操作者看不到失败阶段，未封存退出沿用同一重启流程、原冻结代码、输入和绑定。只许不改变任何数值运算、经复审并在替身标签上演练过的修复；只有改数值运算才能修好时，该系统记为失败。首次真实启动前随外部时间戳推送。〔R0049:17–23,26–31；R0121:20–23；R1205:7,11,16〕

## 6　读法与逐字措辞

第一轮保留 v0.2 第 6 节五行。下表为可写范围，均不设数值新线；两模型配对的是评估窗口，研究不做跨模型检验。〔V:18–21,78–88〕

| 项目 | 冻结出处（文件代号:行） | Wayformer 的处理 | 本模型标签前 |
|---|---|---|---|
| θ 同向且对各自 0、Δ 的位置相同 | V:84 | 同。写“在第二个架构上观测到同方向的结果”。 | 是 |
| θ 同向但对 Δ 的位置不同 | V:85 | 同。两结果并列，写明大小不同。 | 是 |
| θ 方向相反 | V:86 | 同。写“结论依赖模型”，主结论收窄到 AutoBot。 | 是 |
| H、W、可加性、候选对齐 | V:87 | 改。并列 K 与可替换份额；不以绝对 H 大小比较架构。 | 是 |
| 最低可用性门失败 | V:88 | 同。报告失败，该 checkpoint 不作 headroom 科学解读，重训另登。 | 是 |
| 第二轮点读数 | R:21–25,72–80,95,99 | 同。先报有合格窗的留出车日实现均值，按未舍入的 g 严格比较；分别报告每系统，均值不选优。点值 NA 只述原因。 | 是 |
| 两带外且同侧 | R:84–95,115 | 同。各自对原规定参照只述其在两带上／下方。 | 是 |
| 只在日级带外 | R:90–93,115 | 同。只在独立车日假设下分开，聚类尺度上未分出。 | 是 |
| 在两带内 | R:90–93,115 | 同。两带均未分出；端点相等算在内。 | 是 |
| 只在聚类带外 | R:90–93,115 | 同。新增对比只述位置；θ 另列实际两个 SE，仅当聚类 SE 严格较小时才用冻结原句，否则披露偏离。 | 是 |
| 单带与缺带 | R:113–117,304–312 | 同。点有限仅一带时列其名称、两端、另一方法与原因和固定句；两带皆缺列两原因。θ 的三项零方差可给 [g,g] 并标注，新增双带量不借此回退。 | 是 |
| O11 原生参照读法 | R:238–244 | 同。校准背景及触发条件逐字依文末逐句签署表及 R:242 的三系统触发条件。 | 是 |
| O12 N6−M1 读法 | R:248–266 | 同。两带外同侧用对应方向句；其余两带齐全时为未定，仅情形 ii、iv 附规定位置；两带欠缺依 O15。 | 是 |
| O12 M2−C-med 读法 | R:266–270 | 同。无方向句，供体映射条件及门重施的固定表注始终保留。 | 是 |
| 五项参照与分配差读法 | R:139–147,337 | 同。前者依五项各自较宽带约束，含零／跨零未定；后者各只对 0，不延伸到 Δ。 | 是 |
| 暴露读法 | R:318–322；X:224–237；Late:12,19,26 | 只解释历史普查、留出观察性边际及其命中剔除，保留支持和未知状态。重训层无模型比较或因果结论。 | 是 |

**冻结措辞。** R:3 已确认英文。nuPlan 新增 12 项双带与原 θ 共用名义 98.75%，按 R:99–117 的目录、索引、退化与回退逐项报告。文末逐句签署表区分 11:57 已签六句与12:36 已签七项英文。〔Rev:43,84；R:76–95,238–270,304–312；NC3:11–29,43–71；A:214–215；R1236:11,15〕

**日带与完整性。** 每个 θ 以三颗系统各一次、共同支持逐日平均另一次调用日带；每次新建 PCG64(20261021)，B≡1。十二项新增双带对比另建单一签名目录，三系统均值先平均同日配对贡献。未定义效应和空支持不占索引；其余不同的完整 (city, vehicle_day) 有序签名按 R:105 去重排序，同一新流依次分配索引束并记 SHA，后续日带不可用仍保留分配。核身份、城市、形状、种子、次数。缺预定层、层仅一日、SE 非正／非有限或必需重抽无效按 R:107 报原因、实现返回的无效抽次数及有限点。完整性错误在连接前停，连接后保持分母、该效应及依赖均值 NA，独立量保留。O3 点对比在目录外。〔R:101–109〕

**聚类带与回退。** 有效 ID、日期各至少 2 个且点有限，各修正分量须有限非负。V=V_ID+V_日期−V_车日，各分量用自身 G/(G−1)，t 分位 .99375，自由度 min(有效 ID 数,有效日期数)−1。V>0 用原值；V≤0 精确比较，取三个分量最大值，正值回退计次。最大值为 0 时仅 θ 用 [g,g] 并另计零宽回退；新增对比聚类带不可用。打印单带名称、端点、缺带方法／原因与 R:304–312 原句。原单带及仅点项目维持其原范围。〔R:111–117,304–312〕

R:90–93 的四个位置句保留冻结原文；填 Δ 时均使用文末已签的 Wayformer 图例。R:264 的表注即使点值或带缺失也须列出。NC3:15、21 的登载条件仍按 §2.4，后一句仅在 N1b 单独达到高分支时附上。A:214–215 的模拟披露全文如下；发表时仅在首句前加文末已签的历史来源标注，其余各句保持原文。

> In a pre-specified simulation using the observed 243-day incidence structure, the registered procedure's estimated family non-coverage was below the pre-set 0.0646 review line in all six tested independent-residual scenarios. In the h = 0, normal-residual date-only series, estimates were 0.0610 at rho_date = 0.05 and 0.0755 at 0.10, with larger values at 0.20 and 0.40. Thus 0.05 was the largest tested date-only correlation that met the review rule. In the corresponding token-only series, the smallest positive correlation tested, 0.02, already exceeded the line, with estimated non-coverage 0.0940. These findings describe tested scenarios, not established correlation thresholds or a validated joint tolerance region. The dependence model used additive Gaussian shared date and token components, giving equal pairwise residual covariance to days sharing each grouping factor, with the specified idiosyncratic error distributions. The h = 0 scenarios removed fixed-mean heterogeneity as a potential source of interval inflation; they served as the intended worst-case benchmark, but were not proved least favorable beyond the modeled scenarios. Each estimate used 2,000 simulated datasets; its Monte Carlo standard error is about 0.005 near non-coverage 0.05 and depends on the estimated rate. The review line allows simulation tolerance above 0.05. Passing it neither establishes 95% family coverage nor validates the model for the observed gains. These results do not authorize formal inference.

R:78、80 在本模型保留 “three-second”、三系统复数及所有三颗数值。R:86、90–93 位置句和符号后缀按原条件；R:244 只在三系统 C-med−S0 均值有限且 ≤0 时附原句。O12 低误差句 R:252 填正 g，高误差句 R:256 填绝对值，未定句 R:260 填有符号值，仅情形 ii、iv 附规定位置。每个 M2 行均带 R:270；O15 的 R:304–312 逐字取原句。NC3:27 的三颗低分支亦需六带齐；N2 先按 §2.4 的顺序判谓词，再使用 NC3:47,49,55,61,67 的原句，缺数照原分支。原文适用前提照旧。NC3 §IV 的五项披露与 EA 的两段方法措辞使用文末 12:36 已签文本；NC3:45 是原实验英文的批准。

## 7　Open

唯一待裁事项为训练主机与运行设置。在数据构建的无标签试跑报告实测资源后、正式训练前锁定。

| 待裁事项 | 依据（file:line） | 待确认内容及期限 |
|---|---|---|
| 5　主机与训练设置（Q6） | RULINGS_2026-11-20_2343_wayformer_scope_and_host.md:13–29；WAYFORMER_READINESS.md:21–23,55–66,204–215；RULINGS_2026-11-14_1422_wayformer_timing_seed_host.md:9–13；WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md:111；Survey:14–15,105–110；Gate:27–39；Late:14,21,28 | 候选 243 或 139，各为共享单卡 32 GB；CL441 摸底已完成，两机当时空余显存均低于 28.5 GB 的估算，训练主机和排期仍待裁。上游 batch 128 的先验峰值约 28.5 GB；按原设置、协商整卡时段，或以事先固定的无标签资源试验比较 64/128、训练数值精度与共卡条件。数据构建的无标签试跑报告实测显存后、训练启动前，锁定训练主机、批量和精度（吞吐／显存不能用策略收益筛选）。需签实际 train/eval batch、精度与 matmul、workers、累积／更新、OOM/恢复、占卡时段；核定顺序 A 重放或身份映射等 R6 方案、缓存重写／直接写、按已定空间上限执行、限速、dev H5 开训前或训练时建、无验证与保存配置、代码和环境绑定。150 epoch、末轮、原生调度已定。提前在 243 建缓存已裁，见 §5。 |

实施绑定按各自期限完成：CL286 若在固定日志摘要的预检期，按其权限安排日志先后或更新受影响凭据；7b 须绑定独立枚举、配置、序列化和比较器、单机身份、换机时 dev 子集摘要及不匹配处置、保留预算与受限读取证据。〔F2:114–118,165,167；R:185,295–302,339–343〕


## Source register

文件相对工作区根目录。行号从 1 起，SHA-256 对应原始字节。

| 代号 | 相对路径 | SHA-256 |
|---|---|---|
| D | `cl442_gate_review_and_wayformer_scope/DISPATCH_CODEX_DRAFT_WAYFORMER_PLAN_v0_3.md` | `51bf9e90ee56770927add1aa8c8d61f35a33e47a64b32416d6f8a123cc5f4ce9` |
| V | `cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md` | `ac4365c715d394b55473c610d5906bf0a12449d476ae7fbed93942781aefb3af` |
| R | `cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` | `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87` |
| X | `cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md` | `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e` |
| P | `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` | `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de` |
| SCOPE | `cl442_gate_review_and_wayformer_scope/RULINGS_2026-11-20_2343_wayformer_scope_and_host.md` | `b4c9f110741dac6814429adda2e20dc68fc56bec2e39248fbc8901b77fd8b9f8` |
| RD | `cl122_wayformer_readiness/WAYFORMER_READINESS.md` | `266310f73f71158b04e23667260baad9596aefff73b7d1f46201473fb2f635df` |
| A | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` |
| C | `cl244_correction_cheap_spi_ensemble/SPEC_CL244_v1_0.md` | `7f650e9e23de709365d67adcc71a42c640774f0272698237896576a18c1862ef` |
| S | `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md` | `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154` |
| N | `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md` | `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254` |
| M | `cl290_own_swap_override/DESIGN_CL290_v0_1.md` | `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665` |
| MF | `cl290_own_swap_override/part1/CODE_FREEZE_CL290_PART1.md` | `0006e0828c2e0a6b34de891f27db62c8e99e4a0309687653c00d578ed5a4efd3` |
| NC | `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` | `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79` |
| NC1 | `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` | `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89` |
| NC2 | `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md` | `9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820` |
| NC3 | `cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` | `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504` |
| CFG | `readonly_consumer_binding_20261026/originals/project/unitraj/configs/method/wayformer.yaml` | `eecbb0074d3f350124cc1a65ef099a9e240811d51b2cde0ca6538dd49d214392` |
| OUT | `readonly_consumer_binding_20261026/originals/project/unitraj/models/wayformer/wayformer.py` | `98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873` |
| A1 | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md` | `7f8aeb9bd1519902ea5d4b4f8ef50aab18bbf718db987b44a7fd5a20507448c5` |
| A2 | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_02.md` | `ad6966a2ae49eb361e8337bb2922a3b31b9960b60e595b8013e57caff2993d78` |
| A3 | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_03.md` | `ebd3ebacc8c15b4f418ac2288bebbc4a3a5708e79f819253c4d37818409ee39b` |
| A4 | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_04.md` | `bcb6868e8cf5b4910b6877f5102c14807a08bd5855754dc106783972ac7494b6` |
| A5 | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_05.md` | `ee328110028539bb990c8b8a0f80e653db92c9a123360d21bc3a77c5d795b18c` |
| A6 | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_06.md` | `a4c6ea02658b71235dac9a874181b68ae86903753c13e86f16faae764adaf3d0` |
| A7 | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_07.md` | `8f00ad6a0e77a5be47fd512528b25ee9255aae13ee75ae1ccde355e8763c233f` |
| P1 | `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md` | `1deccd58c35c40fbef5b0b2b7773e4364b2e58c0907cc89255fd68250c220712` |
| P2 | `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md` | `6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef` |
| P3 | `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_03.md` | `91b49f3fae24d45244e84081b9c1c92606e8081bc49ca2ad10c1601dd22bb31f` |
| P4 | `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md` | `68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc` |
| G2 | `cl192_wayformer_plan/RULINGS_2026-11-14_1950_q1_q2.md` | `c931fb75f0ea4ac834d8d999ca536ae83d267ce7f6bdedee317e0f8219129043` |
| G3 | `cl192_wayformer_plan/RULINGS_2026-11-14_1952_q1_seed_extension.md` | `8fb565e7215c7ec9e11f999d447591169cff638cc567cebd5aa785d7d423f800` |
| H1 | `cl122_wayformer_readiness/RULINGS_2026-11-14_1422_wayformer_timing_seed_host.md` | `224f929dab2081250ef4b0721601d20fb336ef0e54b9f0982ae28d2624b59051` |
| H2 | `cl122_wayformer_readiness/RULINGS_2026-11-14_1443_addendum6_and_done_definition.md` | `b586b45e3e4edccccb42da688cad13ff912fbcca9345a00dd3e10e5dbc098e60` |
| NE | `cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v1_0_FROZEN.md` | `6343be4b68d2ec1cb2f15b830696eecf3bd70bf83b98e1ec17f9ca331159027b` |
| PH | `cl155_seed2_posthoc_analyses/PROMPT_CL155_seed2_posthoc_analyses.md` | `1fe0f4abfb5b9c99fa618be5ed74aca4a237d77382d14d53dffd53232e3b324f` |
| PH1 | `cl155_seed2_posthoc_analyses/PROMPT_CL155_SUPPLEMENT_01.md` | `499b7b9cd3bfd356b482b254631a83d96ba752bb9cb57480e7b51f6a7cdc1a77` |
| PH3 | `cl158_seed2_posthoc_round2/PROMPT_CL158_seed2_posthoc_round2.md` | `354fc75b0d4806e346b8f6799fdc171b47d3ccc41531643766f1be42026c0d1d` |
| PH4 | `cl160_seed2_uncertainty_vs_headroom/PROMPT_CL160_uncertainty_vs_headroom.md` | `377fe5a5d5813da7cc3eba569fbffe617f4a55f2a4ab09bda95ab085acac26a1` |
| CC | `cl244_correction_cheap_spi_ensemble/code/cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` |
| I | `plan_2026-10-31_first_training/F1_SPEC_v1.md` | `ece4f5c3ad3d80915e44f498bada5e1872fc3b500ce5ebddb3e7ffaef61fd9e0` |
| F2 | `cl439_heldout_blind_final_fit/out/SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md` | `032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252` |
| Lead | `cl445_gate_spec_v0_2_survey_wayformer_plan/RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md` | `e0eae715be6c04c318774fdafc783b5bcae4b465e93cd7230dc099cb7af25e82` |
| Gate | `cl445_gate_spec_v0_2_survey_wayformer_plan/GATE_RECORD_SPEC_V0_2_SURVEY_WAYFORMER_PLAN.md` | `52c3f77b6d4eadecc15ea2f823cb7556d202d6b4ebf14eabdc6d70be000b9f9b` |
| Rev | `cl445_gate_spec_v0_2_survey_wayformer_plan/REVIEW_WAYFORMER_PLAN_v0_3.md` | `fcf3f28a049549d715230854ca63de09d120be9419431634df10d32e922a6887` |
| Late | `cl446_round34_reading_and_wayformer_rulings/RULINGS_2026-11-21_0030_wayformer_seeds_exposure_noise_build.md` | `b065cd2c8d33b14d90b4ad6200c4188e3cc458c683ba2e3ab593df12ec7b3ca7` |
| Survey | `cl441_wayformer_host_survey/REPORT_CL441.md` | `3587145f267fa02ae3c8a5c64d7a5e91e01fe78edfeabfd7e168e841e526b686` |
| R0049 | `cl448_rulings_o4_reader_supplement_blind_fit/RULINGS_2026-11-21_0049_o4_and_womd_module.md` | `2b6b0194814f12a18696693cd648e102a0168c838f65c5fc992e3289b5a353b3` |
| R0121 | `cl450_wayformer_v0_5_and_cl417_restart/RULINGS_2026-11-21_0121_wayformer_open_2_3_6.md` | `3fb42e1aeb3f61205d297435426b68e5a136d71a812cb1289b1058ee9b5c1bfa` |
| EA | `cl107_formal_v3/EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md` | `b27ba361dce24d04375ddc6dac1f629b1d5e730bdffd9b6d5cd1d66ec7b4985c` |
| ADD | `cl124_ba_repo_additivity/ADDITIVITY_SPEC_DRAFT.md` | `7075d23c99cb925e6d6256375e07ae070d854652c57b8ac3ae4cb4933b03141b` |
| PROT | `cl148_timestamp_push2/verify/protocol/STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md` | `63919e86d353643e068c37bd4b0a5892890331a50936ed382feedd30cdedd283` |
| WFReview | `cl452_final_reviews/REVIEW_WAYFORMER_PLAN_NUPLAN_v0_5.md` | `817a9a9d0e8b149aca770e13e584ef54510956ea9800459ff4a8cf6bfa6bfa2e` |
| R1157 | `cl453_reviews_gate_and_rulings/RULINGS_2026-11-21_1157_wayformer_sentences_L_O17_forecasts.md` | `faf9d8d6d2ef460a5ffb394109db8173b7ac9a7bfb2fa652af8c95857d5c4171` |
| R1205 | `cl454_rulings_seeds_repair_concentration/RULINGS_2026-11-21_1205_seeds_repair_concentration.md` | `bae538331834042b0b4ad3468225bbea87882bf6d61289d33835333396bb0416` |
| R1236 | `cl456_plan_freeze_candidate/RULINGS_2026-11-21_1236_seven_sentences_and_concentration.md` | `b40a4322fd08ac0b45f6ec3b4ae6058e00ff815cdce0ca7ca0f25af457b2aba9` |
| DEV | `cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md` | `39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146` |
| CL447 | `cl447_wayformer_train_h5_build/REPORT_CL447.md` | `1c56db7d01d1526d7af5d994f87e50281ddfddb9514616b68d716b21783afc37` |

## 逐句签署表

负责人于 2026-11-21 11:57（UTC+08:00）裁定“6句英文都签”。前六行逐字保留 v0.5 的获签文本及原使用条件。第 7–13 行由负责人于 2026-11-21 12:36（UTC+08:00）全部签署；原 AutoBot 批准仅适用于原文。〔R1157:11,15；WFReview:124–147；R1236:7,11,15〕

| 冻结出处（file:line） | 冻结原句 | Wayformer 文本 | 替换原因 | 状态 |
|---|---|---|---|---|
| HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md:95 | Δ = 3.185 mm (1% of development native error; an operational reference, not a practical-effect threshold) | Δ = {d} mm (1% of Wayformer development native error; an operational reference, not a practical-effect threshold) | 3.185 mm 来自 AutoBot；{d} 须填 Wayformer 三颗开发集基线所定的值。 | 已签 · 2026-11-21 11:57（UTC+08:00） |
| HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md:240 | Native-relative totals are context; the former endpoint on these quantities was withdrawn. On identical support N6 − S0 = (N6 − C-med) + (C-med − S0). | Native-relative totals are context; the former AutoBot endpoint on these quantities was withdrawn. On identical support N6 − S0 = (N6 − C-med) + (C-med − S0). | 撤回的是 AutoBot 的旧终点，须指明归属。 | 已签 · 2026-11-21 11:57（UTC+08:00） |
| HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md:264 | Descriptive; N6 was the largest of six development variants, and this is not a test of the axis restriction. | Descriptive. N6 was selected from six variants during AutoBot development and specified in advance for Wayformer. This comparison does not test the axis restriction. | 六选一发生在 AutoBot 开发阶段，Wayformer 事前指定 N6。 | 已签 · 2026-11-21 11:57（UTC+08:00） |
| NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md:15 | For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits). | For each of the three checkpoints, the best of 31L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits). | Wayformer 的每窗平移次数为 31L。 | 已签 · 2026-11-21 11:57（UTC+08:00） |
| NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md:21 | If only N1b qualifies as high, its √14-larger displacement prevents attributing the contrast to direction count. | If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count. | Wayformer 同时平移 31 个对象，合位移系数为 √31。 | 已签 · 2026-11-21 11:57（UTC+08:00） |
| REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:215 | In a pre-specified simulation using the observed 243-day incidence structure, the registered procedure's estimated family non-coverage was below the pre-set 0.0646 review line in all six tested independent-residual scenarios. | AutoBot registration, pre-specified simulation: In a pre-specified simulation using the observed 243-day incidence structure, the registered procedure's estimated family non-coverage was below the pre-set 0.0646 review line in all six tested independent-residual scenarios. | 须标明该模拟来自 AutoBot 历史登记，后续披露句逐字保留。 | 已签 · 2026-11-21 11:57（UTC+08:00） |
| NC3:85 | The packet requested one forecast per quantity. Codex’s intervals apply to individual seeds and Fable’s to the arithmetic mean of three, with a separate factor-of-1.3 check against the observed mean. Hit counts use those respective populations. | In the original AutoBot forecast packet, Codex supplied individual-seed intervals and Fable supplied intervals for the mean of three seeds, with a separate factor-of-1.3 check against the observed mean. For Wayformer these are historical benchmarks only. No Wayformer hit tally is computed. | 原委托对象、作者、命中总体均属 AutoBot。 | 已签 · 2026-11-21 12:36（UTC+08:00）〔R1236:11,15〕 |
| NC3:91 | The median candidate-bearing window had 38 candidates, and available development measurements included a 0.499 mm median seed-1 winner gap and legal deletion gains of 27.71 and 32.27 mm on seeds 1 and 2. The slot-order check observed no Top-1 changes under its own intervention. The original forecasts apply to N1 and N2, while N1b has a separate reviewer forecast, the same draw count and √14 times N1’s joint displacement at equal per-object amplitude. | The development measurements and slot-order check reported in the original forecast disclosure concern AutoBot. The N1 and N2 forecasts and the separate reviewer forecast for N1b apply only to AutoBot. In Wayformer, N1b uses the same draw count as N1 and √31 times its joint displacement at equal per-object amplitude. | 原观测及全部预测属 AutoBot；联合位移按 31 槽。 | 已签 · 2026-11-21 12:36（UTC+08:00）〔R1236:11,15〕 |
| NC3:97 | The action digest covers the four object arrays, including the trajectory mask. The map, map mask and prediction-target index require separate checks. Codex selected full N2 replay, and Fable prescribed it when the digest lacks complete model-input coverage. | The action digest covers the four object arrays, including the trajectory mask. Check the map, map mask and prediction-target index separately. Full N2 replay follows the frozen AutoBot control design. | 保留摘要边界及复放规则，原作者决策归属历史。 | 已签 · 2026-11-21 12:36（UTC+08:00）〔R1236:11,15〕 |
| NC3:103 | The tagged round trip includes later and partial batches because row permutations can change the candidate-count-matched maxima. Prefix fixtures check the first 32 draws per slot for N1 and the first 448 draws per window for N1b. | The tagged round trip includes later and partial batches because row permutations can change the candidate-count-matched maxima. Prefix fixtures check the first 32 draws per slot for N1 and the first 992 draws per window for N1b. | 固定前缀为 31×32=992。 | 已签 · 2026-11-21 12:36（UTC+08:00）〔R1236:11,15〕 |
| NC3:109 | The earlier highest-precision batch-position check on an intermediate checkpoint reached about 0.19 mm, and Stage 2 records a 0.187 mm batch-flip bound. An exceedance of 0.1 mm requires investigation before freeze. The changed-batch pass criterion remains at most 1 mm with identical Top-1. | The earlier batch-position and batch-flip measurements belong to AutoBot. For Wayformer, an exceedance of 0.1 mm requires investigation before freeze. The changed-batch pass criterion remains at most 1 mm with identical Top-1. | 既有实测来自 AutoBot，两条调查及通过条件沿用。 | 已签 · 2026-11-21 12:36（UTC+08:00）〔R1236:11,15〕 |
| EA:16–18 | For each window, define worst loss as<br>\(L_w=\max_{a\in\mathcal A_w\cup\{\mathrm{abstain}\}}[\ell_w(a)-\ell_w(S_0)]\),<br>using the same admissible actions and loss metric as oracle headroom. Aggregate to \(L_d\) using the same window weighting as \(H_d\). Retain structural-zero windows/days. Report paired day-level \(H_d,L_d\), missingness and action-set coverage, and a prespecified Spearman correlation using average ranks for ties; report undefined correlation when either variable is constant. Failed/missing evaluations are not converted to zero. This analysis is descriptive only, with no gate, threshold or confirmatory use. | For each window, define worst loss as<br>\(W_w=\max_{a\in\mathcal A_w\cup\{\mathrm{abstain}\}}[\ell_w(a)-\ell_w(S_0)]\),<br>using the same admissible actions and loss metric as oracle headroom. Aggregate to \(W_d\) using the same window weighting as \(H_d\). Retain structural-zero windows/days. Report paired day-level \(H_d,W_d\), missingness and action-set coverage, and a prespecified Spearman correlation using average ranks for ties; report undefined correlation when either variable is constant. Failed/missing evaluations are not converted to zero. This analysis is descriptive only, with no gate, threshold or confirmatory use. | 依 A:175–183 统一最坏损失的窗／日记号。 | 已签 · 2026-11-21 12:36（UTC+08:00）〔R1236:11,15〕 |
| EA:34 | The OOF grouping unit is vehicle-day. All windows and all action rows from one vehicle-day belong to one fold; no action-level or window-level random split is permitted. Every required inner/outer split respects this grouping. OOF predictions for a day come from models and fitted preprocessing that excluded that day. Threshold selection, precision screening and positive-control calculations use the prespecified day-weighted OOF procedure and frozen fold assignment. Before use, validation must assert group disjointness and absence of held-out-day leakage. | The OOF grouping unit is vehicle-day. All windows and all action rows from one vehicle-day belong to one fold; no action-level or window-level random split is permitted. Every required inner/outer split respects this grouping. OOF predictions for a day come from models and fitted preprocessing that excluded that day. Threshold selection and positive-control calculations use the prespecified day-weighted OOF procedure and frozen fold assignment. Precision screening is inactive. Before use, validation must assert group disjointness and absence of held-out-day leakage. | 保留按车日分折的要求，依 A:89,212,409–411 标明精度筛选停用。 | 已签 · 2026-11-21 12:36（UTC+08:00）〔R1236:11,15〕 |
| R0049:30 | One P_diff fit per system was completed, sealed and used (fixed seed, 3,000 steps, no search). For system s, k launches were interrupted and restarted from step 0 under a ruling timestamped before the first launch; no output of an interrupted launch was read or kept. | One P_diff fit per system was completed, sealed and used (fixed seed, 3,000 steps, no search). For system s, k launches were interrupted and restarted from step 0 under a ruling timestamped before the first launch; no output of an interrupted launch was read or kept. | 审查方提出的中断披露句，发生中断时按实填入 s、k。 | signed with the approval of this file's exact bytes |
"""241 only, operator must first verify owner signature over the complete dossier.
No signature, release, unlock or reservation is generated by this program."""
import sys,os,hashlib,json,socket,re,importlib.metadata as md
from pathlib import Path as P
BASE=P('/home/thsxw/cl788/wf1302b')
RUNTIME={'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}
def need(ok):
 if not ok:raise ValueError('refused')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
 need(re.fullmatch('[0-9a-f]{64}',h) and p.resolve()==p)
 b=p.read_bytes()
 need(sha(b)==h)
 return b
def check(b,release,unlock,d,seed):
 need(b['mode']=='real' and b['system']==seed and b['labels']['kind']=='real' and b['runtime']==RUNTIME)
 need(unlock['seed']==seed and unlock['purpose']=='scoring' and unlock['registration_sha256']==d['plan'])
 need(release==dict(schema='cl449-release-v1',system=seed,binding_sha256=d['binding'],code_manifest_sha256=d['manifest'],phrase='RELEASE-CL449-BLIND-FIT:%d:%s'%(seed,d['binding'])))
def main():
 need(len(sys.argv)==4 and sys.flags.isolated and sys.flags.no_site and not sys.flags.optimize)
 seed=int(sys.argv[1])
 need(seed in [20261006,20261007,20261008] and socket.gethostname()=='newslab-server-241')
 need(P(__file__).resolve()==BASE/'launch241.py')
 t=json.loads(read(BASE/'sign.json',sys.argv[2]))
 read(BASE/'launch241.py',t['launcher'])
 d=t['systems'][str(seed)]
 exe,ver,h=t['python']
 need(exe==sys.executable and sys.version==ver)
 read(P(exe).resolve(),h)
 packages=[]
 lib=P(exe).parent.parent/'lib/python3.10/site-packages'
 for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
  need(dist._path.resolve().is_relative_to(P(exe).parent.parent))
  r=dist._path/'RECORD'
  packages.append([dist.metadata['Name'],dist.version,sha(r.read_bytes()) if r.is_file() else None])
 need(packages==t['packages'])
 code=BASE/'code'
 binding=BASE/('%d.json'%seed)
 b=json.loads(read(binding,d['binding']))
 for name,digest in b['code'].items():read(code/name,digest)
 lab=b['labels']
 release=json.loads(read(P(lab['release_path']),d['release']))
 unlock=json.loads(read(P(lab['unlock_path']),d['unlock']))
 read(P(unlock['registration_path']),d['plan'])
 check(b,release,unlock,d,seed)
 attempt='wf%d_a01'%seed
 # External approval must name sign SHA and explicitly authorize this first attempt.
 approval=json.loads(read(BASE/'authority'/('%d.owner.json'%seed),sys.argv[3]))
 need(approval['owner'] and approval['signed_at'] and approval['sign_sha256']==sys.argv[2] and approval['scope']=='CL1206_DEV_BLIND_FIT_ONLY' and approval['attempt']==attempt)
 need(approval['seed']==seed and approval['binding']==d['binding'] and approval['release']==d['release'])
 # Endpoint armed by a separately authorized collector. No worker access.
 import socket as sk
 with sk.socket(fileno=os.dup(61)) as endpoint:
  need(endpoint.family==sk.AF_UNIX and endpoint.type==sk.SOCK_SEQPACKET)
  endpoint.getpeername()
 need(os.get_inheritable(61))
 root=P(b['run_root'])
 need(root==BASE/'runs'/str(seed))
 os.umask(0o077)
 root.mkdir()
 with (root/'RESERVATION.json').open('xb') as f:
  f.write((json.dumps([attempt,seed,*sys.argv[2:]])+'\n').encode())
  f.flush()
  os.fsync(f.fileno())
 fd=os.open(root,os.O_DIRECTORY)
 os.fsync(fd)
 os.close(fd)
 os.chdir('/')
 os.execve(exe,[exe,'-I','-B',str(code/'cl449/supervisor.py'),str(binding),str(root),attempt,str(seed)],
           dict(PATH='/usr/bin:/bin',LANG='C.UTF-8',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',OPENBLAS_NUM_THREADS='4'))
if __name__=='__main__':
 try:main()
 except BaseException:os._exit(2)
#!/bin/bash
set -eu
umask 077
ulimit -c 0
exec </dev/null >/dev/null 2>&1
exec env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS /home/thsxw/cl788/wf1302b/launch241.py "$@"
member	actual_old_sha	candidate_sha	origin	scope
cl449/__init__.py	e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\__init__.py	same, reverify on placement
cl449/codefiles.py	b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990	b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\codefiles.py	same, reverify on placement
cl449/receipt.py	3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef	3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py	same, reverify on placement
cl449/wire.py	47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913	47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\wire.py	same, reverify on placement
cl449/supervisor.py	9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8	158b5f43274438c540b743b6070bee68c3a16d7e0ee73ac956b4334bcc050db0	D:\Codex\2026-10-23\task-5\cl1302_keyan10_preparation\site\b\cl449\supervisor.py	changed
cl449/worker.py	15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30	15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py	same, reverify on placement
cl449/realbind.py	6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f	8cebd72c0084ccc96a83277625c10812894f643e87099d461ac59b9cf39550b5	D:\Codex\2026-10-23\task-5\cl1302_keyan10_preparation\site\b\cl449\realbind.py	draft, regenerate on final unlock
cl449/inputs.py	9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9	9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py	same, reverify on placement
cl449/truth.py	1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc	1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\truth.py	same, reverify on placement
cl449/fitcore.py	90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5	90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\fitcore.py	same, reverify on placement
cl449/pdiff.py	c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957	c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\pdiff.py	same, reverify on placement
cl449/seal.py	2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f	2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\seal.py	same, reverify on placement
frozen/cl259/cl240_core.py	bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e	bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl240_core.py	same, reverify on placement
frozen/cl259/cl243_core.py	5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8	5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl243_core.py	same, reverify on placement
frozen/cl259/cl244_core.py	97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c	97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl244_core.py	same, reverify on placement
frozen/cl259/cl245_core.py	d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb	d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl245_core.py	same, reverify on placement
frozen/cl259/cl247_core.py	4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db	4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl247_core.py	same, reverify on placement
frozen/cl259/cl248_core.py	2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de	2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl248_core.py	same, reverify on placement
frozen/cl259/cl253_core.py	e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2	e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl253_core.py	same, reverify on placement
frozen/cl259/cl259_core.py	1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68	1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl259_core.py	same, reverify on placement
frozen/cl162v12/cl162/__init__.py	e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\__init__.py	same, reverify on placement
frozen/cl162v12/cl162/core.py	9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a	9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\core.py	same, reverify on placement
frozen/cl162v12/cl162/features_v1.py	7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af	7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\features_v1.py	same, reverify on placement
frozen/cl131/cl131/__init__.py	989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126	989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\__init__.py	same, reverify on placement
frozen/cl131/cl131/cache_build.py	b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3	b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\cache_build.py	same, reverify on placement
frozen/cl131/cl131/common.py	26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa	26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\common.py	same, reverify on placement
frozen/cl131/cl131/invariants.py	d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0	d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\invariants.py	same, reverify on placement
frozen/cl131/cl131/ledger.py	45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5	45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\ledger.py	same, reverify on placement
frozen/cl131/cl131/lw_report.py	a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4	a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\lw_report.py	same, reverify on placement
frozen/cl131/cl131/model_adapter.py	24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb	24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\model_adapter.py	same, reverify on placement
frozen/cl131/cl131/native_rows.py	a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa	a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\native_rows.py	same, reverify on placement
frozen/cl131/cl131/predictor_quality.py	e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e	e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\predictor_quality.py	same, reverify on placement
frozen/cl131/cl131/scoring.py	3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231	3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\scoring.py	same, reverify on placement
frozen/cl131/cl131/semantics.py	ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289	ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\semantics.py	same, reverify on placement
frozen/cl131/cl131/speed.py	795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2	795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\speed.py	same, reverify on placement
frozen/wfledger/wfledger/__init__.py	1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782	1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\wfledger\wfledger\__init__.py	same, reverify on placement
frozen/wfledger/wfledger/adapter.py	21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a	21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\wfledger\wfledger\adapter.py	same, reverify on placement
frozen/wfledger/wfledger/history.py	14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f	14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\wfledger\wfledger\history.py	same, reverify on placement
frozen/wfledger/wfledger/ledger.py	8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a	8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\wfledger\wfledger\ledger.py	same, reverify on placement
frozen/wfledger/wfledger/storage.py	3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65	3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\wfledger\wfledger\storage.py	same, reverify on placement
frozen/scorer/ego_scorer.py	2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5	2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\scorer\ego_scorer.py	same, reverify on placement
frozen/scorer/reference_predictors.py	c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb	c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb	D:\Codex\2026-10-23\task-5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\scorer\reference_predictors.py	same, reverify on placement
launch/blindfit_launch.sh	6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35	ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22	D:\Codex\2026-10-23\task-5\cl1302_keyan10_preparation\site\b\launch\blindfit_launch.sh	changed
"""Read-only disposition of an already authenticated O4 first attempt (241 B).
Does not open a run, write the exclusive PC log, authorize reuse or issue a release.
The custodian records O4 at the first public event, before waiting for the outer result."""
import hashlib,csv,io,json
def ok(x):
    if not x:raise ValueError('O4 hold')
def digest(b):return hashlib.sha256(b).hexdigest()
def arguments(raw,seed,sign,owner,expected):
    ok(digest(raw)==expected and seed in (20261006,20261007,20261008))
    rows=list(csv.reader(io.StringIO(raw.decode('ascii')),delimiter='\t'))
    ok(rows[0]==['seed','sign_sha256','owner_sha256'])
    row=[str(seed),digest(sign),digest(owner)]
    ok([r for r in rows[1:] if r[0]==str(seed)]==[row])
    o=json.loads(owner)
    ok(o['seed']==seed and o['scope']=='CL1206_DEV_BLIND_FIT_ONLY' and o['sign_sha256']==row[1])
    return row
def first_event(prior,evidence):
    if prior is not None:return prior
    if evidence.status=='SUCCESS':
        return ('SUCCESS_LOCKED',evidence.attempt,evidence.receipt_sha)
    if evidence.indeterminate:return ('UNKNOWN_LOCKED',evidence.attempt,None)
    return None
def reconcile(pre,lock,server,desktop):
    # Never release the first success or an indeterminate attempt, even after a conflict.
    result=dict(locked=True,first=lock,status='HOLD',independent_immutable=False,reuse=False)
    try:
        ok(lock and lock[0]=='SUCCESS_LOCKED' and lock[1]==pre.attempt=='wf%d_a01'%pre.seed)
        ok(pre.seed in (20261006,20261007,20261008) and pre.pc.role=='科研（10）')
        ok(pre.pc.session!=pre.executor and pre.pc.exclusive_access_verified)
        ok(pre.approved and pre.code_verified and pre.precommitted and pre.operationally_admitted)
        ok(desktop.complete and not desktop.conflict and desktop.access_matched and desktop.times_matched)
        ok(server.public_authenticated and server.public_sha==lock[2]==desktop.public_sha)
        ok(server.public_attempt==pre.attempt and server.public_seed==pre.seed)
        a,c,t=[json.loads(x) for x in (server.intent,server.child,server.terminal)]
        ok(digest(server.intent)==c['intent_sha']==t['intent_sha'])
        ok(digest(server.child)==t['child_record_sha'])
        ok(a['state']=='BEFORE_SPAWN' and c['state']=='SPAWNED' and t['state']=='EXIT_ZERO')
        ok(c['pid']==t['pid']>0 and a['parent']==c['parent']==t['parent']>0)
        for x in (a,c,t):
            ok(x['attempt']==pre.attempt and x['host']=='newslab-server-241')
            ok(x['args']==pre.args and x['args_sha']==pre.args_sha and x['script_sha']==pre.script_sha)
            ok(x['ticket_sha']==pre.ticket_sha)
        ok(a['utc_s']<=c['utc_s']<=t['utc_s'])
        ok(t['archive_declaration']=='DECLARED' and t['wait_status']==t['exit_code']==0 and t['signal'] is None)
        ok(server.authenticated and desktop.outer_sha==digest(server.terminal))
        ok(desktop.durable_readback and desktop.prelog_sha==pre.digest)
        result['status']='ACCOUNTED_DECLARATION_ONLY'
    except (AttributeError,IndexError,KeyError,TypeError,ValueError,UnicodeError):pass
    return result
"""241 dev only. Check authenticated bytes in memory after issuance. No signer, ticket or writer."""
import json
from hashlib import sha256
RUNTIME={'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}

def h(b):
    return sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError("unbound 241 attempt")
def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs))
    return d
def decode(b):
    return json.loads(b,object_pairs_hook=unique)

def verify(x,desktop):
    # x comes from the authorized verifier of provenance, decision, manifest and all signatures.
    # An owner document alone cannot confer launch authority.
    seed=x.seed
    need(seed in (20261006,20261007,20261008))
    need(h(x.template)=='c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f')
    marker=b'UNBOUND_REQUIRES_NEW_SIGNED_ARGUMENTS'
    need(x.template.count(marker)==1)
    need(x.outer==x.template.replace(marker,h(x.arguments).encode('ascii')))
    need(h(x.outer)==x.approved_outer and h(x.arguments)==x.approved_arguments)
    args=desktop.arguments(x.arguments,seed,x.sign,x.owner,x.approved_arguments)
    attempt='wf%d_a01'%seed
    owner,b,r,u,s=map(decode,(x.owner,x.binding,x.release,x.unlock,x.sign))
    d=s['systems'][str(seed)]
    need(s['launcher']==h(x.launcher)=='4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf')
    need(owner['attempt']==attempt and owner['owner'] and owner['signed_at'])
    need(owner['binding']==d['binding']==h(x.binding) and owner['release']==d['release']==h(x.release))
    need(owner['decision_sha256']==h(x.decision) and d['unlock']==h(x.unlock))
    need(u['seed']==seed and u['purpose']=='scoring' and u['registration_sha256']==d['plan']==h(x.registration))
    need(b['mode']=='real' and b['system']==seed and b['runtime']==RUNTIME and b['labels']['kind']=='real')
    base='/home/thsxw/cl788/wf1302b'
    need(b['run_root']==base+'/runs/'+str(seed))
    for kind in ('release','unlock'):
        need(b['labels'][kind+'_path']==base+'/authority/%d.%s.json'%(seed,kind))
    need(len(x.code)==len(b['code'])==43 and b['code']=={k:h(v) for k,v in x.code.items()})
    need(b['code']['launch/blindfit_launch.sh']=='ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22')
    need(d['manifest']==x.verified_code_manifest)
    need(r==dict(schema='cl449-release-v1',system=seed,binding_sha256=d['binding'],
                 code_manifest_sha256=d['manifest'],phrase='RELEASE-CL449-BLIND-FIT:%d:%s'%(seed,d['binding'])))
    return attempt,args,h(x.outer)
"""CL1308 static interface. No CLI, issuer, store, SSH or desktop writer.
Only the reviewed original bootstrap can supply authenticated snapshots and modules.
The PC custodian runs observe/close separately from the 241 caller.
"""
import calendar, time, csv, hashlib, io, json, re
from types import SimpleNamespace as NS

SEEDS = (20261006, 20261007, 20261008)
BASE = '/home/thsxw/cl788/wf1302b'
HOST = 'newslab-server-241'
RUNTIME={'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}
SCOPE = 'CL1206_DEV_BLIND_FIT_ONLY'
TABLE = '4ab83041fad58bf6d93eeab66544a5d857f00bc0226c5429444b32ef2a54c97c'
REAL = '4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48'
SHELL = 'ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22'
INPUTS = ('features_manifest','folds_csv','ledger_header','ledger_index','cache_index','eval_window_list')

def require(ok):
    if not ok:
        raise ValueError('CL1308 hold')

def sha(raw):
    require(type(raw) is bytes)
    return hashlib.sha256(raw).hexdigest()

def pin(d):
    require(type(d) is str and re.fullmatch('[0-9a-f]{64}',d))
    return d

def attempt(s):
    require(type(s) is int and s in SEEDS)
    return 'wf%d_a01' % s

def arguments(sign, owners):
    # Authenticated bytes supplied after future issuance. Never copy old rows.
    require(set(owners)==set(SEEDS))
    rows=['seed\tsign_sha256\towner_sha256']
    for s in SEEDS:
        rows.append('%d\t%s\t%s' % (s,sha(sign),sha(owners[s])))
    return ('\n'.join(rows)+'\n').encode('ascii')

def bind(x, modules):
    # x = authenticated CL1307 snapshot plus owners, recheck, unbound_real,
    # final_unlock_hashes, ticket, runtime_pins. No file paths accepted from argv.
    s=x.seed
    name=attempt(s)
    require(sha(x.recheck)==TABLE and sha(x.unbound_real)==REAL)
    require(x.owner==x.owners[s] and x.arguments==arguments(x.sign,x.owners))
    name2,args,outer_sha=modules.verify_binding.verify(x,modules.desktop)
    require(name2==name)
    decode=modules.verify_binding.decode
    b,u,t=map(decode,(x.binding,x.unlock,x.sign))
    require(set(t['systems'])==set(map(str,SEEDS)) and t.get('shell',SHELL)==SHELL)
    require([t['python'],t['packages']]==x.runtime_pins)
    require(b['fixture'] is None and b['inputs']['split']=='dev')
    require((b['publish_delay_s'],b['publish_period_s'],b['max_runtime_s'])==(900,900,28800))
    require(b['runtime']==RUNTIME)
    require(u['draft'] is False and u['registration_path']==x.approved_plan_path)
    require(u['phrase']=='DEV-UNBLIND:scoring:'+sha(x.registration))
    require(x.approved_plan_path.startswith(BASE+'/') and not {'','.','..'} & set(x.approved_plan_path[len(BASE)+1:].split('/')))
    require(x.code['launch/blindfit_launch.sh'] and sha(x.code['launch/blindfit_launch.sh'])==SHELL)
    require(x.ticket and x.sign and x.decision and x.registration)
    require(b['labels']['unlock_sha256']==sha(x.unlock))
    rows=list(csv.DictReader(io.StringIO(x.recheck.decode('utf-8-sig')),delimiter='\t'))
    require(len(rows)==len(x.code)==43 and set(x.code)=={r['member'] for r in rows})
    require(tuple(r['member'] for r in rows)==modules.codefiles.CODE_FILES)
    # Verify final realbind as the three substitutions in the fixed draft, in seed order.
    draft=x.unbound_real
    require(draft.count(b"'UNBOUND'")==3 and set(x.final_unlock_hashes)==set(SEEDS))
    for seed in SEEDS:
        d=t['systems'][str(seed)]
        unlock=pin(x.final_unlock_hashes[seed])
        require(d['unlock']==unlock)
        draft=draft.replace(b"'UNBOUND'",repr(unlock).encode('ascii'),1)
    require(x.code['cl449/realbind.py']==draft)
    require(modules.realbind.real_binding_ok(b,BASE+'/runs/'+str(s)) is True)
    manifest=b''
    for row in rows:
        n=row['member']
        actual=sha(x.code[n])
        if n!='cl449/realbind.py':
            require(actual==row['candidate_sha'])
        manifest+=('%s  %s\n'%(actual,n)).encode('ascii')
    require(sha(manifest)==x.verified_code_manifest)
    return dict(attempt=name,seed=s,host=HOST,args=args,args_sha=sha(x.arguments),
                ticket_sha=sha(x.ticket),script_sha=SHELL,outer_sha=outer_sha,
                manifest=sha(manifest),binding=sha(x.binding),launcher=sha(x.launcher),
                registration=sha(x.registration),scope=SCOPE)

def prior_gate(site, x, ident):
    # Original authorized controller authenticates the order and all accounting links.
    chain=site.authenticated_prior_closures(ident)
    require(len(chain)==SEEDS.index(x.seed) and site.no_unresolved_or_prior_attempt(ident) is True)
    previous=None
    for seed,entry in zip(SEEDS,chain):
        require(entry.attempt==attempt(seed) and entry.seed==seed and entry.previous==previous)
        require(entry.status=='ACCOUNTED_DECLARATION_ONLY' and entry.first=='SUCCESS_LOCKED')
        require(entry.args_sha==ident['args_sha'] and entry.manifest==ident['manifest'])
        require(entry.conflict is False and entry.closed is True)
        require(site.verify_predecessor(entry,ident) is True)
        previous=pin(entry.digest)
    require(site.verify_order_condition(ident,previous) is True)

class Custody:
    """Adapter for the three callbacks used by the exact CL1306 outer."""
    def __init__(self,site,x,ident):
        self.site,self.x,self.ident,self.step=site,x,ident,0
    def authenticated_inputs(self,name):
        require(self.step==0 and name==self.ident['attempt'])
        self.step=1
        return self.x.arguments,self.x.ticket
    def verify_directory_and_ticket(self,info,identity,ticket):
        require(self.step==1 and ticket==self.x.ticket)
        require(all(identity[k]==self.ident[k] for k in
                    ('attempt','host','args','args_sha','script_sha','ticket_sha')))
        require(self.site.match_exclusive_exit_directory(BASE+'_exit',info,self.ident) is True)
        self.step=2
        return True
    def consume_and_arm(self,identity,ticket):
        require(self.step==2 and ticket==self.x.ticket)
        self.step=3
        return self.site.consume_once_with_desktop_armed(self.ident,pin(identity['intent_sha']),
                                                        identity['parent'],ticket) is True

def call_one(site,seed):
    """Future trusted host call. No looping, continuation, or success decision here."""
    x,m=site.authenticated_snapshot_and_fixed_modules(attempt(seed))
    require(x.seed==seed)
    ident=bind(x,m)
    prior_gate(site,x,ident)
    require(site.verify_actual_tree_runtime_roots_and_order(x,m,ident) is True)
    require(m.outer.ARGS_SHA==ident['args_sha'] and m.outer.SH_SHA==SHELL)
    require(str(m.outer.BASE)==BASE and str(m.outer.OUT)==BASE+'_exit')
    require(site.verify_desktop_precommit_and_live_watcher(ident) is True)
    return m.outer.run_once(Custody(site,x,ident),str(seed))  # PENDING even on zero

def unique_fields(items):
    fields=dict(items)
    require(len(fields)==len(items))
    return fields

def observe(pc,desktop,pre,public):
    """Custodian event path, armed before spawn, independent of blocking waitpid.
    public is authenticated transport bytes or None on uncertainty, never a polled private file.
    """
    prior=pc.first_for(pre.attempt)
    try:
        require(pc.authenticated_public_event(pre,public) is True)
        r=json.loads(public,object_pairs_hook=unique_fields)
        require(r['launch_id']==pre.attempt and r['system']==pre.seed)
        require(r['schema']=='cl449-blindfit-receipt-v1' and r['status'] in ('SUCCESS','FAILED','REFUSED'))
        e=NS(status=r['status'],attempt=pre.attempt,receipt_sha=sha(public),indeterminate=False)
    except Exception:
        e=NS(status=None,attempt=pre.attempt,receipt_sha=None,indeterminate=True)
    lock=desktop.first_event(prior,e)
    # An authenticated public success is locked before ANY archival or field validation.
    # Non-success events also block another invocation pending O4 disposition.
    if lock is None:lock=('NON_SUCCESS_HOLD',pre.attempt,e.receipt_sha)
    require(pc.preserve_first_or_hold(pre,prior,lock,e) is True)
    return lock

def close(pc,pre,server,ledger,public):
    """Read-only disposition at the PC. Any error holds the original number.
    ledger is an authenticated summary owned by the desktop custodian.
    """
    held=dict(status='HOLD',locked=True,reuse=False,independent_immutable=False)
    try:
        lock=pc.first_for(pre.attempt)
        require(lock==('SUCCESS_LOCKED',pre.attempt,sha(public)))
        x,m=pc.authenticated_snapshot_and_fixed_modules(pre.attempt)
        ident=bind(x,m)
        require(pc.match_precommit(pre,ident,ledger,server,public) is True)
        require(pre.attempt==ident['attempt'] and pre.seed==x.seed)
        for k in ('args','args_sha','script_sha','ticket_sha'):
            require(getattr(pre,k)==ident[k])
        require(pre.pc.role=='科研（10）' and pre.pc.session and pre.executor and pre.pc.session!=pre.executor)
        require(all(v is True for v in (pre.approved,pre.precommitted,pre.code_verified,
            pre.operationally_admitted,pre.pc.exclusive_access_verified,server.authenticated,
            server.public_authenticated,ledger.complete,ledger.access_matched,ledger.times_matched,
            ledger.durable_readback)) and ledger.conflict is False)
        pin(pre.digest)
        decode=m.verify_binding.decode
        r=decode(public)
        b=decode(x.binding)
        require(r['schema']=='cl449-blindfit-receipt-v1' and r['entry_version']=='cl1025-wf-blindfit-1.0')
        require(r['system']==x.seed and r['launch_id']==pre.attempt and r['status']=='SUCCESS')
        require(all(type(r[k]) is int and r[k]==0 for k in ('exit_status','nonfinite_flag')))
        require(r['code_manifest_sha256']==ident['manifest'] and r['binding_sha256']==ident['binding'])
        require(r['input_sha256']=={k:b['inputs'][k+'_sha256'] for k in INPUTS})
        require(r['h5_sha256']==pin(b['labels']['h5_sha256']))
        require(r['fold_counts_days_recordings_windows_replaceable']==b['expected_fold_counts'])
        pin(r['handoff_sha256'])
        slot=calendar.timegm(time.strptime(r['receipt_utc'],'%Y-%m-%dT%H:%M:%SZ'))
        require(public==m.receipt.build(pre.attempt,x.seed,'SUCCESS',ident['manifest'],ident['binding'],
            tuple(r['input_sha256'][k] for k in INPUTS),r['h5_sha256'],
            tuple(map(tuple,b['expected_fold_counts'])),r['p10_to_p3_fallbacks'],0,
            r['n6_1se_m'],r['handoff_sha256'],slot))
        for raw in (server.intent,server.child,server.terminal):
            v=decode(raw)
            require(v['schema']=='wf-outer-1' and type(v['parent']) is int and type(v['utc_s']) is int)
            if 'pid' in v:require(type(v['pid']) is int)
        t=decode(server.terminal)
        require(type(t['wait_status']) is int and type(t['exit_code']) is int)
        require(pc.verified_same_attempt_times_access_and_readback(pre,server,ledger,r) is True)
        result=m.desktop.reconcile(pre,lock,server,ledger)
        require(result['status']=='ACCOUNTED_DECLARATION_ONLY')
        return result
    except Exception:
        return held
EXPECTED = {20261006: {'expected_fold_counts': [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]], 'inputs': {'cache_dir': '/home/thsxw/cl788/full01_20261130_s05/full/cache', 'cache_index_sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d', 'checkpoint_sha256': 'aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f', 'eval_window_list': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv', 'eval_window_list_sha256': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'features_dir': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features', 'features_files': {'columns_v1_0.csv': '576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a', 'eval_windows.csv': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'hcv_m_i.npy': '4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6', 'hcv_m_o.npy': '6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db', 'index_oi.npy': 'ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312', 'windows_index.csv': 'a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127', 'x_o.npy': 'c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4'}, 'features_manifest_sha256': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267', 'folds_csv': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv', 'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf', 'ledger_batch_size': 128, 'ledger_dir': '/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal', 'ledger_header_sha256': '147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b', 'ledger_index_sha256': '0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95', 'ledger_model': {'checkpoint_sha256': 'aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f', 'config_sha256': '15c9bc888dad5d11dfbe55351c66365865c43bb012443ff501b5d6d3bc53574c', 'deterministic': True, 'device': 'cuda:0', 'epoch': 150, 'model': 'Wayformer', 'precision': 'float32/highest', 'source_sha256': 'f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c', 'torch': '2.11.0+cu128'}, 'run_id': 'formal-s20261006-v1', 'split': 'dev'}, 'runtime': {'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}, 'schema': 'cl449-blindfit-binding-v1', 'system': 20261006, 'run_root': '/home/thsxw/cl788/wf1302b/runs/20261006', 'labels': {'kind': 'real', 'h5_path': '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5', 'h5_sha256': 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560', 'groups_path': '/home/thsxw/cl812_s06_production_01/groups.json', 'groups_sha256': '9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c', 'unlock_path': '/home/thsxw/cl788/wf1302b/authority/20261006.unlock.json', 'unlock_sha256': 'UNBOUND', 'release_path': '/home/thsxw/cl788/wf1302b/authority/20261006.release.json'}, 'mode': 'real', 'fixture': None, 'publish_delay_s': 900, 'publish_period_s': 900, 'max_runtime_s': 28800}, 20261007: {'expected_fold_counts': [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]], 'inputs': {'cache_dir': '/home/thsxw/cl788/full01_20261130_s05/full/cache', 'cache_index_sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d', 'checkpoint_sha256': '1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f', 'eval_window_list': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv', 'eval_window_list_sha256': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'features_dir': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features', 'features_files': {'columns_v1_0.csv': '576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a', 'eval_windows.csv': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'hcv_m_i.npy': '4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6', 'hcv_m_o.npy': '6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db', 'index_oi.npy': 'ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312', 'windows_index.csv': 'a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127', 'x_o.npy': 'c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4'}, 'features_manifest_sha256': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267', 'folds_csv': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv', 'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf', 'ledger_batch_size': 128, 'ledger_dir': '/home/thsxw/cl812_s07_rehearsal_01/ledgers/formal', 'ledger_header_sha256': 'cb7754bba1cf8f3278c03325d96041d6cd7d06951864b46f24a773e73dee75f2', 'ledger_index_sha256': 'e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59', 'ledger_model': {'checkpoint_sha256': '1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f', 'config_sha256': 'b47c2cae1398e14bb14744bebfd4894cad923667446191d62d54e84e50fe7be0', 'deterministic': True, 'device': 'cuda:0', 'epoch': 150, 'model': 'Wayformer', 'precision': 'float32/highest', 'source_sha256': 'f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c', 'torch': '2.11.0+cu128'}, 'run_id': 'formal-s20261007-v1', 'split': 'dev'}, 'runtime': {'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}, 'schema': 'cl449-blindfit-binding-v1', 'system': 20261007, 'run_root': '/home/thsxw/cl788/wf1302b/runs/20261007', 'labels': {'kind': 'real', 'h5_path': '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5', 'h5_sha256': 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560', 'groups_path': '/home/thsxw/cl812_s06_production_01/groups.json', 'groups_sha256': '9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c', 'unlock_path': '/home/thsxw/cl788/wf1302b/authority/20261007.unlock.json', 'unlock_sha256': 'UNBOUND', 'release_path': '/home/thsxw/cl788/wf1302b/authority/20261007.release.json'}, 'mode': 'real', 'fixture': None, 'publish_delay_s': 900, 'publish_period_s': 900, 'max_runtime_s': 28800}, 20261008: {'expected_fold_counts': [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]], 'inputs': {'cache_dir': '/home/thsxw/cl788/full01_20261130_s05/full/cache', 'cache_index_sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d', 'checkpoint_sha256': '112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5', 'eval_window_list': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv', 'eval_window_list_sha256': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'features_dir': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features', 'features_files': {'columns_v1_0.csv': '576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a', 'eval_windows.csv': 'f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb', 'hcv_m_i.npy': '4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6', 'hcv_m_o.npy': '6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db', 'index_oi.npy': 'ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312', 'windows_index.csv': 'a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127', 'x_o.npy': 'c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4'}, 'features_manifest_sha256': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267', 'folds_csv': '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv', 'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf', 'ledger_batch_size': 128, 'ledger_dir': '/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal', 'ledger_header_sha256': '1be7a84deff43cd1240aff553b448d025aaf30ebd476bee349a81a07233fa6ba', 'ledger_index_sha256': '23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798', 'ledger_model': {'checkpoint_sha256': '112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5', 'config_sha256': '84d056990f0d3de4269d1d86c7dfdb3cf2202e535f9030032615aff0174a6bdf', 'deterministic': True, 'device': 'cuda:0', 'epoch': 150, 'model': 'Wayformer', 'precision': 'float32/highest', 'source_sha256': 'f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c', 'torch': '2.11.0+cu128'}, 'run_id': 'formal-s20261008-v1', 'split': 'dev'}, 'runtime': {'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}, 'schema': 'cl449-blindfit-binding-v1', 'system': 20261008, 'run_root': '/home/thsxw/cl788/wf1302b/runs/20261008', 'labels': {'kind': 'real', 'h5_path': '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5', 'h5_sha256': 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560', 'groups_path': '/home/thsxw/cl812_s06_production_01/groups.json', 'groups_sha256': '9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c', 'unlock_path': '/home/thsxw/cl788/wf1302b/authority/20261008.unlock.json', 'unlock_sha256': 'UNBOUND', 'release_path': '/home/thsxw/cl788/wf1302b/authority/20261008.release.json'}, 'mode': 'real', 'fixture': None, 'publish_delay_s': 900, 'publish_period_s': 900, 'max_runtime_s': 28800}}
def real_binding_ok(b, run_root):
    want = EXPECTED.get(b.get('system'))
    return bool(want and want['run_root']==run_root and {k:v for k,v in b.items() if k!='code'}==want)
"""Offline review draft. Import by the approved custodian only. No CLI or launch authority."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import socket
import stat
import time

BASE = Path("/home/thsxw/cl788/wf1302b")
OUT = BASE.with_name("wf1302b_exit")
HOST = "newslab-server-241"
SH = BASE / "code/launch/blindfit_launch.sh"
SH_SHA = "ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22"
ARGS_SHA = "UNBOUND_REQUIRES_NEW_SIGNED_ARGUMENTS"
SHA = lambda data: hashlib.sha256(data).hexdigest()


def check(ok):
    if not ok:
        raise ValueError("stop")


def row(raw, seed):
    check(SHA(raw) == ARGS_SHA)
    records = list(csv.reader(io.StringIO(raw.decode("ascii")), delimiter="\t"))
    check(records[0] == ["seed", "sign_sha256", "owner_sha256"])
    lines = [r for r in records[1:] if r[0] == seed]
    check(len(lines) == 1 and len(lines[0]) == 3)
    return lines[0]


def persist(dirfd, name, item):
    # Only the private outer directory. No open of runs or its descendants.
    raw = (json.dumps(item, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")
    fd = os.open(name, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,
                 0o600, dir_fd=dirfd)
    try:
        buf = memoryview(raw)
        while buf:
            n = os.write(fd, buf)
            check(n > 0)
            buf = buf[n:]
        os.fsync(fd)
    finally:
        os.close(fd)
    os.fsync(dirfd)
    return SHA(raw)


def terminal(raw_status):
    if os.WIFEXITED(raw_status):
        rc = os.WEXITSTATUS(raw_status)
        state = {0: "EXIT_ZERO", 2: "EXIT_TWO_ORIGIN_UNPROVED"}.get(rc, "EXIT_OTHER")
        return dict(state=state, wait_status=raw_status, exit_code=rc, signal=None)
    if os.WIFSIGNALED(raw_status):
        return dict(state="SIGNAL", wait_status=raw_status,
                    exit_code=None, signal=os.WTERMSIG(raw_status))
    raise ValueError("no terminal wait status")


def run_once(custody, seed):
    """Only the launch-side evidence of B. Custody = original authenticated dispatch.
    The reviewed controller separately authenticates sources, reservation and desktop.
    No local event is an independent acknowledgment or permission to proceed."""
    check(seed in ("20261006", "20261007", "20261008"))
    check(socket.gethostname() == HOST)
    os.umask(0o077)
    attempt = "wf" + seed + "_a01"
    # The PC generates raw_args via the reviewed derive.py. The site verifies exact bytes.
    raw_args, ticket = custody.authenticated_inputs(attempt)
    args = row(raw_args, seed)
    check(SHA(SH.read_bytes()) == SH_SHA)
    d = os.open(OUT, os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY)
    try:
        info = os.fstat(d)
        check(info.st_uid == os.geteuid() and stat.S_IMODE(info.st_mode) == 0o700)
        # Exclusive intent owns this attempt even if a subsequent write is interrupted.
        identity = dict(schema="wf-outer-1", attempt=attempt, host=HOST, args=args,
                        args_sha=ARGS_SHA, script_sha=SH_SHA, parent=os.getpid(),
                        ticket_sha=SHA(ticket))
        check(custody.verify_directory_and_ticket(info, identity, ticket) is True)
        intent = persist(d, attempt + ".intent.json",
                         dict(identity, state="BEFORE_SPAWN", utc_s=int(time.time())))
        identity.update(intent_sha=intent)
        receiver = sender = None
        empty = dict(pid=None, wait_status=None, exit_code=None, signal=None)
        try:
            # This operation must receive positive acknowledgment or return no permit.
            check(custody.consume_and_arm(identity, ticket) is True)
            receiver,sender=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)
            receiver.shutdown(socket.SHUT_WR)
            sender.shutdown(socket.SHUT_RD)
            check(sender.fileno()>2 and sender.fileno()!=61 and not os.get_inheritable(sender.fileno()))
            check(receiver.fileno()!=61 and not os.get_inheritable(receiver.fileno()))
            argv = ["/bin/bash", str(SH), *args]
            env = {"LANG": "C.UTF-8", "PATH": "/usr/bin:/bin"}
        except Exception:
            result = dict(empty, state="NOT_INVOKED")
        else:
            try:
                pid = os.posix_spawn(argv[0], argv, env,
                        file_actions=[(os.POSIX_SPAWN_OPEN, i, "/dev/null", os.O_RDWR, 0)
                                      for i in (0, 1, 2)]+[
                                      (os.POSIX_SPAWN_DUP2,sender.fileno(),61),
                                      (os.POSIX_SPAWN_CLOSE,sender.fileno())], setsid=True,
                        setsigdef=(1, 2, 3, 13, 15, 17), setsigmask=())
            except OSError:
                result = dict(empty, state="SPAWN_UNCONFIRMED")
            else:
                # A failure to log spawn must not strand an unwaited child.
                spawned = None
                try:
                    spawned = persist(d, attempt + ".child.json",
                                      dict(identity, pid=pid, state="SPAWNED",
                                           utc_s=int(time.time())))
                except Exception:
                    pass
                try:
                    got, status = os.waitpid(pid, 0)
                    check(got == pid)
                    result = dict(terminal(status), pid=pid)
                except (OSError, ValueError):
                    result = dict(empty, state="WAIT_UNCONFIRMED")
                    result["pid"] = pid
                result["child_record_sha"] = spawned
        if sender is not None:
            sender.close()
        result['archive_declaration']='UNCONFIRMED'
        if receiver is not None:
            try:
                receiver.setblocking(False)
                data,ancillary,flags,_=receiver.recvmsg(17)
                if (data==b'ARCHIVE_COMPLETE' and not ancillary and not flags and
                    receiver.recv(1)==b'' and result.get('child_record_sha') and
                    result.get('exit_code')==0 and not result.get('signal')):
                    result['archive_declaration']='DECLARED'
            except OSError:
                pass
            finally:
                receiver.close()
        digest = persist(d, attempt + ".json", dict(identity, **result, utc_s=int(time.time())))
        # Only a positive, independent durable acknowledgment can close record custody.
        # An exception here is an unknown delivery. Never retry the launch.
        # A sealed outer record is only the server half. No continuation or second launch.
        return dict(server_evidence=digest,independent_status="PENDING")
    finally:
        try:
            if 'receiver' in locals() and receiver is not None:receiver.close()
            if 'sender' in locals() and sender is not None:
                sender.close()
        finally:
            os.close(d)


def reconcile_exit(observation, trusted):
    """Pure classification AFTER independent authentication. No permission to continue."""
    if trusted.link_lost:
        return "COMMUNICATION_LOST_HOLD"
    if not trusted.outer_records_complete or observation is None:
        return "MISSING_OR_CONFLICT_HOLD"
    state = observation["state"]
    if state == "NOT_INVOKED":
        return "PARENT_DID_NOT_CALL_SPAWN_HOLD"
    if not observation.get("child_record_sha"):
        return "INCOMPLETE_CHILD_CHAIN_HOLD"
    if state == "EXIT_TWO_ORIGIN_UNPROVED":
        if (trusted.reviewed_launcher_exit_two_origin and trusted.root_absence_confirmed
                and trusted.no_contradiction):
            return "LAUNCHER_2_BEFORE_ROOT_HOLD"
        return "TWO_UNRESOLVED_HOLD"
    return state


if __name__ == "__main__":
    raise SystemExit("Review source only. No launch adapter or command-line authorization.")
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  cl449/__init__.py
b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990  cl449/codefiles.py
3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef  cl449/receipt.py
47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913  cl449/wire.py
158b5f43274438c540b743b6070bee68c3a16d7e0ee73ac956b4334bcc050db0  cl449/supervisor.py
15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30  cl449/worker.py
5786c69334299b5159f740175d412414a80630770c1cf8b8561446ffd0329e7e  cl449/realbind.py
9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9  cl449/inputs.py
1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc  cl449/truth.py
90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5  cl449/fitcore.py
c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957  cl449/pdiff.py
2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f  cl449/seal.py
bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e  frozen/cl259/cl240_core.py
5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8  frozen/cl259/cl243_core.py
97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c  frozen/cl259/cl244_core.py
d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb  frozen/cl259/cl245_core.py
4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db  frozen/cl259/cl247_core.py
2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de  frozen/cl259/cl248_core.py
e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2  frozen/cl259/cl253_core.py
1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68  frozen/cl259/cl259_core.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  frozen/cl162v12/cl162/__init__.py
9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a  frozen/cl162v12/cl162/core.py
7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af  frozen/cl162v12/cl162/features_v1.py
989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126  frozen/cl131/cl131/__init__.py
b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3  frozen/cl131/cl131/cache_build.py
26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa  frozen/cl131/cl131/common.py
d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0  frozen/cl131/cl131/invariants.py
45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5  frozen/cl131/cl131/ledger.py
a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4  frozen/cl131/cl131/lw_report.py
24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb  frozen/cl131/cl131/model_adapter.py
a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa  frozen/cl131/cl131/native_rows.py
e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e  frozen/cl131/cl131/predictor_quality.py
3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231  frozen/cl131/cl131/scoring.py
ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289  frozen/cl131/cl131/semantics.py
795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2  frozen/cl131/cl131/speed.py
1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782  frozen/wfledger/wfledger/__init__.py
21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a  frozen/wfledger/wfledger/adapter.py
14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f  frozen/wfledger/wfledger/history.py
8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a  frozen/wfledger/wfledger/ledger.py
3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65  frozen/wfledger/wfledger/storage.py
2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5  frozen/scorer/ego_scorer.py
c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb  frozen/scorer/reference_predictors.py
ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22  launch/blindfit_launch.sh
"""Offline review only. No CLI. Original controller authenticates the fixed invocation,
order, final review, admission and custodian ticket before loading these bytes.
"""
import hashlib, json, os, re, resource, socket, stat, subprocess, sys, threading, time
from pathlib import Path as P
from types import SimpleNamespace as NS, ModuleType

BASE=P('/home/thsxw/cl788/wf1302b')
OUT=BASE.with_name('wf1302b_exit')
R=BASE/'review'
SEEDS=(20261006,20261007,20261008)
SIGN='d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09'
MAN='d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87'
PINS={'caller241':'2b5f647d3e94fb47c15ad7d6184d9993ce9842bad8c5fb67c5db493a21971c50',
      'verify_binding':'15902728808b2907135b821494367fbdd00c561b68171c7fd22cc1bb491020bf',
      'desktop':'e3be987a91f9038c03c9f9cf0a575147ceccbf6b65cf454a2e755b066464c95b'}
TEMPLATE='c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f'
FIELDS='seed attempt pc_session executor prelog_sha order_sha approval_sha args_sha outer_sha manifest binding issued_s expires_s watcher_armed exclusive_access_verified clear prior'.split()
PARTS={'intent':'.intent.json','child':'.child.json','terminal':'.json','consume':'.consume.json',
       'public':'.public.json','first':'.first.json','admin':'.admin.json'}
def need(ok):
    if not ok: raise ValueError('HOLD')
def sha(raw): return hashlib.sha256(raw).hexdigest()
def pin(d):
    need(type(d) is str and re.fullmatch('[0-9a-f]{64}',d))
    return d
def enc(o): return (json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
def decode(raw):
    o=json.loads(raw)
    need(type(o) is dict and enc(o)==raw)
    return o
def attempt(seed):
    need(type(seed) is int and seed in SEEDS)
    return 'wf%d_a01'%seed
def directory(p):
    fd=os.open('/',os.O_PATH|os.O_DIRECTORY)
    try:
        need(p.is_absolute() and '..' not in p.parts and p.parts[1:4]==BASE.parts[1:4])
        for i,k in enumerate(p.parts[1:],1):
            nxt=os.open(k,os.O_PATH|os.O_NOFOLLOW|os.O_DIRECTORY,dir_fd=fd)
            os.close(fd)
            fd=nxt
            st=os.fstat(fd)
            if i<4:
                need(st.st_uid in (0,os.geteuid()) and not st.st_mode&0o022)
            else:
                need(p.parts[4] in (BASE.name,OUT.name))
                need(st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==(0o300 if k=='private' else 0o700))
        return os.dup(fd)
    finally: os.close(fd)
def read(p,digest=None,limit=16777216):
    d=directory(p.parent)
    try: fd=os.open(p.name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=d)
    finally: os.close(d)
    with os.fdopen(fd,'rb') as f:
        st=os.fstat(fd)
        modes=(0o444,) if p.name=='RECEIPT.json' else (0o400,0o600)
        need(st.st_uid==os.geteuid() and stat.S_ISREG(st.st_mode) and st.st_nlink==1)
        need(stat.S_IMODE(st.st_mode) in modes and st.st_size<=limit and (st.st_size or digest==sha(b"")))
        raw=f.read(limit+1)
        need(len(raw)==st.st_size and (digest is None or sha(raw)==pin(digest)))
        return raw
def absent(p):
    try: p.lstat()
    except FileNotFoundError: return True
    return False
def store(p,raw):
    need(p.parent==OUT)
    d=os.open(OUT,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY)
    try:
        fd=os.open(p.name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=d)
        with os.fdopen(fd,'wb') as f:
            need(f.write(raw)==len(raw))
            f.flush()
            os.fsync(f.fileno())
        os.fsync(d)
    finally: os.close(d)
    need(read(p)==raw)
    return sha(raw)
def module(name,checked):
    m=ModuleType(name)
    exec(compile(checked,name+'.py','exec',dont_inherit=True),m.__dict__)
    return m
def view(a,part): return OUT/(a+('.room.json' if part=='room' else PARTS[part]))
def chain(a):
    hashes={}
    for k in PARTS:
        try: hashes[k+'_sha']=sha(read(view(a,k)))
        except Exception: hashes[k+'_sha']=None
    return hashes

from pathlib import Path
UID=1000090
def available30():
    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('/sys/fs/cgroup')
    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent

def credit30(p):
    proc=Path('/proc/3654495')
    try:
        def current():
            z=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
            return (proc.stat().st_uid==UID and z[0] not in (b'Z',b'X') and int(z[19])==p['k6_tick']
                    and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==p['boot'])
        if not current():return 0
        banks={}
        for f in (proc/'fd').iterdir():
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
            v=f.stat()
            if v.st_size!=9686609744 or v.st_uid!=UID or os.readlink(f)!='/memfd:k6-rows (deleted)':return 0
            banks[v.st_dev,v.st_ino]=min(v.st_size,v.st_blocks*512)
        if len(banks)!=3 or not current():return 0
        credit=sum(banks.values())
        if p.get('credit_anon') is not True:return credit
        if p['boot']!='a11acd87-d3ec-4314-b818-3d5377592b66' or p['k6_tick']!=31464776:return 0
        # Anonymous RSS excludes the shmem banks. VmRSS is only a ceiling.
        status={}
        for z in (proc/'status').read_text().splitlines():
            key,_,tail=z.partition(':')
            if key not in ('RssAnon','VmRSS','VmSwap'):continue
            v=tail.split()
            if key in status or len(v)!=2 or v[1]!='kB' or not v[0].isdigit():return 0
            status[key]=int(v[0])*1024
        if status['VmSwap'] or not 0<=status['RssAnon']<=status['VmRSS']<=32*2**30:return 0
        if not current():return 0
        return min(70*2**30,credit+status['RssAnon'])
    except (OSError,KeyError,ValueError):return 0

def resource30():
    need(os.getuid()==os.geteuid()==UID and socket.gethostname()=='newslab-server-241')
    p=dict(boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True)
    c=credit30(p)
    r=available30()
    need(0<=c<=70*2**30)
    return dict(available=r,credit=c,net=r+c-94*2**30,required=16*2**30)

class Site:
    def __init__(self,seed,ticket_sha):
        self.seed,self.a,self.ticket_sha=seed,attempt(seed),pin(ticket_sha)
        self.root=BASE/'runs'/str(seed)
        self.path=R/(self.a+'.ticket.json')
        self.ticket=read(self.path,ticket_sha)
        t=self.t=decode(self.ticket)
        need(set(t)==set(FIELDS) and attempt(t['seed'])==t['attempt']==self.a)
        for k in FIELDS[4:11]: pin(t[k])
        need(t['manifest']==MAN and type(t['prior']) is list and len(t['prior'])==SEEDS.index(seed))
        need(all(type(t[k]) is str and t[k].strip() for k in ('pc_session','executor')))
        need(t['pc_session']!=t['executor'] and all(t[k] is True for k in FIELDS[13:16]))
        need(all(type(t[k]) is int for k in ('issued_s','expires_s')))
        self.live()
        self.order=read(R/'decision.txt',t['order_sha'])
        read(R/'approval.txt',t['approval_sha'])
        self.mods=NS(**{k:module(k,read(R/(k+'.py'),v)) for k,v in PINS.items()})
        self.ready,self.stop=threading.Event(),threading.Event()
        self.seen=self.bad=self.armed=False
        self.watch=threading.Thread(target=self.observe)
    def live(self):
        need(self.t['issued_s']<=time.time()<self.t['expires_s'])
        need(read(self.path,self.ticket_sha)==self.ticket)
    def save(self,k,obj):
        return store(view(self.a,k),enc(dict(obj,attempt=self.a,seed=self.seed)))
    def authenticated_snapshot_and_fixed_modules(self,name):
        need(name==self.a)
        t,m=self.t,self.mods
        table=read(BASE/'sign.json',SIGN)
        s=decode(table)
        exe,ver,h=s['python']
        need(sys.executable==exe and sys.version==ver and sha(P(exe).resolve(strict=True).read_bytes())==h)
        manifest=read(R/'CODE43.projected.sha256',MAN)
        code={}
        for line in manifest.decode('ascii').splitlines():
            digest,n=line.split('  ')
            code[n]=read(BASE/'code'/n,digest)
        need(len(code)==43)
        for n in ('codefiles','realbind','receipt'):
            setattr(m,n,module(n,code['cl449/'+n+'.py']))
        template=read(R/'outer.template.py',TEMPLATE)
        args=read(R/'arguments.tsv',t['args_sha'])
        outer=read(R/'outer.py',t['outer_sha'])
        need(outer==template.replace(b'UNBOUND_REQUIRES_NEW_SIGNED_ARGUMENTS',sha(args).encode('ascii')))
        m.outer=module('outer',outer)
        owners={}
        meta=None
        for seed in SEEDS:
            k=str(seed)
            a=attempt(seed)
            d=s['systems'][k]
            owners[seed]=read(BASE/'authority'/(k+'.owner.json'))
            o=decode(owners[seed])
            metadata={key:o[key] for key in ('owner','signed_at','decision_path')}
            need(all(type(v) is str and v.strip() for v in metadata.values()))
            if meta is None: meta=metadata
            need(meta==metadata and owners[seed]==enc(dict(meta,seed=seed,attempt=a,scope=m.caller241.SCOPE,
                 decision_sha256=sha(self.order),sign_sha256=SIGN,binding=d['binding'],release=d['release'])))
        d=s['systems'][str(self.seed)]
        need(t['binding']==d['binding'])
        def authority(kind):
            return read(BASE/'authority'/('%d.%s.json'%(self.seed,kind)),d[kind])
        x=NS(seed=self.seed,recheck=read(R/'RECHECK.tsv',m.caller241.TABLE),
            unbound_real=read(R/'unbound.py',m.caller241.REAL),owner=owners[self.seed],owners=owners,
            arguments=args,sign=table,binding=read(BASE/('%d.json'%self.seed),d['binding']),
            unlock=authority('unlock'),release=authority('release'),launcher=read(BASE/'launch241.py',s['launcher']),
            template=template,outer=outer,approved_outer=sha(outer),approved_arguments=sha(args),
            decision=self.order,registration=read(BASE/'plan.md',d['plan']),runtime_pins=[s['python'],s['packages']],
            approved_plan_path=str(BASE/'plan.md'),code=code,ticket=self.ticket,verified_code_manifest=MAN,
            final_unlock_hashes={i:s['systems'][str(i)]['unlock'] for i in SEEDS})
        return x,m
    def authenticated_prior_closures(self,ident):
        result=[]
        for i,row in zip(SEEDS,self.t['prior']):
            need(set(row)==set('seed digest previous terminal_sha public_sha admin_sha'.split()))
            a=attempt(row['seed'])
            need(i==row['seed'])
            done=decode(read(OUT/(a+'.done.json')))
            hashes=chain(a)
            need(done['attempt']==a and done['seed']==i and done['status']=='PENDING')
            need(all(v and done[k]==v for k,v in hashes.items()))
            need(all(hashes[k]==pin(row[k]) for k in ('terminal_sha','public_sha','admin_sha')))
            term=decode(read(view(a,'terminal')))
            admin=decode(read(view(a,'admin')))
            public=self.mods.verify_binding.decode(read(view(a,'public')))
            need(term['archive_declaration']=='DECLARED' and term['state']=='EXIT_ZERO' and term['wait_status']==0)
            need(admin['status']=='MATCHED' and public['launch_id']==a and public['status']=='SUCCESS')
            need(public['binding_sha256']==admin['binding_sha256'] and public['system']==i)
            # Inclusion by the authenticated PC certifies the external closure and lock.
            result.append(NS(**row,attempt=a,args_sha=term['args_sha'],manifest=public['code_manifest_sha256'],
                         closed=True,conflict=False,first='SUCCESS_LOCKED',status='ACCOUNTED_DECLARATION_ONLY'))
        return result
    def verify_predecessor(self,entry,ident):
        a=entry.attempt
        prev=decode(read(R/(a+'.ticket.json'),decode(read(view(a,'terminal')))['ticket_sha']))
        return (prev['attempt']==a and prev['prior']==self.t['prior'][:SEEDS.index(entry.seed)]
                and all(prev[k]==self.t[k] for k in ('approval_sha','order_sha','args_sha','outer_sha','manifest'))
                and prev['binding']==decode(read(view(a,'admin')))['binding_sha256']
                and entry.digest!=entry.previous)
    def verify_order_condition(self,ident,previous):
        rows=self.t['prior']
        return (previous==(rows[-1]['digest'] if rows else None) and len({r['digest'] for r in rows})==len(rows)
                and all(ident[k]==self.t[k] for k in ('attempt','seed','args_sha','manifest','binding','outer_sha'))
                and ident['ticket_sha']==self.ticket_sha)
    def no_unresolved_or_prior_attempt(self,ident):
        os.close(directory(BASE/'runs'))
        os.close(directory(OUT))
        for s in SEEDS[SEEDS.index(self.seed):]:
            a=attempt(s)
            if not (absent(BASE/'runs'/str(s)) and absent(OUT/(a+'.done.json'))
                    and all(absent(view(a,k)) for k in (*PARTS,'room'))): return False
        return self.t['clear'] and ident['attempt']==self.a
    def verify_actual_tree_runtime_roots_and_order(self,x,m,ident):
        self.live()
        need(socket.gethostname()==m.caller241.HOST and ident['host']==socket.gethostname())
        need(x.ticket==self.ticket and ident['registration']==sha(x.registration))
        need(self.root==P(decode(x.binding)['run_root']) and absent(self.root))
        # Original launch241 checks the actual ordered distributions before reservation.
        return (str(BASE)==m.caller241.BASE and ident['scope']==m.caller241.SCOPE
                and x.runtime_pins[0][0]==sys.executable and len(x.runtime_pins[1])==166)
    def observe(self):
        try:
            path=self.root/'public'/self.a/'RECEIPT.json'
            self.ready.set()
            while True:
                last=self.stop.is_set()
                try: raw=read(path,limit=65536)
                except FileNotFoundError:
                    if last: return
                    self.stop.wait(1)
                    continue
                ns=time.time_ns()
                digest=store(view(self.a,'public'),raw)
                self.save('first',dict(public_sha=digest,observed_ns=ns))
                self.seen=True
                return
        except BaseException:
            self.bad=True
    def verify_desktop_precommit_and_live_watcher(self,ident):
        self.live()
        need(self.t['watcher_armed'] and self.t['exclusive_access_verified'] and ident['ticket_sha']==self.ticket_sha)
        self.watch.start()
        return self.ready.wait(5) and self.watch.is_alive() and not self.bad
    def match_exclusive_exit_directory(self,path,info,ident):
        fd=directory(OUT)
        try: return os.path.samestat(info,os.fstat(fd)) and path==str(OUT) and ident['attempt']==self.a
        finally: os.close(fd)
    def consume_once_with_desktop_armed(self,ident,intent_sha,parent,ticket):
        self.live()
        need(not self.armed and ticket==self.ticket and parent==os.getpid())
        raw=read(view(self.a,'intent'),intent_sha)
        intent=decode(raw)
        need(intent['state']=='BEFORE_SPAWN' and intent['parent']==parent)
        need(all(intent[k]==ident[k] for k in ('attempt','host','args','args_sha','script_sha','ticket_sha')))
        result=subprocess.run(['/usr/bin/nvidia-smi','-i','0','--query-gpu=index,name,memory.free',
                               '--format=csv,noheader,nounits'],capture_output=True,check=True,
                               env={'LANG':'C','PATH':'/usr/bin:/bin'},timeout=15)
        idx,model,free=[v.strip() for v in result.stdout.decode('ascii').split(',')]
        need(idx=='0' and model==self.mods.caller241.RUNTIME['device_name'] and free.isdecimal() and int(free)>=7449)
        self.live()
        need(absent(self.root) and self.watch.is_alive() and not self.bad)
        ram=resource30()
        self.save('room',dict(**ram,measured_ns=time.time_ns(),free_mib=int(free)))
        need(ram['net']>=ram['required'])
        self.save('consume',dict(intent_sha=intent_sha,parent=parent,ticket_sha=self.ticket_sha,
                  prelog_sha=self.t['prelog_sha'],consumed_ns=time.time_ns(),free_mib=int(free)))
        self.armed=True
        self.live()
        return self.watch.is_alive() and not self.bad and absent(self.root)
    def admin(self,term):
        need(self.armed and term['attempt']==self.a and term['ticket_sha']==self.ticket_sha)
        need(type(term['wait_status']) is int and term['state'] in
             ('EXIT_ZERO','EXIT_OTHER','EXIT_TWO_ORIGIN_UNPROVED','SIGNAL'))
        raw=read(self.root/'private'/('ACCESS_'+self.a),limit=160)
        prefix=('%s DEV_READ_RESERVED %d '%(self.t['binding'],self.seed)).encode('ascii')
        need(raw.startswith(prefix) and re.fullmatch(rb'[1-9][0-9]{0,18}\n',raw[len(prefix):]))
        return dict(status='MATCHED',binding_sha256=self.t['binding'],event='DEV_READ_RESERVED',
                    time_ns=int(raw[len(prefix):]),marker_sha256=sha(raw))
    def run(self):
        terminal_sha=None
        try:
            result=self.mods.caller241.call_one(self,self.seed)
            need(result['independent_status']=='PENDING')
            terminal_sha=pin(result['server_evidence'])
        except BaseException:
            self.bad=True
        finally:
            self.stop.set()
            if self.watch.ident is not None: self.watch.join()
        state='HOLD'
        try:
            need(terminal_sha is not None)
            term=decode(read(view(self.a,'terminal'),terminal_sha))
            admin=self.admin(term)
        except Exception:
            admin={'status':'HOLD'}
        self.save('admin',admin)
        hashes=chain(self.a)
        if (not self.bad and self.seen and all(hashes.values()) and admin['status']=='MATCHED'
                and hashes['terminal_sha']==terminal_sha and term['state']=='EXIT_ZERO'
                and term['wait_status']==0 and term['archive_declaration']=='DECLARED'
                and term['child_record_sha']==hashes['child_sha'] and term['intent_sha']==hashes['intent_sha']):
            state='PENDING'
        store(OUT/(self.a+'.done.json'),enc(dict(hashes,attempt=self.a,seed=self.seed,
                                                 status=state,finished_ns=time.time_ns())))
        return state

def execute_approved(seed,ticket_sha):
    need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)
    need(socket.gethostname()=='newslab-server-241' and os.geteuid()!=0)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    os.umask(0o077)
    os.chdir('/')
    return Site(seed,ticket_sha).run()

if __name__=='__main__':
    raise SystemExit('No standalone invocation')
WF_PLAIN_DEPLOY
