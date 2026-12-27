set -euCo pipefail
umask 077
date -Is
D=/home/thsxw/cl1266_mtr139_highest
test ! -e "$D"
echo NEW_ROOT_ABSENT
sha256sum -c - <<'PINS'
5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15  /home/thsxw/cl1254_mtr139/inputs.sha256
a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034  /home/thsxw/cl1254_mtr139/env.sha256
8d2cc57c505518befb9def10bdf86eb79dd3443df21a8934109a5321dccad590  /home/thsxw/cl1254_mtr139/tools.sha256
PINS
for list in inputs env tools; do
 sha256sum -c /home/thsxw/cl1254_mtr139/$list.sha256 --quiet
 echo MATCH $list
done
/usr/bin/python3 -IB -c "$(cat <<'CODE'
import json,hashlib,sys
from pathlib import Path as P
draw=json.loads(sys.stdin.read())
a=P('/var/tmp/thsxw_mtr_womd07_139_20261210')
inputs=a/'full_inputs'
items=json.loads((inputs/'INPUT.json').read_bytes())['windows']
for s in ('07','08'):
    root=a if s=='07' else P('/var/tmp/thsxw_mtr_womd08_139_20261212')
    for phase in ('formal','certificate','inputs'):
        base=inputs if phase=='inputs' else root/'production'/phase
        records=items if phase=='inputs' else (base/'LEDGER.jsonl').read_bytes().splitlines()
        for key,(n,f,c) in draw[s]['pins'].items():
            k=int(key)
            assert k<(5858 if s=='07' else 3645)
            r=records[k] if phase=='inputs' else json.loads(records[k])
            if phase!='inputs':assert r['sha256']==(f if phase=='formal' else c) and r['n_actions']==int(n)
            path=base/r['file']
            assert base in path.resolve().parents
            actual=hashlib.sha256(path.read_bytes()).hexdigest()
            print(r['sha256'],path,sep='  ',flush=True)
            assert actual==r['sha256']
