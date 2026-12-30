nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'PY_AB_DELTA'
"""Pure-software amendment to the AutoBot rehearsal root. Never runs the payload."""
import hashlib
import json
import os
import re
import stat
import sys
import time
import zlib

PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PARENT = '/home/thsxw/cl436_womd_reader'
NEW = 'p12_29j'
UID,DEV,INO=1000090,2065,36447371

class Hold(Exception):
    pass

def need(ok,code):
    if not ok:
        raise Hold(code)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def clean(name):
    need(isinstance(name,str) and name.endswith(('.py','.json','.sh','.tsv')), 'extension')
    for part in name.split('/'):
        need(re.fullmatch('[A-Za-z0-9_-][A-Za-z0-9._-]{0,254}', part) and not part.endswith('.'), 'component')
        word=part.lower()
        need(word.split('.')[0]!='attempts' and not word.startswith('admin_'), 'forbidden')
    return name

def dirs_of(names):
    ds=set()
    for name in names:
        while '/' in name:
            name=name.rsplit('/',1)[0]
            ds.add(name)
    return sorted(ds,key=lambda s:(s.count('/'),s))

def validate(pairs):
    files={}
    for name,data in pairs:
        need(clean(name) not in files and type(data) is bytes,'duplicate')
        files[name]=data
    need(bool(files) and not set(dirs_of(files)).intersection(files),'collision')
    table=''.join(k+'\t'+sha(v)+'\n' for k,v in sorted(files.items())).encode('ascii')
    return files,table

def env():
    import pwd
    need(os.getuid()==os.geteuid()==UID and pwd.getpwuid(UID).pw_name=='thsxw','uid')
    need(os.uname().nodename.split('.')[0]=='newslab-server-241','host')
    need(sys.implementation.name=='cpython' and sys.version_info[:3]==(3,10,22)
         and sys.executable==PY and sys.flags.isolated and sys.flags.no_site
         and sys.flags.dont_write_bytecode and os.environ['CUDA_VISIBLE_DEVICES']=='','python')

def space(fd):
    v=os.fstatvfs(fd)
    return v.f_bavail*v.f_frsize,v.f_favail

def matches(fd,kind):
    st=os.fstat(fd)
    need(st.st_uid==UID, 'owner')
    q=stat.S_IMODE(st.st_mode)
    if kind=='file':
        need(stat.S_ISREG(st.st_mode) and q==0o600 and st.st_nlink==1,'private-file')
    else:
        need(stat.S_ISDIR(st.st_mode) and (not q & 0o002 if kind=='ancestor' else q==0o700),'private-dir')
    if kind!='ancestor':
        need(st.st_dev==DEV,'volume')
    return st.st_dev,st.st_ino

