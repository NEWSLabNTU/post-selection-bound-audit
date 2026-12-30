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

BUNDLE = 'f229d37684232e3a686a1e0855fe04f42af803415b8358e866dcd1cf5d4c6541'
ITEMS = [
    ('delta_example/review.py', '78dabd586d6fdb3812feee5fe1cd8793d42a8a9da4e935800ec88bbb1b5c3629d2747b7bbe40a04d2a662d93ae48db717bfbdf6f6648bd397b5d747138034d2972389c79e695dcdbdb7bb72ac5bed1b9ddb052f4d942280eff6cdfeabe9d89fed9caea736dfba59809561a56f44bad6dd2bf116b51f6cb953244b664db42339eecededf5e462a94bdb9f31332be4a4fafc64b4aac6da54a35254236399adc7db9ac0ca454df205d9f5defdda4ffbc1c142d903b1d60776669e36072b256dc93e656c7d98ad870742ad0f1652c95c978fe2083f4d4d325d0d0fff7a3091ea60b9b533ad82debbb3bbd1cd3d719de985f02ca7c5f1d149b6d10b9e9582715106bd9bd147a45a0e0fb3c3379f82de87abcbf872f44b7c75739b0e07f07b33880f0727afe2a393e3e3d747af87bddeb460c6f47fd2050f474f53b1b452abe8b4d787df12567a3d2ef2be1282877a1e4f35177e51c22cc0aee7ee137f259346385644e8f69a190b4bb6f1db4a6157a5aab04f60f1f0d509ad2733f1c4e5a33036f43ba785602a546072bf99c490462ab0859a0a5a8a8d2da33e53bc8f5f097887d9483b0bc320596e833848d0aef8bf99e15f6bd64114c5fd403c59a10c281b44c41b2c010a8311a5729cccb290360c0e82a8d19004284592af8a62c1ec741606e3b3fd7fb2fd2f83fd37d9fe43f391c0d75700fbd5f16f414c8cbd9080197e3582064980f24c35f89002c7f6f2e06fa34b9e1275a137a20ca3ae20b85c89094cc683871fd280592b164b6b82fa384766818d3f907170bd8c4e05ad27927351a1e0cd8300381b70599a4ce704b5f14870931a61c306375cac70330d5a9b992c04f86c50ad354ba403cca4047559631d0f518d0e193709e3dcb9415b46031107207013cfc5362dd862c259df9c862699ea9572968b4de47d69cd0ac99915e19281465e911ce433e9d7df3a8ac440c65062a2dcb17dcb25095b20232604b6dd2e4588bba3be34fdc9d60a13077c05ba4de1e4965d69cb18b93ca448df38f744eb22a4e5c65d10ebca0c6e294aa4b2a234628ad1ea276370a1a2902d97b66c5288348010d05285f397c1bf6cf012c3711dc15805a4f23c5ea3161e4d62954870211346708e5018c9e032662a65d7478834a6331cc490c4c22a39b87cb8dcf046356d9247d8297918a5a9fb10fe0bd214690bf438bddce03c4c46c97293919ba401e53c886058f272545c57481146890249db91eb4202b62ab131059bec1b51424dd83f3c1e029f9936b6cd08527a026217028b0b435c137ff2d4a7611211c98009a29c4995ebf1e9111c111ec54308f6c3c6c435b17812d395b3440a95a19ace0bf608071a5d806bf09d69a533033678cecc2d73ad6cb62981224327430b110560013690a556e3e0e2c3e559f6cbd5fbabf3eb510625e0ea62f43e40304075af4f959f970c5269cebde9d6689b1c8bdd3a3738ddb6f93ac9b3095b3359bcc0610e387c11310d69d671a4cc2870733c97aa626c6ccdb966eb90b7909d32b02b39022425bd5150cc1cc5e7143724efb3ab9f6f2f479e7641d5c557213c02f442770c76a2b5dafafe6ef4637b2ba1f5394d07fa643070e0d2a22aa49aa7e910202ae51a0cb34f5cdd51a230e2bff1bfbcba7bc63fc4d8fddcff4b7fa00783c396a458ba8cd565402c9d1caf0783a83915a23de8e8f7436bd73319f0582ed6698a953e58eb62b510dd50ad696237924afbec2e9685defa04e27322ba185aea36bbbbbcbdb9fef5df34060d4717f7b777fef3e6f6ededf5f5ed47da8231b860661e82a6af5fbb93913b883cd365d8aa9fd8bd206fbd142a74cd4c10d3894de4b029e5ef86cc473e91c5004d96f31477365ba0448af68ee79d5177b73fa261802d63bd1d9aa82eb963df9230ad3cdc338a1bebb484aaa9dcfedf252213567428451ce0df009262e81b37f00b0989cd4abb6d971048dd3926ee10a1882b41bca8dd420b8a4d0b6d20c85b1a3bcfa02343162fbdbfe06725a6492b03d2da44c0992275e90209bda1a132a55f83e014a75c25857aeca66a15dc3c80cba57a4cc7aec0435b22cab45bd9ea4acc5137a26874599622974f71164311ce539e94d81a492a8158ec6b3a081a478a3c78a78853592cb7dd093a53d5f647ee5d07401e63c7f221ea6c15d432f7df82f037dabe051bf05159eaf2f901d44c77b676f249f543ecc6fca1f69d5c410b21db2e53f745281450e6ead9d2140a8454aba68078e413b6c451c8db2daf9dd55d4c230eaf50c6f56f01cdbf03630098b23f01dc86963fc439f42e7a9399ed0273b049df3280e7cf62fd4cff9ddb0934ffd2408bec1dbbd0d33900fe141e0fde9cc4edf2476e5e17ba2aa77e5ec952f0d4ac166108ca28babebc2436fbc3e8e08046d10bfa8f4086f51ae3043ad195c0eeea256ef596895e1c3afa562b48f1061dccdfd2ea48aa2b7e7e08f36d06c4adee041944699330ea80f2c4df1f5200ca620eb672b6a37af5ede0f813f1f4c7aebfe3f292779a7774d5b803b5ef63bfd7ad41c28eec54f13ede35c5f0e26e7476ef86a37f5c5c774b624c5dc58e7fb7ee7470054338734e07408f146c2601b40c06ca3454ab45d79d41c7310adb820576b4da929d66003924d41b9257a669e59f700cceeeecf21bf262656661b45b3572b355d3ba596bdff44a7c5d3170e238081e5e529e6ec15c6f25ede99e13fd9fccd4ee596a8b7c872dca6fd8a253ac1b33a4696d24df4b12a6d87934d96108643080ee16e7276c3a0ffe37c5ceb5d5bf9f577d88fd517225bdc2df691241661f94a458a57a95b35d74d634a0db42af05af7bcf09a6e8983d32a9baad041dd8b4192991507f34abbb2396c30db7ea361cab06b09c101b5747bca8dd11eebfeeb2dca4d9e8a1e398be13eade6bb89c5aeae6e1ba7c39babe3fcb20c22fb3f3b38bbf43eb48af04adf44a2d0be31c6a403b03c7cfea103d01509d58b025fa42bc5302a27802f2172273ef60e9f9879bcbeb518c7721bc0a3d6388f5084d84c649c7bebb02fb964264e738c985c97ca3e6fedb5973a8d2dfa8baac4915d65734f0b1145f3413fc9329e30dd629e774cf6ff5ded8008ec3798caf9f0917f890550a6342d23ec94bbd9889a7700ddab61f1caeee473fbf7fe83e89b8d78474e7ad66e7be3363219181e379b8020762bb5cad6cdab9dbf49ad6808b74d06bf513e7cc88fae513431fe64fbb9c5adef1d3edf56510430c1bade06a5a86401d6123448f3ff891a6d863b8bb5d3d9964f48e91653b920c7bfe9064b52495c904007c4a83185c0b3fba26713ce0b2a86c88af9b095f2d9626042e313ee364d47fdf972b111b01598351908570f18f83537cfca46c4f049d2040817aff01c1fe311c'),
    ('admission/check.py', '78da9d586d6fdb3812feee5f21048ba5b4a564d98edf82b245dab85b036d5a3469eff69240a0242a66234b5a9172ec6dfadf6f86b264390b2c70e70fb1453e339c19ce3c33cac9c9c9bb325f5bd7e333abd8e9559e59eef28d5570bdeaebbc1f56328dbd62d72ec44245a52c745e7adf15802f17ff0a2ecf3f2e4e4e4e7a725de4a5b6b8d2bd0475aeb85aa532b4f6eb6ac587e3498342e91a86aa3bb0cff0d8804ad1fc529aebf6f74e353fff02c15eefd3d76b8662761024321541e078a55079ba11b6e315bc1499ee5d8f19c0f64fea6678d7fbfce5d3f5a7b79f3e30c293880f8671e8cf67f3991f87f1cc1fcec7a7a370cec79c0ffdf9e9e0742cc2f16826a6237f361a8d233112d1c83f45a1894f7a9fcfbf2c2eaf8377cb0f8b2b46e278189d0a9f8f276234f5c7a793f12411c3984761321683301c8cf9689acca3f974e00fa279122662c4e7b3703812f3f19473d2bbba7a0f66cd87008ea228e17c262693d3e9703e88a7c36436190f269349924ca7b34934e7fe144c9bc7d351321b0d639f8f78080a87a4f77e717ec1e06ab28d8c2577d55a5aaebb126961bd829bdcf4b32a4dade1ab5f07d6d39325b6525bbfbcee29a12d5754bd6acdd583e54fa7bd2a956bd87323cbef89ad09fcdbaf17e7c1b7e5d5f2cd874570b1f8b67c8b8e13ebf2dbf262f9f79d4d2ee35ae6edf9dbf7b0bebc3a877d36b0fe7df1fb7eedfda78f0bd69a050789c8eaaf33dd179bbcaf576afbd8af32a94bfe3de09b61b019f445b6e9af652693bcbc17237c542d24aa06c3593f9459ff90d657966bbd7c493eff119cbf01d33e5c9f931e266e2f1689950911dbf9038df25838673d0b3e1256736de50f6756c9a512d6379e5662519679691b582d09896d870e6084aeca6c9fe7b0e2adc43696f742697b8f4cf388a7762952dad491cc33f68ea7aa39d258a177854094634905995f5a3c8b417bda7c7b52711549693b941895c4a985f95a30dc2f4591f248d8e4f69650d2df6f833b9d638d32533528e680ce808750349586aaa98d69757660a09e6bb91181ceedebb1e3711514b9925bdb39d88f484f64b17a942067134315843acf2d10e0b705dbc50eacdc8388a7d506bfd48a388d7faed86a912990d9bb52b0ebb1f9a1c49fcc1ca78a546abbf51552c29214aa5d5b120ecaaab528397806f8ae73686d29bc04126ecd75b4b2c9cdb9fb1feefee5bbf3c0bd3b3c78f0f4c3a7c3f1e94f62d43a267e981ef874f096787b0bda4f833b3aa724f66be94016654fbcda3e1565f60459ff14e5ebdbf8292df46decd8afcf6e3def37e7f5fec026168029f20c58ac7350c18a3e82da05c50a2f45d2b49d636f6d5cf4ae82e5d597c5efb6f2940ed698ca783792b154642646eea0be9d167db1fcd2411bef8fdd4417ef05c075692b4a0069b8189f650849a508f59d5ffdeda9ef379ea4327b70f3d2c57c279dfc295afa86e4979166d765251cc68a46302fe5bd6c72615f7628c4e320dcc1514dbd1565aef3284f9b842ef923ab6bd08666d027cd3e66e03fa576c7362c765003d634fd83b66a5c955765243ad5a80a2843f68304013e05013923b148350fa06f919f06863c67e39d42b450333db28a12dc270e6db51d390d782f16c84536319460dc688abfbcc582823f1df17d6078f460ab4244fbc0d486d3353b44ccacaf39b02b1058276afb16da273c8ce1a47c379c3ff44de33395fb3f84b1518eb1ecf44f4aeaeb857bd63c4c9b70e669cca035d990346db5df420ddcf877a6da711d6bbdd1fab7b8181944a9234b30e3413718311e758e8ef2aaad300c8a88b48819003de8307966af6f482c4b15e409b933f2ce33fe36d145024fa5d286047085125e967cd728e6a082dddcb59455e68fe803229fb154dd13f2c76395683c2e323632cf3c4d6be4b6ed1da8768b4a1147091454d1c6b4cea4d464072d64c600f38fe4084cc8dde4eec7c4d0a0cc4061d116a249981b12a582671014d32f8eb5e192210a30a70d6a4b9078bb4761bd41fc9d03bd29d3a25480c6c863b00f17d5393be69ab3b6c53e3b1a130e01482332a30498573fe350bc0c8f170570b96d4ca54660df50a03c153509c9c0c80d4f25ec0ab0d2c8d5205546ac2ea51727b7d99baf97171f1616b34e5e404d96c604a3c071707b79bdf87805bb37b7d94923fd026628ef7b2e339be00aa9056b6370d6f59028801c951dd2b9193020979d178442919b9b36c8d0c4f7c82c507c779bd553ccd54e69b15ec0b807250847390e481b6043432040c9cb446e45ec1abe7ad51291c13dca52301ba7cb17a8bb3b5121db40373c2abd5aa6c4d096fb0b822c198c06480c3a50703f43608b3c55fd025e1a4410f6955a05697e6f88f99835f67ae01e6148a664ffb847dd57bc8c15fba13ccd61268441dfbff3647c06ef241e543fcc006920e0eea0956d7096f3008518c7044f61dc100a14a7447b9217e6f1ae4d13ec934a66d01833205945117fae94bccfea91a0ed811d13289131a197d0b51d3cc226178bcb3f20a45f3e12e7e73115d51e8077c3b6a0a10695e0251420bc2a518cfd736e33c58eea8d1b80c2536a4db59f48796dacdcb2825c3eee9e262f8d6eaaaa35e44581d65093f507150e4513cde2bec39a1744b46b05b571df1d629f8d3b4773d58f019df9c02028f27fcf47b5383041a58b4abbaa0a81391aaff25ce3fb5e1f209db9144f811d0f5e759456f641388fa2aa90226ec4db39c178d61dd6cd2862409d9065d4b40b66da2aceb15e9af358d9ddf65ce9c49db99027705d0723bdf503586de350c5fc7ceafb87f1f5a1aee31b9b1cba6b4d400eb54929feacb0cbc1986c6c70ee0e0d2361a8baffd02ee0646a255e0ed466936d4820e8a63908be3e3b9ae2ea2a331bde63090503af31f550189afc8115f28c5893a3b98bb190125c082114c72916c32457e70e33d1a246846534acb21826c5fabd891d5892ee7dac751b2b8ca7f478f03427d4c08e8a1a79f87745770fe737c85fa8e4662e630c463424431cd18e0b52ed14b2c4067b2c2595e2f7a21d0ba02fd5d71d57eb0238d914c36f8dc4cde0eccea10a5e978307b1532675a812402e1c0c52cc0606a03011623efc17be288882'),
]
raise SystemExit(main())
PY_AB_DELTA