CODE
)" <<'DRAW'
{"seed": 20261216, "python": "3.9.13 (tags/v3.9.13:6de2ca5, May 17 2022, 16:36:42) [MSC v.1929 64 bit (AMD64)]", "fixed": {"07": [[2764, 12, "56517fa05dd7d5cd", 1, 12, -1, 43, 43, 1.6979007720947266, 0.9457738529890776, 0.9455013778060675, 0.0001506805419921875], [5181, 511, "e79afbdeb0db03cd", 2, 13, 23, 57, 6, 0.009892463684082031, 0.02137431502342224, 0.005415141582489014, 0.014908283948898315]], "08": [[3219, 453, "49174637dafc4ea1", 2, 13, 13, 10, 10, 2.4677906036376953, 0.23010507225990295, 0.2304726243019104, 0.0004547238349914551], [888, 2000, "f8a00b44b671b938", 2, 27, 70, 6, 44, 0.012499809265136719, 0.012262552976608276, 9.974837303161621e-05, 0.006570637226104736]]}, "excluded": [["08", 5660], ["08", 5304], ["06", 1162]], "07": {"size": 5858, "random": [624, 3599, 1677, 4516, 4321, 5148, 4067, 3903, 1296, 5055, 2052, 506, 4952, 5476, 415, 3798, 4122, 2526, 4709, 3368, 2572, 267, 5261, 5387, 3532, 4726, 3575, 1132, 4973, 2831, 1079, 1208], "overlap": [], "pins": {"2764": ["497", "6d0cbb657c2fc52039c158821bf6e1618713fece6f6fa12b8e49c05c8390ee8b", "1c2afa68609e1f9b4c7caaa8a0c2a6f398f50b73a19bd1e2b153402d109d0737"], "5181": ["1210", "3bbcaaed18bb96cc290d4e017f331bec640b071e3af2833e47e8722a59536d24", "68d7a1a388c258198a8910747a3eb15d8d01bbd9ca8c05b5fb6ff9ad6aedd5a2"], "624": ["10", "fad08a2ea7a27bf8b094046a5b563880c032d49821234dd8e88b53c5463ac704", "754d58d0c355d3f1dd4084c4820cb6d5a34e78d78bb4f30271e88c14ca948c76"], "3599": ["931", "07712f5f805fe3f9eff186f50777bf76fd555f5a30420a250f638403c3d266ee", "f31a81b24da6b4ff0d75850ced5d07163d0917181d73d47241252d867c6cdc40"], "1677": ["1210", "547cb0baf9d0430a04560ce2a4413c820dc187e3d1e42359930f231e94caf601", "57bc0088bb9273d99ad8db3a3ed9d474ce7615a7567059bef835ee28265aeaf1"], "4516": ["14", "246106c5061095b112080db706bc2ace5efd2c1d6725a4c0aa1982668b53e2e3", "1c76dcc3b3057fdcc27cdfc47f7832f6ac829d8e6ddb489ddd690517d2416198"], "4321": ["14", "23cbd81582971f5b8234afe7e284ce155f92523a9948a5c3f1f0ad196639118e", "9957843cd86494d6086a219a5a5ea9840e1f90c376a5020115c5a22be552bd6c"], "5148": ["621", "84c03730ccc5fd6ac23ad3c2085219e59e5cec9e6520662fd75250d520b4e122", "ba535b10429a7c4767d019d39ebdffc7cc91fc3da54cf0093e82ca3e376c3770"], "4067": ["1055", "e127b2c5b3823af95111328cb9c12aff40f939e23efd03861e2111978d59044e", "72e08ef31d5c4d3c395b46a3e91389ff583fda667c672c8784ace3dbd5457254"], "3903": ["218", "23b347bcb88d4c0c51abef01c87b4bf359ce9096debe433b4623aeb6b5b50f0e", "baeb0059774a741242ad4a0dc338ce198f8ca268fa5961c19733e497810fb16a"], "1296": ["652", "9f3863c6aa3af1b04373998b20fae96bb5ff1cf6b26b9c75c612629dfc9d8361", "572380a154e2ce724ef405a75127bfcac484dc8b802801a46e8c41369165cf1d"], "5055": ["3411", "09f91a094294e6a5120bfe5b5b05c7939877bbd6af05ee4e431696c82fbf65cf", "3712df720fab12061e264c7555ec90f08588fbcf72156ac4ccf8096b6d2721ee"], "2052": ["311", "65f166307bb950a855d4e87420f746e0ce4bd947e49bceec5ca5b984eff1a7d7", "7d57bdc6d0d90b692904d55b14a5d783ecca14d3b066c904f5035332a45923ac"], "506": ["776", "e136a0ff863c59f8586f0d5e19edf9b89bfa6109758ee4ad794cdfc4345ca5e0", "3a46ab81bb43e7ad7739976850e6daa8d5108dbf66acbd2a75c1f17f32b26f27"], "4952": ["9", "24eb6ad1a45cac0db3fdaa2be39a88d51b2d56f4b8abd4e0014901e50b61cfa5", "c1e7102f1ef4170341cf15b0da28312df32bcb10f57b89faf36547249ff2cdde"], "5476": ["187", "3cb86a580327c5ba6fc4cd1baf3cffdaee25d3403d935d09dbde8ccead2e3644", "334c215ae15e3df4686cdc50c87e52c5174a7c22e63356b78400dd643f59321c"], "415": ["218", "13caa6072288de2529687613b665a190aec7391746eab8fda12b189b7ca9c157", "a1fbb22d1556f301a60ee9cffe9b08e60baa4b33729ee534afbd36b258bba3d3"], "3798": ["931", "c87b21546d02c9a7128ea055f9681d54fc4509b247c2cf2f5d318aad1461b323", "c07021f2d4410f847ae6723d82cc6b1a8f13c88b77681270c4d5abf94b0e709c"], "4122": ["24", "d0e4cbce0b73cd1d7993c4dfdef173111761d844f6ebdbb088321463b6355cc8", "c4ae754b45d84e8afab45fd2955a1dace6e1707994fbee5a36ec4a41118fa7de"], "2526": ["2698", "ffcb125b53332d43db18447c875b7527ca01d16cff27a51ba49a57f99a9925cc", "2d6c8eb703cd3b4d80e8b5ed5c2d768f57fa94965b7778daa984389d24c21773"], "4709": ["63", "92bbefbd769837ab7511e18740e9107e3669e966084436e0c5ca2ed575e7fa2e", "5608b65b0863b29b55ce830e847b56a284d97a96c8fbb77a6796a2a27f224931"], "3368": ["714", "23937f6e811dd755cf37b56321f9b093df1bb2be6c06de5c09c1da1a627f4fd2", "c4fab93f71557355d6cf44ab47a469373013eba1160c033115fd5679ab55929f"], "2572": ["30", "d2fb252d8b4a2b13f173ce3493f05e80601384987da535601a825a66830a17c6", "d3c026afbd7a7958fc810af2c486e50e83ece37d5f3bd5c497aded9ab648a24a"], "267": ["10", "18614648f3b0c122508f2aaaeacc14790e6ffa79f79d537e97cffb0a3947323e", "435cf53f9c3371091c0b6d6cabede605e8dd3b2163ff8b48c123ec07b531e358"], "5261": ["14", "7028fd7c1e7f899c4804cd4a43574578847ebc70d92530573915d4d26aaa2bb2", "d6a170d53e63d62f78d80cfad12fd220d8a66df838079c9d5aabeba17fb23fa8"], "5387": ["156", "8472e6af05feaee142216cd4f294d452fd2b0c2a8fc98f17b4a717e7c6df2826", "54137e804936c938fe594c328e3335fd6dac8add1b243eff0f43152e3647f9ea"], "3532": ["621", "ec341143803ad317d1e229212b45f9320756b2c36a3af63f51fc13ec7df0b502", "a8e67df936232608f0bc75c8d99cbb80cbfc2ad1cc0f88314210ab8090d3e0d1"], "4726": ["2233", "16f2016aad695508d29f509a8dd9b3f7bfae709a1766c0037f31574060228b79", "bf1bbe804fd08f7202afb5c479405df8cae37666a4cfecbfa396fb5e8a17dee0"], "3575": ["19", "f6eb5d92bea1ad86f83474be9a8d00b4b3d093a93aec85a3be8cef4d012021d0", "411c8ecef5c9c949815bacdf4fb32ae59a379f4ebcb575b5ed1472283c8e08b1"], "1132": ["30", "285d2673bc40e595412c1dbe2e70cc0a8ed4f41801643b47a8dec503a2689896", "1ff33b5e8041d4c198b08e4edc9ed13d595fa92337ebafdd4f0404b377dfc7f0"], "4973": ["2977", "1cf29495f8d163a57b6fc671727b716031c840cf22a4c695c540e5aad5bb24e7", "7a2d8333617df955bdb60d807da61b071fba1161b6975c9dfe92a330ed58703e"], "2831": ["776", "f9f8a3f7d75ecb72d732a72f0964240e39c8810cea99ce6fbcb7260baef29090", "8821530d719467a5e00947c4589f61d169329ae8dc3bee352f264d3aad90eaad"], "1079": ["30", "61436a4934b9f26d1d0c6f3b87fcf69936d6b544ac19e5540c53c21dd4cff354", "e24d1d3bbe825020adc721a75fe47162ad2441efc1b4cfa01fef978104ba6c7e"], "1208": ["3411", "f63ced077b47e3310b062ad25b8347f9449117b86e6548bdfc57fc1b79478dd7", "fabdd7253b73216bdf3f3f076cd7287d373a3e1189b31d618676cbe9b41bb018"]}}, "08": {"size": 3645, "random": [1794, 1985, 791, 2238, 2845, 3550, 3124, 2932, 2315, 3091, 1706, 220, 448, 426, 1910, 943, 2476, 882, 2125, 3001, 3298, 1574, 416, 1486, 3365, 168, 183, 2320, 208, 3123, 1793, 2501], "overlap": [], "pins": {"3219": ["1086", "c394b59852767d2aac06728dde31e78b87253f9019d7abde9bd61b0033cee30c", "24466567ba6b840553cfbd4bde657a3899910c4ef8a8ba6d11e3fbb20d317119"], "888": ["2295", "431b4fefac689d3af730f3a8a48f8f6b6c23500872d038cea2b12471f01c7aec", "39c0ec0dfb39312d2914546784ff8526ddddef4dd1d575fd503c042f3a89ac37"], "1794": ["125", "7431b0869d6a01cbc9a0f9b57b764fd45f4e98aeb4a9bd77c9bcae46e7fc348f", "46ab916eb14357dd4f9f44bcd02ba00d91f92f21de4ddc303093c4ed0ab6a0f4"], "1985": ["32", "aae39bb5d68edaadd8ef6b9a84ecce2c14b391ff8c6ffcefed58d234d7b13160", "c7afd13a6195b18d2ce0d9e9c0edeedcf14746a55b27d9b7a8b78cbbbbef5668"], "791": ["18", "e82a69ca2efe7f660ad1350f507e2d0a5e796bde34dc370b4773757d5bd6c557", "fe6f37ac19ee66ad3279d5b2d25e2e2331498c472d220153e624ea4371c55e75"], "2238": ["28", "85e57d38cc03b895129fba1ba0215cec5f4c60ea087d8892f53f014289932be3", "cd0b9e53d3e30387b6ddb714ed60cf252859afed57247a5c6d9b053109bff96c"], "2845": ["30", "157a69a0588888c601687f0b19897f741ed917e7e491b5bea2ca1e4df3e72946", "cb0f97e8801f788999d1f6a8c7f72bb3c7e38e85e26c6813e198fe9d6f79171f"], "3550": ["590", "6209145d0c161aeaf70f818a9abe880f573053391606ee7a55bc205cfde21c3d", "1a76c29cc322f43e8478b416a66e3dd8d98c50a7f9228067ca9933bd37b8ef92"], "3124": ["1117", "cb635623ef9218f54133d05391093b81b90054ffa3079e940c6071b359fe1fe7", "48afd7ed2d34d3c37c3eed60a4d6da0fcde881a68565d40f2185bc6d23d5120f"], "2932": ["6", "f05664608fecafe2b20af09b378cbc128fe4ef88f0dedc30465a94d61f2cb943", "f1b86067b3fe3bdd4970e5bb489b198f84fa7b33965c72a3093b07a73072d644"], "2315": ["7", "35a5c09725e9b778de8a7d5482010a84fc6765ffd93259a11e342fa1ee6934e2", "c592c7eccf9471dc8f383f2162e89c457249022508b58d9fce59af9fc72eb93b"], "3091": ["28", "70ce67e18d53ddad4ffadcac0d5bb753b792783a580149987e9a36022f579996", "767668457487131a0fabc42f6b9760075efe96a33d8be9cafbbde3e1092b3a44"], "1706": ["29", "1d753af62b2ccb95cc6441e707560406ac34e4b8b606c52ad0410258d4894e53", "29c68adb58b67503d7d98d44f0e3641f65b0ee2d811f7e9d3caa3bd0e5ac5373"], "220": ["19", "2324263aa291ea05b6a7e6b5a76f05d9531a75331d9651401f8ee3ea1764b948", "fd6104902526b24d930c35a7056c78e58840521346de24d08ff466a082d3cca3"], "448": ["9", "612a26680bcf622b3e07152a9a6167b9a68bc1951670d90a873c693bddf7961e", "3fba2f0dc8e3ca42b56c6f178eea625ea4e0f78dbba0cd036629e06f55fd5b0f"], "426": ["21", "3c57a1aa463eb23a3ac720c981291548b721de98818d48b3efb5dce58381a423", "4a917248b12a462c8931830bb175f189b4979490de3687ad80d2d9bc7a9f4e53"], "1910": ["23", "74abcd2beb015e761af145f0247d6c5292cfd42e12f53596c3989f5fdbc8f086", "1dbb8bea17ccdb7429f5e090f499fb71076a98762a8f9ef96a3a7b9389647c62"], "943": ["1117", "4b3d98eb39888b943d960254f4a993fbb25a3c250ed3e23b969a64ee80dae60b", "1d5f121c49caef8aaf681155097231b913212949cdb69b3e15e46073905eb004"], "2476": ["11", "864bc5afebdd24610b9344e2b2ee531960795d042cea56e3cf8a2c1d03164016", "82ac6a53196e60d396fe37ad977e01527c32fb05d10d9a0b26ddf594b954ab27"], "882": ["1179", "f6666607b486e015fdd3b6b48c6877e47d5613b3f406bca18204567cb01f58ce", "89bc3e165bf40f15b755f425928eb30d5c04cf8ce5e72f772f6b0351a34886c5"], "2125": ["342", "c17a41da9febb1112b17df0ec2e933ff757949ebf92944f3bc6673bde56de57c", "23369da8747c54e1e800c0079791ac4a38e8202e0e3dee013f25887a9128ffd3"], "3001": ["25", "ceb46054c1d1ecaaec947961d30128d18f20976e71d55daa21d7a2ccd7731217", "b536dd0a60b1033d2dbfa2c5ed14e6c65403e0a2c795ee50029fe6474104549b"], "3298": ["1427", "c42ef99a4cb3e82cd2cb9ddcafcc527d5f00a27b8dfe408f9e0d2cea5e7332ac", "bc6b12d24d4b42a60ef2112a97e76bd09633a41307045a87de3dd4e4a6f0680b"], "1574": ["218", "393983ce4769dc3c83d8c7f30bff51b4fa9f3d03e28df2d1c2340a97aa39df6c", "9259ea362d076dc025cd8da6dc0bc41d1a39650901c52431e63987d85536f251"], "416": ["13", "349038f94f886f71a63d9382956f8b2c4583f4f7222e1ffa6fb8c50f9b3bbe60", "884b6301e93dd412c11c702a817d720d53d76daa7cb733b5eb1668dca671b469"], "1486": ["31", "26ec4fd03a72259b1828805674451315f27a0a1290a009f15c688bf47f66385f", "d3073c936d5101a2b30940e71d8e637e8bcb3bd53750ea0ba5dbc4aa356c1609"], "3365": ["26", "6efae6deb1be4774dcc5887fe5def786a5e93120d3c0907e6d835fcb5e4150c3", "8af260b0ddbc6f5410dd8962795e0e89a93a0554b964d82aef9542c1934760c1"], "168": ["25", "ed4a2c87cc403227af962df64fbf8b6ab85bbbedbed9e309062878e195114b35", "43b00b02f0095c24e14fe83619c5fd8abe3f7c1f102dabdf386f249e0db1a77b"], "183": ["311", "7e0ce92653a73bd62a5621f87bd97894a01d4b8cc023272a56a9356c176814a5", "480cc8d6ec0b178bc41b95323321a04dd7c6bfbd5538d938909d78d7173f01d0"], "2320": ["373", "13bc42b73d768e37361860f9cc8a307d2cad5dc51f56773ebccbaf03dea5c95b", "afaa6bd0c9350813d5abe03c9ec07653833a56900d53a7c8203d8abb9345de86"], "208": ["24", "e01c4ade8d1a688153c24f4d6849477172a587534f21b8b14d5d1a50cc34af5f", "297384fa3fcaaa44d853caf40fdbda774d6005df4a600e5e8847b22c774d91e2"], "3123": ["22", "2534f3226cdc1fc7ca4b04054011cf9d07c6b1df8b73b4d66e344ed63ba1edec", "03d9d4dc51b635c6b06e98f4dbfcb05afd7e055a50f2cf68fe39b378cd088838"], "1793": ["869", "0e8bfb1bd47ba07b2e8ca4713fdbb05ce8b345a381adb8bb2df4098157b68fe1", "f7957b29dbcee5564d2a38c6d25cf8aee2e5b5e2c2a335bda58eaafb0f4be24b"], "2501": ["993", "2fcd5cfca22f405e27e4f64b37de257c8d09a15e9237bcfae8e67a097978d104", "9aa77df9cde3f298da42d18245db88d4df93ba770924fcbab69e7d352cf4ce74"]}}}
DRAW
mkdir "$D"
cd "$D"
cat > highest.py <<'FILE'
"""CL1266, selected windows only."""
import os,sys,hashlib,json,io,time
from pathlib import Path as P
s=sys.argv[1]
D=P(__file__).resolve().parent
R=P.cwd()
A=P('/var/tmp/thsxw_mtr_womd07_139_20261210')
sys.path[0]=str(R)
from importlib import import_module
prod=import_module('production_s'+s)
b=prod.b
np,T=b.np,b.torch
def say(key,**kw):print(key,json.dumps(kw,allow_nan=False),flush=True)
def require(ok,what):
    if not ok:raise RuntimeError(str(what))