def deploy(files):
    flags=os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW
    os.umask(0o077)
    def anchor():
        home=os.open('/home',flags)
        account=os.open('thsxw',flags,dir_fd=home)
        parent=os.open('cl436_womd_reader',flags,dir_fd=account)
        root=os.open(NEW,flags,dir_fd=parent)
        a=matches(account,'ancestor')
        p=matches(parent,'ancestor')
        need(matches(root,'root')==(DEV,INO),'identity')
        for f in (home,account,parent):
            os.close(f)
        return root,(a,p)
    root,ancestors=anchor()
    before=space(root)
    dirs={'':root}
    keys={'':(DEV,INO)}
    pending=[]
    order=dirs_of(files)
    for d in order:
        prefix,_,leaf=d.rpartition('/')
        if prefix in dirs:
            try:
                fn=os.open(leaf,flags,dir_fd=dirs[prefix])
            except FileNotFoundError:
                pass
            else:
                keys[d]=matches(fn,'dir')
                dirs[d]=fn
                continue
        pending.append(d)
    for path in files:
        d,_,leaf=path.rpartition('/')
        if d in dirs:
            try:
                os.stat(leaf,dir_fd=dirs[d],follow_symlinks=False)
            except FileNotFoundError:
                continue
            raise Hold('exists')
    block=max(4096,os.fstatvfs(root).f_frsize)
    required=sum(((len(raw)+block-1)//block)*block for raw in files.values())+len(pending)*2*block
    need(before[0]>=required and before[1]>=len(pending)+len(files),'capacity')
    for d in pending:
        prefix,_,leaf=d.rpartition('/')
        os.mkdir(leaf,0o700,dir_fd=dirs[prefix])
        fn=os.open(leaf,flags,dir_fd=dirs[prefix])
        keys[d]=matches(fn,'dir')
        dirs[d]=fn
    ids={}
    for path,raw in files.items():
        d,_,leaf=path.rpartition('/')
        fd=os.open(leaf,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=dirs[d])
        with os.fdopen(fd,'wb') as stream:
            ids[path]=matches(fd,'file')
            need(stream.write(raw)==len(raw),'write')
            stream.flush()
            os.fsync(fd)
    for name in reversed(['']+order):
        os.fsync(dirs[name])
    for path,raw in files.items():
        d,_,leaf=path.rpartition('/')
        fd=os.open(leaf,os.O_RDONLY|os.O_NOFOLLOW,dir_fd=dirs[d])
        with os.fdopen(fd,'rb') as stream:
            need(matches(fd,'file')==ids[path] and stream.read(len(raw)+1)==raw, 'readback')
    for d in order:
        prefix,_,leaf=d.rpartition('/')
        st=os.stat(leaf,dir_fd=dirs[prefix],follow_symlinks=False)
        need((st.st_dev,st.st_ino)==keys[d] and matches(dirs[d],'dir')==keys[d], 'moved')
    rebound,again=anchor()
    need(ancestors==again,'anchor')
    after=space(rebound)
    for fd in [rebound,*reversed(list(dirs.values()))]:
        os.close(fd)
    return dict(state='DELTA_READ_BACK',files=len(files),dirs_added=len(pending),
                bytes=sum(map(len,files.values())),bundle_sha256=BUNDLE,uid=UID,
                root_dev_ino=[DEV,INO],free_B_inodes_before=before,free_B_inodes_after=after)

def main():
    start=time.time_ns()
    try:
        env()
        pairs=[(k,zlib.decompress(bytes.fromhex(v))) for k,v in ITEMS]
        files,table=validate(pairs)
        need(sha(table)==BUNDLE,'bundle')
        out=deploy(files)
        code=0
    except BaseException as exc:
        out=dict(state='HOLD',reason=str(exc) if type(exc)==Hold else type(exc).__name__)
        code=1
    out.update(start_ns=start,end_ns=time.time_ns())
    print(json.dumps(out,sort_keys=True,separators=(',',':')),flush=True)
    return code

BUNDLE = '325b12344be4f7c85816ad6187f3dadcf2ba262a29b30104307ba61769c99a1a'
ITEMS = [
    ('29k/launch_ab_29k.sh', '78da6d926d6fda3010c7dfe7535ca11a5aa5cc24ede810a2531eac623501445684d455569a98c52571a238095463df7da63c686de777fedfeffe77babbf6197ae202c944130d8f79a8cb8c83ae272c2de006c5ac41a24e53306f3e19b0dd02dbf00acebf6b9255a0b35ae34b7880d679bb05ba6060c0e300aa84893d670e60c9b528944c21460bb8d040bd4e677bf17016eacbaede7fbcf87c606130d0980ca3a3e5efb6f167efdabbfa9f6d9d857205ddeb6bad4e79a6643d82eebf2db24d91971538ded5658f5a3635fb7774863d6c05980623cbfcda1beeba3a71f7ae45e72420b687a98be7c4c1c1b0d381f19cb8e463a4c979bccf712c67a47412582a3e3460e1de1eb4d1c4c7c3d30c8f8526fe948eef7dfa6334c3961ba88cc9148f6dcf0adec9fe9df756393ad81e79cfceb1e3119bfad682f86f020ac38be9ec83118b0065a242acc95195c8cd1ad5825765f84cc3c6a48d81986850c6055fe6e52f76b9fbca1312d586f9edf56e8a972ac905e804741b7ebeae172579c60e9e51ba1bfe3acf625ab23066252a0c536de21999fd155ae7e58a95347c52caea4bf1a2ee4ed6052b1b2e99f61737edc965'),
    ('29k/worker_ab_29k.py', '78da95595973dbc8117ec7af40f921001382e27da88a0fb496b695b52515257b93282ad4001888b0000c830144312efdf774cf010c283abbebaa5d01333d7d4d1f5f83efdebd5b55257bcf4a7bb8f8d58e93171ad9ec99162939f4ec8bf16430b2439697054bb95d6ea94dc2b222a9bd67c5132d6c924776464b5af4debd7b675949b66345696f09dfa649a05fe59f530bbdaa4c52bdfa9db35c3f33ae9f0aaa9ff8815b71c132d0274d6958262ce78a957dc1aa1cb490fb3b52a278bd7703af96f569bd59db4bf1e2fa7e9ca4d4f73bbd8272963e53b7d3db9182e6a5757b79579339675b96d1b372cb5ff667613a1e4dfd3dcb22bfa024a2c5d96e30f4878bef4ec7babd5b7dc453e2f099ed9413c7faed7af3eb7a038b8e74954f02a07eeaed0e8e757bfd757381071cceaa22a4e6dee7d5d7ab8b4ff2644aaa3cdcea5dbe75acf7abdbb5bf597fc6dd371af960704a333083a073cef8607856d090151157ca6ecfe2a4f4b767c34502ff7d3f3355fb2ec40b01b79f562860311c4efa74369d2c668be1280ee2f974bc88e68360320a27fde9341887c3d160120ca3e12022741a0d621a4f2741dc27f3711c8f1ce918cd6e048493519f8cc8389844743e184e67a36830eac7e3f964108e47837138190fc86c0a22e2d1683c1cd159380cc3703e8e66b3a9635d5c5f7db8fca8f90d6848a67418cda7b3794416e3110d665332ef0fc2f9241a0f1783381cd2f1603199cee2c9b81ff72761308883d93c9807e19c0e1cebcbeaeaf2c3faf64e730c27419f4c4212c6d1624c0773506e368a67d16406f267b3f928e84f468361089af629681cf7c3f92c58c4a345349c2ce633c75addddadbfdcdc21b3d57b48a83e4859fdf2e5f2cabf5a7d11377ef1196fedf2eae6eb9d2f767a18f78e75f37573737d2b486e06435b27654a029a7a7141a91d5769ea85344d2127b694149ca48eb5befad6705dbd877bfc15e363adae713801b77df8bcfa0844aee37910069ec8574f5ebdd30545a5288ce3d587b57f71fdcbfa16c87f5836fc7312ce2b1a795003e2e411c9eb85887a19c99398f2d2588f2929ab827a49beab4a6e6cf0be574092261975ba6dd624dc52e0079b067946b300d48c9247c55f92158ca3f67142d34872cf23baa3f0bfbcf46296461e7949782dc1d8dc26bc64c541edd772b622757021a5d123b07e238115c9639293d45304a600b5043957793cf92fd51abd787c4b8ac84b5074521e703daa76691292127d5353e0063e8026bbed81c37eea61fdd20238e46f6eec3130c774aa90d23849be4381acb25c281f0bcd6b1378b5c39aa8b963ddf048e091149f0e78cbbccaa8d02aacc05fb00625b24a057379257eb825f9238dfca82a92fc51d41e633767252c3d5629296a1bfa3ec6ae6fa8a956a03449dfeb85105b0f79a46a2d8742f64c7de845ac3255d09c147f341a68335ac7896f3a1ec3c257cbe8795cd30e953e2a3da589648837eced12e94102259815cd93572b9d3370ce2e25a1a8b970f8d5b2ac88c6764e69e4e2bd255887bb36e64ae75cf04e6017d2bade94abf8af2009a7f6379256745d14ac70c529c531e13e58e93ee3aee25450c8b3dc2e0f3baad681cae6a56cca05eda1433352865bb770eefbde8278f1c38fe9f815546fe851992b96532507851464df16a1da39342002f544ecf7b6f4455e82ab5514d0c1c5d8eddaf465070d9a468a8ff08732a1de126a2279dd8441f7242c977705eab65c8acd860ace63d7763b5d8cdb94124e3d5c80ba25ddb7b7979a1f89fce05052ee761af9da34e4ac953058a990ea988603b932aeca93ff5414ac4b0aae8c9205026446a0b4da69a4a5347725851088af92c414a90b425baa3ca6042b5a5ff67134e04f78f72726d3172870580d4eda1eb1108cc2a6d44b1989b894c982ef70dc1736f85bc69e96d225f20ce60ab60c8d7564a488249600a7599098a64d5342c6fbba97d41b7566889c940dc83885e9f1e6d06be3119118608c0873bc23e9125acac525aabbab8a1de3b26c406315ca24a578276549b31d169dbfa275af8d36c8a684ab13dcef9f1eec9815f6939de4d061ff00c34ea761054ab8aaf11b8d181e87e301fc5168a2d3964dd2545fb754a0d36880aa1e910ba29ff8f8a16b8bddb6739bd5131e7e3852bf86785dbb81675ddb845666ccf3103a583bde4196ae7202b0fb0140015d49f6242feb846b0a8c5816ab3015f4647dc8392d4ab7dfc51a28c814a6570ee710ff10a3edd9a307fd31f2714b9e80d69f993503cf1855523854cc06b8d3936dd5982274d542d42067284fca6b5bdce8a02cce5854a5d454413a2460ac046bc8ce35735d8e32cdb801c38163484c5928f0bf92a9131f6c67bc47f3e7a480d47e843c00eca8d51297031447e546ba5cc83b43446bc24b895b8d6a643c1af7a50ecb71a8ab05dc1f558a871347e494641c69d7925347f4f0641c3aae37ea5820ed6d459c1ce3ce6c3d64756d3d0d1921216f1f828ebed0b02a4990d2a30040d6bd9b7fde7dbabe3ad9da0444840abc2b10883b8d3e3dd0337cf245aa2ad7eb2b265106880f873a71097ff785aebd923fc30dd429d851cf9225dbe760b60c2d5ba91560b88b0db71591b8d96d9d68bfc983801e69f19c7000279ddac575a322100fd080c206e9241c92b204d84471bd6b43994364d331408f14ef8869c143705595f8943047d008a002ca634a23eb535c1bc8d4b1690ad7ea38a66992059c530fb96d8c39929ee690c614c54b3d28327374514261004d490588cd958e52b51c1ee05e72814b94511a696b878b53bea277d55f486fd16981bbe44a9fa14e01b7e2911bce019dc50606952380ff79ab27ca4ae377ed38258fd87ff17c8b023888a2821c20f9638e2faea1b42868f2b80906ed13ff1acabf48d32e36ebd5ddda5fffe3e2f3d7dbcb6feb3af68f373ae76f18cabba997b5d75a8eb0eafa4ea248f80971872b9e748154438a7b2a7e557c2ae9caf5c6571ab5c21d78519d5652d6ee69886347aefe5084afe2503dd8eb7823104691befa5f5806ef1b313eb9c695cbf48359d8f08b282d4a21d5b67e0a8bdb64d69b4b6af4ff5d4ec7946f99614818641426a31260f5a93dc424872c4df22781d1959a9e1ade1ad8f04713aa3ea00dce9ea2a470e17ae9b2cf66fd7e43d12a55fb021017e096e2c9add93a50173777ba6589b91766570f2cf00e14121eeb318cbd0d47f13902734a7d59749b2d519f9b8f771e9646c73818894d51e28b6a07edb0d98c120ef0500c7e481313b013b69b7d080f68f750d93845a85e300c64105856fc288ba482f78210f35cfe35a08a2c6df2db8273c4eac1fedbd21e3472cbe2d0e6fe1354d5f233f65c1d61ad3f26c2fd13bc8e8f09ef1ef7e83f850d1a5f21bc0556b2a98aec5cdddc6011905b3a301a04db66a041f04916d8497c8d7735a716fe6df1323a84545af456572ad2ad45756511f9b0b9fed7faeaa819bf47577c4b28cc65225a3a564b826ac7914f02f744edcd598e10319581fc66bb0eefe6d3a327bef19c28e2243a20acd4d5bbf3736621cb32967be1ae727ed20c24bbb625baa4f6e403164d5759761c2d28487e69e91ea799f09d27a508a0fc246b80e4ed913d0152a80612927a50e3ca4649801814dac65afc418684e3da713246123dd718a86d067edaa957c427b9f428e17ebf825dff76b5de002cbdfbbab9d25166187a2491edb178ddff70b02e38e7b6ac270e56017893c5c091d50077e1818a991a3fc29ecbe2f27a1206e0a8f9a63a21a81567105e013c2cc5f72f2c503db024e3d8109ee86199922c88889d9c8b0a90dcf71f3a9d8796987d82df7c9aa682b0c775f0931dcdc1cb704d4ba72a636f0e2b39dd43b7a14be7df30ebe0bd409f791beee24b4654653bf7879cc9cf5b93b6081ce98247aa3e2b080f602009d4e5a39d5c786dcf5fbb27bda22eb1828be214aa202959c197aed34511e70e988f5ef1c1075cb65febc45979efae30e7e47e9c567c7b22cb04b43be4a12b88c06d39733baa28a8e412f1a54013c2125d18106941a0c8ef19026b158fcff783735541a1b1080aec2af881037f43d0530075ba6017feb8f016d00fac376de5144453bf2c768d09d418792d23ff5c353b9870bf6b5f8ad6a05e36f2d785e311439bb094bf8098da1fc1e9027ab65b870b77c5873de8e21926ec123a3a14317093f89ca3c657ac154b6cb75d19407cf9e3ff46485dae0872f271a8833392419567e0830adaf5f2fe0140bd0007be627b0f99d239ed65c340bc8c3777a19cdc932abb46f0ff11f4acc744f153eab26656bbd1e48749dd9af7d5e9379e95ec8e93a28b9fb6d8decf49befc4052d4e96432755aa36b1f1d2019de3bfab69c0739343d39120701d6b180cc17bf12f8bed8f47d4c04df575395fcfe7e7bc0ef2f6bb85657a649c7fa1fb3459341'),
    ('29k/source_ab_29k.py', '78da95586b6fdb3a12fdee5f41e48b24acec3a4f2701b240da385b63db6491a4dbbd6b18022d510937b22490725337c87fdf992129514edade5b14b1f81a0ee771e6903b3b3b7b27ff64e7eba67a5f358c672ba9b5ac4a960925bf898c5565b161b9aa56ac79100c06d7d059f0a52886b91282e96aad52c1d2072ecbd1cecece60205775a51a262bf7f53f5d95eebb2e7893576ae5da3f649dcb42b4abcaf5aade30ae59590f06b42d07d5965593d4bb7bcc4e0a070cfe5d4ecfefbedc4c93af37b3bbe94dcc2eaf6fbe9edf5cc4ece3ecf6eefae68f98dd4ea717b7f0f311ba930fd79fbe7cbe82e6bf67d3afb73189f897502bd9c42c49f537f88b8ac2cf4a946bf8d10f5c6549c9572266a51059cc2a25ef65c98b24af8a2c1e447d058d2592bd1399a82d553f9c7ff8384d3e4f3fbf474567b7b75fa6a8d005f49d5fcd2ea7b7775eefd5e5ec1f31bb99beff32fb74e7169198f441a48f224bf877a96396c97ba1417951aaaa28503fa913d759543c4b525114315b89d552a864c5eb982901dd4adcaf0baeda0328b15ccb224bf41895779a2f65495d4f4a36420d06e60cc6d8ec8c05277b4787079383a3fd499a667c3fcdb2c9782f13470707e97839d91d1f2f0f0f4ef68ff904460e8e770f8e8fd37492ef9e1ca493fde38c1f0483bbebeb4fb7097887c4ed1ef0bd0917c747e349ce2793e5c9c9c904e465627f2fe3bbfb93f1e1d17879ccd36cccf9ee61363e9a1c8ef3ecf0e468921da57b47561c88ca64da8cf0608f62a3431b03ed5e913dc8e56cfae902a73f93698327386ef594c82c8859a0535172252bd75cd74269d12430477ca79e86376b8d5f2bd1f00443181b65fdc37e1ba1340871b47778e486bd166f20c3f02b13856820e9f05b09489154400c36d8ac142422887b19ccae2ea6fff1d4febd924eab6e4b9ee2363a006917d3abbbd9dd1f7f49a02e20cc6546e74e7999c98c37c27518d9ae457a27b800771b0c329133d023b1211c2afe0491fbbd166983910b7109b9179d92d930d9c266530b9c154154b3e5a6119ac18e5d88876e7144fdb693169c9dbd964c829568d6aa6430c96a64129af2a9af51e27451d59306e3cc091bc242962262805f0cbf982459235d17b2c10e1d82b6398d8d74a3641d468bee44bc28eca9e84c18a6a43a9818bb40eb5e64e2909abb485be038181dec970524b3fd87ea28d205748d623b6ba82a0d793bcca528c025c6000638c09f3215782c1f505e19c03759b3ae0b110258873d1151640d696239b14954cb5287987dce88be1034e4280398d7e1dc802b6f1688627aad44c2752ae5d99d5a43bf163557bca9943e0b8318a3ea34888cf9dd423c366de4420c0c9d18c0d3a126d04ef37b10055694694ceb407d55558dd5ed01105128b085f1b09938374b838fd3f38be9cd08478245d4b93234abc03bd00a40fbb60dda0abf837c6132c8a5be37da5455a1dbfea8f32b38dbaa1f7cdfec8f033a8695162ce6c1b6c00ede608529d243b389f53c2df8c92909597a87b438f1abc0ef8b38ff7037bbbe4a2caacca6b724ae0816bde4586ca5372945c950486d92e1f749d2c3c136f68da8ce807f52d6160ab6e2ac01d09a5059ef218fde4a279a8e00012bcc61e276e569ab8b392fc57e8821e2a12c780e7bfa40bb88b6521a35b5811b380a32b46a613af6b581e4cca078c866830230657faa5912e37f4b7720c4aab2012a816e270e143a41d1d659c8a6d5d3bcad270b32b02c8d7dfb43a87d21ca102546ec6fed2e9d697164a8e50f11741b2951a01a1d07331b5249f31205c6611a0db964e8ebdad50b18a7e440630c49eed09dcfdb7783fe75b9074a44062c40efe05d007fa12bb6b4310c480ae426fcda3f9683525a605a028e3968026405e308c3ca42834a8e5dc56c59ad816e7d9302fcd728200096ab55652ace7cd666dd074cfb3d923662e535e903a86db91e46385b0a0808010ed930d2935535606c8c0b20aec45a0b5aeb028a01d66aa188c2e3065d21c03ad1039f6e28d8ce68af7cf811e109fb3b1b7710652a550a676fac0f2c76c39e1d6d45639951204a6ec6bc4f908d22f5c346cb9463e8609283e9cdaa9c0e2fcbfbb0e6cd03bab4a0fa02ec612b4f719c95151516270d998f80b0cd86ae6788e2bca871fd239e1911dd1039d3c5136d1b7070d5aa6efc68e74f18c6cee1bf1781fb43e5f1f3a5a336d85eaef3dcd8f1f9c598064482f74da898fed88d217240157557053cbbb5f208a27305c8dd59c90a9ec3fc059ad9e374cec666edc898da368cdeb0683e5e446d2fe58c0b06d33734e9ea1b173577fb79b2bb09e64c6e8acdcedec6fe7e6f7cd7aacad6299c1c0ce1df73da0ca6f8400806f93e6974d6f02f788bd72c0ae7c24a530440cdcee2091a9b243b10879c7633f15ada6e715595e8f9cb6b2854c9d7ebcf172318c50a12fe899b004805eae431989fd62348d9f0ad9ae4152594d615a5d735d78aa04d1734b177717eb5e9b6688bd2104d88cf43ecf3ebdc834496b5f9b595ccdb803154621f049cc16cf3b5394c1df15573451575b3fbd2810c0beea969879da66d6261dee272ba887679d44680491313c344ac7e4261ed095b0e4b986c2a2854d939dc37687604009d4905563ded5d13e898187a0edc0c1e04199c1ca0ab1143af327ad9d7cfc0783bd97ced2df26c1202514018fc3d65bd78a721b7bd439797ce11c814ac84c831079a1b998bac121e0ae340e0817ccdb54ee8ae6810b4b300ea70e6549be39f8e27c08d0d8741296be2bee12cb2dab1515dd568c6680b7dd0149e65b690fd2d94f42db70d8fb6d7509a0e210d6b7905904f126c6a1fd246ff95f525fc86b21abd474bccaee9521ce19b5acdd3c737a24257aaa1d2973e8e30b8908c871199df0ee5c13311df9751596f02f226b529aefdd735e72528ed55b15e95fa17252ae30d4796538381dae72a438cfac5ca5e6f62cfbf1e773a6bbfbc7c46d9c0413115172e5fcd3b010d38e5688cde03617201d7159a831962dddd07b78e5e187ee10295de5a9094b7ec1ce0131fd1ece991d661f8b51c2f0cec832b82f3255eef7c25620b2f6f5caa4da5e85dcd8d190d7304635ab689af772170965cde2774b15ff152e61037a695abea872893b4d83b397e837cdacc015f80daee7db1276eebb5b2257434c57139bba52fa3afc6db2fa19db04c0cdd82c01d3a27f29207efc0efb9e06003a1df3d23f4bd04a70615bd913e32ee2e5e43f24b2b77b4aef1412b44e1cf98914e207eb78bb141173e2a70f4d865a13f885ea2fe738f531e2fecf5ba016d46f710378f26b7e0ee42b8487707baeda1121613bd8bbc3dcbd0caf0f6e8e47f836035f72dda21a837cd03dce76923f7e63e329d899d1b6e5d977f2e8c1ee58dacb21e254e409278d0341e2a60f172e52e716d5662e0f79e92433ff8ec64c0440c934b5e68d1e179c31f85cf3dcbaa2c2acc3f9adf27ee98b4d44d6fa81c18c372c80bfcda6054eaf5aac797dd8ec8efb611ea2fded46c01728f5ca0f3e0ff3f6714ee'),
    ('29k/AB_29K_RELEASE.json', '78da6d91b16e1b310c86773fc5c1730388a2284ad99ab54bdf20a028320e7af119e7333a147df7cab10bb840170dbfc88f3f7ffeda4dd3fe74594fcbd9f6cfd3fe3bc4e9eb655b5e966d9aa5d9fce4abd9e497797e529be769b583c97a9679ffe5da7ad5ae7df79e9b787edf3e6131c14d906db38fd3f659f812ebb770d77f2eeb0f5b5fcf078994afbf0448693cb527ac12990bf56a392a846a559372083d6b2ede43d5d0536689714894b03490fbfce5b2aa3d60c1c96237f490aa0317282159aeda83617556c48e4c2db54c3d50f7c6b9a359e9aa4ea47ec3ce7239eae11fbf8d210f02b249954c6e052cc420ace0d921439690a0b58c912ad46292db286a02de7ba9edee7793377bfd90e3bbdb797bc0638b9d30084a6ad4073c66c60e183c15024d08492981702ed01c314534d6a8aa2575e67cbfd172f4f7b7c7384c258f404ae6d2a526b4b1b094003ae24eb1826bb40495323ba5e081b4c108a5b4d2b418fcc5f6ff9a566a414845bdd76450865f46e74e3c2c8d8b620b841075980f3696f0a085db08b1f61152e1fdeef7ee0fdc7eb749'),
]
raise SystemExit(main())
PY_AB_DELTA