def load(p):return json.loads(P(p).read_bytes())
def sha(data):return hashlib.sha256(data).hexdigest()
def eq(a,b):return a.shape==b.shape and a.dtype==b.dtype and a.tobytes()==b.tobytes()
def order(p):return [json.loads(z) for z in p.read_bytes().splitlines()]
def diff(a,b):return float(abs(a.astype(np.float64)-b.astype(np.float64)).max())
def build():
    from pathlib import Path
    RUNTIME=R
    S07=A
    RUN_SHA,CKPT_SHA=prod.RUN_SHA,prod.CKPT_SHA
    if s=='07':
        cfg = RUNTIME / "config_s07_a0008.json"
        _, values, _ = b.load_run_config(str(cfg), RUN_SHA)
        expected = {k:v for k,v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
        if {k:os.environ.get(k) for k in expected} != expected:
            raise b.Refused("production environment differs")
        shared = RUNTIME / "shared"
        old = Path(values["unitraj_root"])
        values["unitraj_root"] = str(shared / "src")
        for name in ("upstream_config_yaml", "method_yaml"):
            x = values[name]
            x["path"] = str(shared / "src" / Path(x["path"]).relative_to(old))
        values["mtr"]["anchors"]["path"] = str(shared / "intention_A.pkl")
        if b.sha256_file(values["mtr"]["anchors"]["path"]) != values["mtr"]["anchors"]["sha256"]:
            raise b.Refused("anchor digest differs")
        if (b.torch.__version__, b.torch.version.cuda) != ("2.11.0+cu128", "12.8"):
            raise b.Refused("production Torch or CUDA differs")
        mods, entry_code = b.import_entry_package(str(shared / "entry_evo"), values)
        path = RUNTIME / "epoch=040-bc707b8aed7014791.ckpt.replica"
        receipt_path = path.with_name(path.name + ".tensor_digests.json")
        receipt = json.loads(receipt_path.read_bytes())
        if b.sha256_file(str(path)) != CKPT_SHA or receipt["identity"] != b.REGISTERED_IDENTITY:
            raise b.Refused("checkpoint digest or seed identity differs")
        ckpt = {"checkpoint_path": str(path)}
        run_record = {"terminal_native_seed": b.SEED, "completed_epochs": 40, "global_step": 76040,
                      "source_receipt": "241 SSH #6681/#6697", "tensor_receipt_sha256": b.sha256_file(str(receipt_path))}
        model, nms, info = b.build_route_model(mods, values, str(path), receipt)
        b.torch.cuda.set_device("cuda:0")
        ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
                 "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
                 "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
                 "checkpoint_sha256": CKPT_SHA, "checkpoint": ckpt["checkpoint_path"], "epoch": 40,
                 "run_identity": b.RUN_IDENTITY, "mtr_source_sha256": info["mtr_source_sha256"],
                 "nms_source_sha256": info["nms_source_sha256"], "anchors_sha256": values["mtr"]["anchors"]["sha256"],
                 "run_config_sha256": RUN_SHA}
        adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")
    if s=='08':
        cfg = RUNTIME / "config_s08_a0004.json"
        _, values, _ = b.load_run_config(str(cfg), RUN_SHA)
        expected = {k:v for k,v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
        if {k:os.environ.get(k) for k in expected} != expected:
            raise b.Refused("production environment differs")
        shared = S07 / "shared"
        old = Path(values["unitraj_root"])
        values["unitraj_root"] = str(shared / "src")
        for name in ("upstream_config_yaml", "method_yaml"):
            x = values[name]
            x["path"] = str(shared / "src" / Path(x["path"]).relative_to(old))
        values["mtr"]["anchors"]["path"] = str(shared / "intention_A.pkl")
        if b.sha256_file(values["mtr"]["anchors"]["path"]) != values["mtr"]["anchors"]["sha256"]:
            raise b.Refused("anchor digest differs")
        if (b.torch.__version__, b.torch.version.cuda) != ("2.11.0+cu128", "12.8"):
            raise b.Refused("production Torch or CUDA differs")
        mods, entry_code = b.import_entry_package(str(shared / "entry_evo"), values)
        path = RUNTIME / "epoch=040-bc75ecbce4eb34e50.ckpt.replica"
        receipt_path = path.with_name(path.name + ".tensor_digests.json")
        receipt = json.loads(receipt_path.read_bytes())
        if b.sha256_file(str(path)) != CKPT_SHA or receipt["identity"] != b.REGISTERED_IDENTITY:
            raise b.Refused("checkpoint digest or seed identity differs")
        ckpt = {"checkpoint_path": str(path)}
        run_record = {"terminal_native_seed": b.SEED, "completed_epochs": 40, "global_step": 76040,
                      "source_receipt": "NAS replica epoch=040-bc75ecbce4eb34e50.ckpt.replica sha256 372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6, tensor receipt sha256 96dccc6b15c56b5b2808817e44e2b6bd71ca0cff3e1715be5e54d5b413e4dba7; terminal judged from the NAS replica and receipt (CL1017-17)", "tensor_receipt_sha256": b.sha256_file(str(receipt_path))}
        model, nms, info = b.build_route_model(mods, values, str(path), receipt)
        b.torch.cuda.set_device("cuda:0")
        ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
                 "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
                 "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
                 "checkpoint_sha256": CKPT_SHA, "checkpoint": ckpt["checkpoint_path"], "epoch": 40,
                 "run_identity": b.RUN_IDENTITY, "mtr_source_sha256": info["mtr_source_sha256"],
                 "nms_source_sha256": info["nms_source_sha256"], "anchors_sha256": values["mtr"]["anchors"]["sha256"],
                 "run_config_sha256": RUN_SHA}
        adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")
    return adapter,ident,entry_code
inputs=A/'full_inputs'
manifest,selection,_=prod.load_inputs(inputs)
hdr=load('production/formal/HEADER.json')
identities=[load('production/'+p+'/RUN_IDENTITY.json') for p in ('formal','certificate')]
if s=='08':identities[1]=identities[1]['part_A']
for ident0 in identities:
    require(ident0['s4b']['verdict']=='pass' and ident0['model']==hdr['model'],'original identity')
records=[order(P('production')/phase/'LEDGER.jsonl') for phase in ('formal','certificate')]
def get_prediction(k,h,r):
    raw=(R/'production'/h/r['file']).read_bytes()
    require(sha(raw)==r['sha256'],(k,h))
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:
        return json.loads(z['side_json'].tobytes()),{key:z[key] for key in ('traj','probs','top1','kept_ids','kept_traj','a_type','o_slot','i_index')}
draw=load(D/'draw.json')
pins=draw[s]['pins']
adapter,ident,entry_code=build()
require(ident==hdr['model'] and entry_code==identities[0]['training_entry'],'production model')
def settings():
    return [T.get_float32_matmul_precision(),T.backends.cuda.matmul.allow_tf32,T.backends.cudnn.allow_tf32,T.are_deterministic_algorithms_enabled(),T.backends.cudnn.benchmark]
original=settings()
require(original[:2]==['medium',True] and original[3:]==[True,False] and os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE')!='1','original precision')
highest=['highest',False,False,True,False]
say('READY',seed=s,model=ident,original=original)
fields=('traj','probs','top1','kept_ids')
def forward(mode,sz):
    if mode=='highest':
        T.backends.cuda.matmul.allow_tf32=False
        T.backends.cudnn.allow_tf32=False
        T.set_float32_matmul_precision('highest')
        expected=highest
    else:
        T.backends.cudnn.allow_tf32=original[2]
        T.set_float32_matmul_precision('medium')
        expected=original
    require(settings()==expected,'precision setup')
    say('LAYOUT',seed=s,k=k,batch=sz,settings=settings(),actions=n)
    parts=[]
    elapsed=0
    for start in range(0,n,sz):
        keys=acts[start:start+sz]
        x=b.editor.build_actions(S,C,keys)
        if mode=='highest':
            for i,key in enumerate(keys):
                j=start+i
                require(b.editor.tensor_digest(x,i)==meta['tensor_sha256'][j],('tensor',j))
                require(b.editor.check_identity(m['slot_ids'],key[0],key[1],m['cand_ids'],key[2],m['target_id'])==meta['post_ids'][j],('post',j))
        T.cuda.synchronize()
        t=time.perf_counter_ns()
        y=adapter.forward(x,arrays,m)
        T.cuda.synchronize()
        elapsed+=time.perf_counter_ns()-t
        require(settings()==expected,'precision changed')
        if mode=='medium':
            for f in fields:require(eq(y[f],gold[sz][f][start:start+len(keys)]),(k,start,sz,f))
        else:parts.append({f:y[f].copy() for f in fields})
    say('TIMED',seed=s,k=k,batch=sz,mode=mode,ns=elapsed,n=n)
    timings[mode+str(sz)]=elapsed
    if parts:return {f:np.concatenate([z[f] for z in parts]) for f in fields}
def compare(a,b):
    dc=np.abs(a['traj'].astype(np.float64)-b['traj'].astype(np.float64)).reshape(n,-1).max(1)
    kept=(a['kept_ids']!=b['kept_ids']).any(1)
    change=a['top1']!=b['top1']
    def detail(j):
        def top(z):
            q=np.sort(z['probs'][j].astype(np.float64))
            return [int(z['top1'][j]),float(q[-1]-q[-2])]
        return [int(j),float(dc[j]),top(a),top(b),bool(kept[j])]
    return dict(peak=detail(dc.argmax()),over100=int((dc>1e-4).sum()),over1000=int((dc>1e-3).sum()),flips=[detail(j) for j in np.flatnonzero(change)],kept=int(kept.sum()),target=detail(case[1]) if case else None)
for key,(count,hf,hc) in pins.items():
    k=int(key)
    item=manifest['windows'][k]
    m,arrays,digest,_=b.load_window(inputs,item)
    acts=list(b.editor.enumerate_actions(m['slot_ids'],m['cand_ids']))
    n=len(acts)
    require(n==int(count) and k<(5858 if s=='07' else 3645),'frame')
    case=next((r for r in draw['fixed'][s] if r[0]==k),None)
    if case:require(case[2]==m['window_id'] and list(acts[case[1]])==case[3:6],'fixed')
    S,C=({f:arrays[p+f] for f in b.AGENT_FIELDS} for p in ('s0_','cand_'))
    gold={};timings={};metas=[]
    for h,r,sz,pin in zip(('formal','certificate'),records,(128,1),(hf,hc)):
        require(r[k]['sha256']==pin,'shard')
        meta,pred=get_prediction(k,h,r[k])
        require(digest==meta['input_sha256']==item['sha256'] and meta['window_id']==m['window_id'] and meta['n_actions']==n,'input')
        require(all(tuple(int(pred[w][j]) for w in ('a_type','o_slot','i_index'))==tuple(a) for j,a in enumerate(acts)),'keys')
        gold[sz]=pred
        metas.append(meta)
    for f in ('tensor_sha256','post_ids'):require(metas[0][f]==metas[1][f],f)
    F=forward('highest',128)
    H=forward('highest',1)
    for z in (F,H):
        require(z['traj'].shape==(n,64,30,2) and z['probs'].shape==(n,64) and z['kept_ids'].shape==(n,6) and np.isfinite(z['traj']).all() and np.isfinite(z['probs']).all() and np.array_equal(z['probs'].argmax(1),z['top1']),'outputs')
    comparisons={name:compare(x,y) for name,x,y in [('FC',F,H),('FF',F,gold[128]),('CC',H,gold[1])]}
    say('COMPARED',seed=s,k=k,window=m['window_id'],n=n,groups=['fixed' if case else 'random'],results=comparisons)
    forward('medium',128)
    forward('medium',1)
    say('DONE',seed=s,k=k,n=n,times=timings)
say('FINISHED',seed=s)
FILE
printf '%s' '{"seed": 20261216, "python": "3.9.13 (tags/v3.9.13:6de2ca5, May 17 2022, 16:36:42) [MSC v.1929 64 bit (AMD64)]", "fixed": {"07": [[2764, 12, "56517fa05dd7d5cd", 1, 12, -1, 43, 43, 1.6979007720947266, 0.9457738529890776, 0.9455013778060675, 0.0001506805419921875], [5181, 511, "e79afbdeb0db03cd", 2, 13, 23, 57, 6, 0.009892463684082031, 0.02137431502342224, 0.005415141582489014, 0.014908283948898315]], "08": [[3219, 453, "49174637dafc4ea1", 2, 13, 13, 10, 10, 2.4677906036376953, 0.23010507225990295, 0.2304726243019104, 0.0004547238349914551], [888, 2000, "f8a00b44b671b938", 2, 27, 70, 6, 44, 0.012499809265136719, 0.012262552976608276, 9.974837303161621e-05, 0.006570637226104736]]}, "excluded": [["08", 5660], ["08", 5304], ["06", 1162]], "07": {"size": 5858, "random": [624, 3599, 1677, 4516, 4321, 5148, 4067, 3903, 1296, 5055, 2052, 506, 4952, 5476, 415, 3798, 4122, 2526, 4709, 3368, 2572, 267, 5261, 5387, 3532, 4726, 3575, 1132, 4973, 2831, 1079, 1208], "overlap": [], "pins": {"2764": ["497", "6d0cbb657c2fc52039c158821bf6e1618713fece6f6fa12b8e49c05c8390ee8b", "1c2afa68609e1f9b4c7caaa8a0c2a6f398f50b73a19bd1e2b153402d109d0737"], "5181": ["1210", "3bbcaaed18bb96cc290d4e017f331bec640b071e3af2833e47e8722a59536d24", "68d7a1a388c258198a8910747a3eb15d8d01bbd9ca8c05b5fb6ff9ad6aedd5a2"], "624": ["10", "fad08a2ea7a27bf8b094046a5b563880c032d49821234dd8e88b53c5463ac704", "754d58d0c355d3f1dd4084c4820cb6d5a34e78d78bb4f30271e88c14ca948c76"], "3599": ["931", "07712f5f805fe3f9eff186f50777bf76fd555f5a30420a250f638403c3d266ee", "f31a81b24da6b4ff0d75850ced5d07163d0917181d73d47241252d867c6cdc40"], "1677": ["1210", "547cb0baf9d0430a04560ce2a4413c820dc187e3d1e42359930f231e94caf601", "57bc0088bb9273d99ad8db3a3ed9d474ce7615a7567059bef835ee28265aeaf1"], "4516": ["14", "246106c5061095b112080db706bc2ace5efd2c1d6725a4c0aa1982668b53e2e3", "1c76dcc3b3057fdcc27cdfc47f7832f6ac829d8e6ddb489ddd690517d2416198"], "4321": ["14", "23cbd81582971f5b8234afe7e284ce155f92523a9948a5c3f1f0ad196639118e", "9957843cd86494d6086a219a5a5ea9840e1f90c376a5020115c5a22be552bd6c"], "5148": ["621", "84c03730ccc5fd6ac23ad3c2085219e59e5cec9e6520662fd75250d520b4e122", "ba535b10429a7c4767d019d39ebdffc7cc91fc3da54cf0093e82ca3e376c3770"], "4067": ["1055", "e127b2c5b3823af95111328cb9c12aff40f939e23efd03861e2111978d59044e", "72e08ef31d5c4d3c395b46a3e91389ff583fda667c672c8784ace3dbd5457254"], "3903": ["218", "23b347bcb88d4c0c51abef01c87b4bf359ce9096debe433b4623aeb6b5b50f0e", "baeb0059774a741242ad4a0dc338ce198f8ca268fa5961c19733e497810fb16a"], "1296": ["652", "9f3863c6aa3af1b04373998b20fae96bb5ff1cf6b26b9c75c612629dfc9d8361", "572380a154e2ce724ef405a75127bfcac484dc8b802801a46e8c41369165cf1d"], "5055": ["3411", "09f91a094294e6a5120bfe5b5b05c7939877bbd6af05ee4e431696c82fbf65cf", "3712df720fab12061e264c7555ec90f08588fbcf72156ac4ccf8096b6d2721ee"], "2052": ["311", "65f166307bb950a855d4e87420f746e0ce4bd947e49bceec5ca5b984eff1a7d7", "7d57bdc6d0d90b692904d55b14a5d783ecca14d3b066c904f5035332a45923ac"], "506": ["776", "e136a0ff863c59f8586f0d5e19edf9b89bfa6109758ee4ad794cdfc4345ca5e0", "3a46ab81bb43e7ad7739976850e6daa8d5108dbf66acbd2a75c1f17f32b26f27"], "4952": ["9", "24eb6ad1a45cac0db3fdaa2be39a88d51b2d56f4b8abd4e0014901e50b61cfa5", "c1e7102f1ef4170341cf15b0da28312df32bcb10f57b89faf36547249ff2cdde"], "5476": ["187", "3cb86a580327c5ba6fc4cd1baf3cffdaee25d3403d935d09dbde8ccead2e3644", "334c215ae15e3df4686cdc50c87e52c5174a7c22e63356b78400dd643f59321c"], "415": ["218", "13caa6072288de2529687613b665a190aec7391746eab8fda12b189b7ca9c157", "a1fbb22d1556f301a60ee9cffe9b08e60baa4b33729ee534afbd36b258bba3d3"], "3798": ["931", "c87b21546d02c9a7128ea055f9681d54fc4509b247c2cf2f5d318aad1461b323", "c07021f2d4410f847ae6723d82cc6b1a8f13c88b77681270c4d5abf94b0e709c"], "4122": ["24", "d0e4cbce0b73cd1d7993c4dfdef173111761d844f6ebdbb088321463b6355cc8", "c4ae754b45d84e8afab45fd2955a1dace6e1707994fbee5a36ec4a41118fa7de"], "2526": ["2698", "ffcb125b53332d43db18447c875b7527ca01d16cff27a51ba49a57f99a9925cc", "2d6c8eb703cd3b4d80e8b5ed5c2d768f57fa94965b7778daa984389d24c21773"], "4709": ["63", "92bbefbd769837ab7511e18740e9107e3669e966084436e0c5ca2ed575e7fa2e", "5608b65b0863b29b55ce830e847b56a284d97a96c8fbb77a6796a2a27f224931"], "3368": ["714", "23937f6e811dd755cf37b56321f9b093df1bb2be6c06de5c09c1da1a627f4fd2", "c4fab93f71557355d6cf44ab47a469373013eba1160c033115fd5679ab55929f"], "2572": ["30", "d2fb252d8b4a2b13f173ce3493f05e80601384987da535601a825a66830a17c6", "d3c026afbd7a7958fc810af2c486e50e83ece37d5f3bd5c497aded9ab648a24a"], "267": ["10", "18614648f3b0c122508f2aaaeacc14790e6ffa79f79d537e97cffb0a3947323e", "435cf53f9c3371091c0b6d6cabede605e8dd3b2163ff8b48c123ec07b531e358"], "5261": ["14", "7028fd7c1e7f899c4804cd4a43574578847ebc70d92530573915d4d26aaa2bb2", "d6a170d53e63d62f78d80cfad12fd220d8a66df838079c9d5aabeba17fb23fa8"], "5387": ["156", "8472e6af05feaee142216cd4f294d452fd2b0c2a8fc98f17b4a717e7c6df2826", "54137e804936c938fe594c328e3335fd6dac8add1b243eff0f43152e3647f9ea"], "3532": ["621", "ec341143803ad317d1e229212b45f9320756b2c36a3af63f51fc13ec7df0b502", "a8e67df936232608f0bc75c8d99cbb80cbfc2ad1cc0f88314210ab8090d3e0d1"], "4726": ["2233", "16f2016aad695508d29f509a8dd9b3f7bfae709a1766c0037f31574060228b79", "bf1bbe804fd08f7202afb5c479405df8cae37666a4cfecbfa396fb5e8a17dee0"], "3575": ["19", "f6eb5d92bea1ad86f83474be9a8d00b4b3d093a93aec85a3be8cef4d012021d0", "411c8ecef5c9c949815bacdf4fb32ae59a379f4ebcb575b5ed1472283c8e08b1"], "1132": ["30", "285d2673bc40e595412c1dbe2e70cc0a8ed4f41801643b47a8dec503a2689896", "1ff33b5e8041d4c198b08e4edc9ed13d595fa92337ebafdd4f0404b377dfc7f0"], "4973": ["2977", "1cf29495f8d163a57b6fc671727b716031c840cf22a4c695c540e5aad5bb24e7", "7a2d8333617df955bdb60d807da61b071fba1161b6975c9dfe92a330ed58703e"], "2831": ["776", "f9f8a3f7d75ecb72d732a72f0964240e39c8810cea99ce6fbcb7260baef29090", "8821530d719467a5e00947c4589f61d169329ae8dc3bee352f264d3aad90eaad"], "1079": ["30", "61436a4934b9f26d1d0c6f3b87fcf69936d6b544ac19e5540c53c21dd4cff354", "e24d1d3bbe825020adc721a75fe47162ad2441efc1b4cfa01fef978104ba6c7e"], "1208": ["3411", "f63ced077b47e3310b062ad25b8347f9449117b86e6548bdfc57fc1b79478dd7", "fabdd7253b73216bdf3f3f076cd7287d373a3e1189b31d618676cbe9b41bb018"]}}, "08": {"size": 3645, "random": [1794, 1985, 791, 2238, 2845, 3550, 3124, 2932, 2315, 3091, 1706, 220, 448, 426, 1910, 943, 2476, 882, 2125, 3001, 3298, 1574, 416, 1486, 3365, 168, 183, 2320, 208, 3123, 1793, 2501], "overlap": [], "pins": {"3219": ["1086", "c394b59852767d2aac06728dde31e78b87253f9019d7abde9bd61b0033cee30c", "24466567ba6b840553cfbd4bde657a3899910c4ef8a8ba6d11e3fbb20d317119"], "888": ["2295", "431b4fefac689d3af730f3a8a48f8f6b6c23500872d038cea2b12471f01c7aec", "39c0ec0dfb39312d2914546784ff8526ddddef4dd1d575fd503c042f3a89ac37"], "1794": ["125", "7431b0869d6a01cbc9a0f9b57b764fd45f4e98aeb4a9bd77c9bcae46e7fc348f", "46ab916eb14357dd4f9f44bcd02ba00d91f92f21de4ddc303093c4ed0ab6a0f4"], "1985": ["32", "aae39bb5d68edaadd8ef6b9a84ecce2c14b391ff8c6ffcefed58d234d7b13160", "c7afd13a6195b18d2ce0d9e9c0edeedcf14746a55b27d9b7a8b78cbbbbef5668"], "791": ["18", "e82a69ca2efe7f660ad1350f507e2d0a5e796bde34dc370b4773757d5bd6c557", "fe6f37ac19ee66ad3279d5b2d25e2e2331498c472d220153e624ea4371c55e75"], "2238": ["28", "85e57d38cc03b895129fba1ba0215cec5f4c60ea087d8892f53f014289932be3", "cd0b9e53d3e30387b6ddb714ed60cf252859afed57247a5c6d9b053109bff96c"], "2845": ["30", "157a69a0588888c601687f0b19897f741ed917e7e491b5bea2ca1e4df3e72946", "cb0f97e8801f788999d1f6a8c7f72bb3c7e38e85e26c6813e198fe9d6f79171f"], "3550": ["590", "6209145d0c161aeaf70f818a9abe880f573053391606ee7a55bc205cfde21c3d", "1a76c29cc322f43e8478b416a66e3dd8d98c50a7f9228067ca9933bd37b8ef92"], "3124": ["1117", "cb635623ef9218f54133d05391093b81b90054ffa3079e940c6071b359fe1fe7", "48afd7ed2d34d3c37c3eed60a4d6da0fcde881a68565d40f2185bc6d23d5120f"], "2932": ["6", "f05664608fecafe2b20af09b378cbc128fe4ef88f0dedc30465a94d61f2cb943", "f1b86067b3fe3bdd4970e5bb489b198f84fa7b33965c72a3093b07a73072d644"], "2315": ["7", "35a5c09725e9b778de8a7d5482010a84fc6765ffd93259a11e342fa1ee6934e2", "c592c7eccf9471dc8f383f2162e89c457249022508b58d9fce59af9fc72eb93b"], "3091": ["28", "70ce67e18d53ddad4ffadcac0d5bb753b792783a580149987e9a36022f579996", "767668457487131a0fabc42f6b9760075efe96a33d8be9cafbbde3e1092b3a44"], "1706": ["29", "1d753af62b2ccb95cc6441e707560406ac34e4b8b606c52ad0410258d4894e53", "29c68adb58b67503d7d98d44f0e3641f65b0ee2d811f7e9d3caa3bd0e5ac5373"], "220": ["19", "2324263aa291ea05b6a7e6b5a76f05d9531a75331d9651401f8ee3ea1764b948", "fd6104902526b24d930c35a7056c78e58840521346de24d08ff466a082d3cca3"], "448": ["9", "612a26680bcf622b3e07152a9a6167b9a68bc1951670d90a873c693bddf7961e", "3fba2f0dc8e3ca42b56c6f178eea625ea4e0f78dbba0cd036629e06f55fd5b0f"], "426": ["21", "3c57a1aa463eb23a3ac720c981291548b721de98818d48b3efb5dce58381a423", "4a917248b12a462c8931830bb175f189b4979490de3687ad80d2d9bc7a9f4e53"], "1910": ["23", "74abcd2beb015e761af145f0247d6c5292cfd42e12f53596c3989f5fdbc8f086", "1dbb8bea17ccdb7429f5e090f499fb71076a98762a8f9ef96a3a7b9389647c62"], "943": ["1117", "4b3d98eb39888b943d960254f4a993fbb25a3c250ed3e23b969a64ee80dae60b", "1d5f121c49caef8aaf681155097231b913212949cdb69b3e15e46073905eb004"], "2476": ["11", "864bc5afebdd24610b9344e2b2ee531960795d042cea56e3cf8a2c1d03164016", "82ac6a53196e60d396fe37ad977e01527c32fb05d10d9a0b26ddf594b954ab27"], "882": ["1179", "f6666607b486e015fdd3b6b48c6877e47d5613b3f406bca18204567cb01f58ce", "89bc3e165bf40f15b755f425928eb30d5c04cf8ce5e72f772f6b0351a34886c5"], "2125": ["342", "c17a41da9febb1112b17df0ec2e933ff757949ebf92944f3bc6673bde56de57c", "23369da8747c54e1e800c0079791ac4a38e8202e0e3dee013f25887a9128ffd3"], "3001": ["25", "ceb46054c1d1ecaaec947961d30128d18f20976e71d55daa21d7a2ccd7731217", "b536dd0a60b1033d2dbfa2c5ed14e6c65403e0a2c795ee50029fe6474104549b"], "3298": ["1427", "c42ef99a4cb3e82cd2cb9ddcafcc527d5f00a27b8dfe408f9e0d2cea5e7332ac", "bc6b12d24d4b42a60ef2112a97e76bd09633a41307045a87de3dd4e4a6f0680b"], "1574": ["218", "393983ce4769dc3c83d8c7f30bff51b4fa9f3d03e28df2d1c2340a97aa39df6c", "9259ea362d076dc025cd8da6dc0bc41d1a39650901c52431e63987d85536f251"], "416": ["13", "349038f94f886f71a63d9382956f8b2c4583f4f7222e1ffa6fb8c50f9b3bbe60", "884b6301e93dd412c11c702a817d720d53d76daa7cb733b5eb1668dca671b469"], "1486": ["31", "26ec4fd03a72259b1828805674451315f27a0a1290a009f15c688bf47f66385f", "d3073c936d5101a2b30940e71d8e637e8bcb3bd53750ea0ba5dbc4aa356c1609"], "3365": ["26", "6efae6deb1be4774dcc5887fe5def786a5e93120d3c0907e6d835fcb5e4150c3", "8af260b0ddbc6f5410dd8962795e0e89a93a0554b964d82aef9542c1934760c1"], "168": ["25", "ed4a2c87cc403227af962df64fbf8b6ab85bbbedbed9e309062878e195114b35", "43b00b02f0095c24e14fe83619c5fd8abe3f7c1f102dabdf386f249e0db1a77b"], "183": ["311", "7e0ce92653a73bd62a5621f87bd97894a01d4b8cc023272a56a9356c176814a5", "480cc8d6ec0b178bc41b95323321a04dd7c6bfbd5538d938909d78d7173f01d0"], "2320": ["373", "13bc42b73d768e37361860f9cc8a307d2cad5dc51f56773ebccbaf03dea5c95b", "afaa6bd0c9350813d5abe03c9ec07653833a56900d53a7c8203d8abb9345de86"], "208": ["24", "e01c4ade8d1a688153c24f4d6849477172a587534f21b8b14d5d1a50cc34af5f", "297384fa3fcaaa44d853caf40fdbda774d6005df4a600e5e8847b22c774d91e2"], "3123": ["22", "2534f3226cdc1fc7ca4b04054011cf9d07c6b1df8b73b4d66e344ed63ba1edec", "03d9d4dc51b635c6b06e98f4dbfcb05afd7e055a50f2cf68fe39b378cd088838"], "1793": ["869", "0e8bfb1bd47ba07b2e8ca4713fdbb05ce8b345a381adb8bb2df4098157b68fe1", "f7957b29dbcee5564d2a38c6d25cf8aee2e5b5e2c2a335bda58eaafb0f4be24b"], "2501": ["993", "2fcd5cfca22f405e27e4f64b37de257c8d09a15e9237bcfae8e67a097978d104", "9aa77df9cde3f298da42d18245db88d4df93ba770924fcbab69e7d352cf4ce74"]}}}' > draw.json
cat > run.sh <<'FILE'
set -euCo pipefail
umask 077
D=/home/thsxw/cl1266_mtr139_highest
cd "$D"
trap 'rc=$?; echo "$(date -Is) $rc" > "$D/EXIT.txt"' EXIT
A=/var/tmp/thsxw_mtr_womd07_139_20261210
B=/var/tmp/thsxw_mtr_womd08_139_20261212
export PYTHONPATH="$A/shared/code/derived:$A/shared/repos/MetaDrive:$A/shared/repos/ScenarioNet"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export CUDA_CACHE_PATH="$D/cuda_cache" TORCH_HOME="$D/torch_home" MPLCONFIGDIR="$D/mpl" XDG_CACHE_HOME="$D/cache"
export CUDA_VISIBLE_DEVICES=GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6
start=$SECONDS
for s in 07 08; do
 cd "$D"
 date -Is
 sha256sum -c files.sha256
 sha256sum -c selected.sha256 --quiet
sha256sum -c - <<'PINS'
5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15  /home/thsxw/cl1254_mtr139/inputs.sha256
a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034  /home/thsxw/cl1254_mtr139/env.sha256
8d2cc57c505518befb9def10bdf86eb79dd3443df21a8934109a5321dccad590  /home/thsxw/cl1254_mtr139/tools.sha256
PINS
for list in inputs env tools; do
 sha256sum -c /home/thsxw/cl1254_mtr139/$list.sha256 --quiet
 echo MATCH $list
done
 test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = "$CUDA_VISIBLE_DEVICES"
 test "$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288
 export PYTHONHASHSEED=202610$s
 if [ "$s" = 07 ]; then cd "$A"; else cd "$B"; fi
 left=$((3570-SECONDS+start))
 test "$left" -gt 0
 echo "GPU_START $s $(date -Is) $left"
 /usr/bin/timeout -k 3 "$left" "$A/runtime/bin/python" -Bu "$D/highest.py" "$s"
 echo "GPU_DONE $s $(date -Is)"
done
FILE
cat > files.sha256 <<'FILE'
2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546  highest.py
789cf0eb9344f0938755453c750270a37a392828fdf96b3caebbde473f397b44  draw.json
402988846c263fb2b06b38f56b3ec3e98c089432702d3a1bb0c4128a0161667d  run.sh
FILE
sha256sum -c - <<'MANIFEST'
6f0da3d88adb96efb4f572475c9b9a5cfae06783e1713cbce531fdeb68084f51  files.sha256
MANIFEST
sha256sum -c files.sha256
sha256sum -c - <<'PINS'
5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15  /home/thsxw/cl1254_mtr139/inputs.sha256
a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034  /home/thsxw/cl1254_mtr139/env.sha256
8d2cc57c505518befb9def10bdf86eb79dd3443df21a8934109a5321dccad590  /home/thsxw/cl1254_mtr139/tools.sha256
PINS
for list in inputs env tools; do
 sha256sum -c /home/thsxw/cl1254_mtr139/$list.sha256 --quiet
 echo MATCH $list
done
/usr/bin/python3 -IB -c "$(cat <<'CODE'
import json,hashlib,sys
from pathlib import Path as P
draw=json.loads(sys.stdin.read())
a=P('/var/tmp/thsxw_mtr_womd07_139_20261210')
inputs=a/'full_inputs'
items=json.loads((inputs/'INPUT.json').read_bytes())['windows']
for s in ('07','08'):
    root=a if s=='07' else P('/var/tmp/thsxw_mtr_womd08_139_20261212')
    for phase in ('formal','certificate','inputs'):
        base=inputs if phase=='inputs' else root/'production'/phase
        records=items if phase=='inputs' else (base/'LEDGER.jsonl').read_bytes().splitlines()
        for key,(n,f,c) in draw[s]['pins'].items():
            k=int(key)
            assert k<(5858 if s=='07' else 3645)
            r=records[k] if phase=='inputs' else json.loads(records[k])
            if phase!='inputs':assert r['sha256']==(f if phase=='formal' else c) and r['n_actions']==int(n)
            path=base/r['file']
            assert base in path.resolve().parents
            actual=hashlib.sha256(path.read_bytes()).hexdigest()
            print(r['sha256'],path,sep='  ',flush=True)
            assert actual==r['sha256']
CODE
)" < draw.json > selected.sha256
sha256sum selected.sha256
sha256sum -c selected.sha256 --quiet
date -Is
tmux new-session -d -s cl1266hi -c "$D" '/bin/bash run.sh > gpu.log 2>&1'
