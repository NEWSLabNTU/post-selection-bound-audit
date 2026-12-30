from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[3]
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
ref={
 "16": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "17": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/account16.py",
  "0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"
 ],
 "181": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "183": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "185": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 "186": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md",
  "a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"
 ],
 "187": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 "260": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/HANDOFF_R16_READBACK_28B.md",
  "86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402"
 ],
 "261": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/CLAIMS_HANDOFF_R16_READBACK_28B.txt",
  "95889251ba879b5a09e03d12553b38524dd509b5a422d328935b8f57456bb3af"
 ],
 "500": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "503": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/run28c.py",
  "3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df"
 ],
 "520": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/HANDOFF_STUDENT_28C.md",
  "f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"
 ],
 "521": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/CLAIMS_HANDOFF_STUDENT_28C.txt",
  "8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"
 ],
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2903": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md",
  "a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"
 ],
 "2904": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md",
  "12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"
 ],
 "2905": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_STUDENT_AND_AUX_28C.md",
  "a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73"
 ],
 "2914": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/launch16.py",
  "8df6b5f3b6a0f9e317adf9f591c0ac17907449570ba004c0b9da455ea196a861"
 ],
 "2916": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "2924": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "2952": [
  "cl1329_keyan11/range_a04_28e/CONDITIONAL_REGISTER_28E.md",
  "2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"
 ],
 "2955": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "2988": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "3004": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3007": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3018": [
  "cl1329_keyan11/primary_29a/block_29g/HANDOFF_BLOCK_29G.md",
  "dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633"
 ],
 "3019": [
  "cl1329_keyan11/primary_29a/block_29g/CLAIMS_HANDOFF_BLOCK_29G.txt",
  "73be61b7e3f5ca7d4fbbfa13a24d2a7f4c57f2f48c851aa9b68587834a600e7a"
 ],
 "3020": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIRST_PAIR_29H.md",
  "fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067"
 ],
 "3021": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIRST_PAIR_29H.txt",
  "84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c"
 ],
 "3022": [
  "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_PRIMARY29_20261229.md",
  "06cc2f37ca9979539939e21a64804676d63b82f411e8ad430bad5c91664dc8d4"
 ],
 "3023": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "3024": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "3025": [
  "cl1329_keyan11/deep_1225/sec2/deep_dt_b_02.py",
  "dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9"
 ],
 "3026": [
  "cl1329_keyan11/primary_29a/p12_29h/zero_29h.py",
  "c61ec7df756a4c6f4f051d49d7566f3df52ee6580263c4bb649af78ce4bcc78e"
 ],
 "3027": [
  "cl1329_keyan11/primary_29a/p12_29h/records/zero_29h.txt",
  "0b68dfe159daa3c05761eb84793fd3274e010d028459ed1b1e49b099ab4fd4a8"
 ],
 "3028": [
  "cl1329_keyan11/primary_29a/p12_29h/schema_sources.py",
  "b239c77d5d28b3fbf215b264a4f872ccfbe9c0e12ab385827002c92fad125daa"
 ],
 "3029": [
  "cl1329_keyan11/primary_29a/p12_29h/records/schema_sources.txt",
  "88d2c41b0a1b5950b373b675971823f6830d97e6b68a73dc7d5dfe21550d64e9"
 ],
 "3030": [
  "cl1329_keyan11/primary_29a/p12_29h/gate_k.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "3031": [
  "cl1329_keyan11/primary_29a/p12_29h/CONTRACT_P12_29H.md",
  "9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c"
 ],
 "3032": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_CONTRACT_P12_29H.txt",
  "6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039"
 ],
 "3033": [
  "cl1329_keyan11/primary_29a/p12_29h/records/gate_contract_29h.txt",
  "e7410eac7c1bb05fb710767e72017f932335baa90ca6eedeab2c931b9cc3fd6b"
 ],
 "3034": [
  "cl1329_keyan11/primary_29a/p12_29h/requirements_h.py",
  "ae846b7d0d149783e1022ac7426788d514dff84b8f0861611b3122161db8db90"
 ],
 "3035": [
  "cl1329_keyan11/primary_29a/p12_29h/records/requirements_h.txt",
  "84ca73e82a8979ee0c8eb15802d7308ed6167f49f418d7e4fb4535fb46d9665f"
 ],
 "3036": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py",
  "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"
 ],
 "3037": [
  "cl1329_keyan11/primary_29a/p12_29h/indices_h.py",
  "28acc79c007021dad8be41753071b6a64da7a83b60d9a5f036a87914f7e5305f"
 ],
 "3038": [
  "cl1329_keyan11/primary_29a/p12_29h/records/indices_h.txt",
  "8d59e569cf7dc89ed048170f4fd8191de33de2992a56368d02cc0ae7f15c2cd2"
 ],
 "3039": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "3040": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "3041": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3042": [
  "cl1329_keyan11/primary_29a/p12_29h/fixture_h.py",
  "6f67627bbf549dbd753b028b186f137e36d15d7c32148d2ff46b8065e833eb86"
 ],
 "3043": [
  "cl1329_keyan11/primary_29a/p12_29h/records/before_fixture_29h.txt",
  "15db24e71e2a25894242db03d2387340630ee2ba47a83bf083f4bf5ca22f7a8f"
 ],
 "3044": [
  "cl1329_keyan11/primary_29a/p12_29h/reduced_h.py",
  "b0683e0662569c6fa05950489e05dc1f19af8247882ac2fc500ad6a2b7fca038"
 ],
 "3045": [
  "cl1329_keyan11/primary_29a/p12_29h/entry_h.py",
  "dd9ca4bd1c70f9b8414027b643fecdb86144890fa34400eeaa8f5f94fd13856f"
 ],
 "3046": [
  "cl1329_keyan11/primary_29a/p12_29h/verify_h.py",
  "c6179ef151ed0a433a1a5fd4df554564a4d8b6ffb3659529e20d23e6931fe6c0"
 ],
 "3047": [
  "cl1329_keyan11/primary_29a/p12_29h/PLAN_P12_29H.md",
  "bc9e3e59be7ca85f2e336230449ae90af9c644ca11c950bb18ba43755862110f"
 ],
 "3048": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_PLAN_P12_29H.txt",
  "8f57ff6eda60dc18e8ca071e0056c3c69533d83afe4ae89411905ecfd9c7d301"
 ],
 "3049": [
  "cl1329_keyan11/primary_29a/p12_29h/records/gate_plan_29h.txt",
  "6a5a2a32be9def588c7ebfcc16bef11f39d766205e590d666f00d7a0ed2c270f"
 ],
 "3050": [
  "cl1329_keyan11/primary_29a/p12_29h/records/verify_h.txt",
  "50da84f647ca00b9fe256eefe4babf2a69d723ee36abf07e02a5c43decb78dc5"
 ],
 "3051": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ENGINEERING_29H.md",
  "4176bf7de0c20f7a80d0145254818634e39f1a99434f03888bb5631972f99248"
 ],
 "3052": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_ENGINEERING_29H.txt",
  "b0f080ca0eead49abb41d32875a8dbed6534533f775678aba845b0a631f508d0"
 ],
 "3053": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/zero_resume.py",
  "e650e4827880f99058cd65d57171d288441de74ecc815d6a13d4230d1e621d2f"
 ],
 "3054": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/records/zero_resume.txt",
  "671ed86c9d21b9dc0e12d184bb030fae12470a43ce2471b1763e31999ce3781b"
 ],
 "3055": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/observed_h.py",
  "95402b23a837fe9c7d6da9659371289517cabad6a241ed408930a64f058d824c"
 ],
 "3056": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/records/observed_h.txt",
  "b160ed8643e95e493613c2dfe268998f31a9e1f72e3eb0dffbee5e57b7a64ced"
 ],
 "3057": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/records/decision_h.txt",
  "e42ec3ef161b90c4f83cad8d75d9befb0f4dc546e898910fbb37d5158479543f"
 ],
 "3058": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/reduced_h.py",
  "da335541d1246b489694c2b7a5423b51b9b11f250c7bb2154fa6cec348171da6"
 ],
 "3059": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/entry_h.py",
  "c8aff6443b6ce3553f1ae018e37576f3a93380abec9bc6876522f153bf1e67ff"
 ],
 "3060": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/verify_h.py",
  "98206cf06e03cf27fab8eb9cc0c660491c40111318d3b726ca61359888360cd0"
 ],
 "3061": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/changes_h.py",
  "4a1f54d3f6d2d830ac9b2503cafcbec5e5c3e1a93e98b5db35a8588e5730e399"
 ],
 "3062": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/records/changes_h.txt",
  "5546c89816e522c354582801fb5d5d5a1a39aee92233e1f04ae803339e06e6f6"
 ],
 "3063": [
  "cl1329_keyan11/primary_29a/p12_29h/r2/records/verify_resume_h.txt",
  "c758552ec9787d2dce6f37bf3c1ae4042d7f0576b7a607a5b74c5846c7e91954"
 ],
 "3064": [
  "cl1329_keyan11/primary_29a/p12_29h/r3/diagnose_index.py",
  "b97945b7cb59eb56cc7713d0a0a4e1daadf781b8da17b445c15fd2cebf8dbdf3"
 ],
 "3065": [
  "cl1329_keyan11/primary_29a/p12_29h/r3/records/diagnose_index.txt",
  "2269b1157d28780089f184d7d9b28b31a90eb7beb1e48cfb6af4a7b541a6213a"
 ],
 "3066": [
  "cl1329_keyan11/primary_29a/p12_29h/r3/records/decision_index.txt",
  "2927737e00ef82b7bf9e3827232583e584866c62ed6010ca869e2e84e6585568"
 ],
 "3067": [
  "cl1329_keyan11/primary_29a/p12_29h/r3/verify_h.py",
  "ccdd9e92bb16b210a551fc4466c47255b4ddbdceeebde5910b7557ab139d5479"
 ],
 "3068": [
  "cl1329_keyan11/primary_29a/p12_29h/r3/diff_index.py",
  "98d262c8e897cde60efeba4ca32da50f37479cfb615f656cc6cacf5b5125fc5a"
 ],
 "3069": [
  "cl1329_keyan11/primary_29a/p12_29h/r3/records/diff_index.txt",
  "bbe66ed73f0f8715fc9b5fc0338dbed952afe03ee1c6ef9d78999b6a91c36672"
 ],
 "3070": [
  "cl1329_keyan11/primary_29a/p12_29h/r3/records/verify_index_h.txt",
  "19128468f579572578e0195bb8d7c18e33728831f48c89dce44366f7b10d47c0"
 ],
 "3071": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/diagnose_groups.py",
  "2c7f5d6de64d1317b2bb60d635711f70d77f2745986b609629585d5aa58f9493"
 ],
 "3072": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/records/diagnose_groups.txt",
  "0cd7bcec8ac5960117c5af88dab1c9233d11e7afc4130925425c7a1a22294074"
 ],
 "3073": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/records/decision_groups.txt",
  "4ca46ebc260677cfc7e47a120936c1753f3f3273faa1419b1c3812f387544e7c"
 ],
 "3074": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ],
 "3075": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "3076": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/verify_h.py",
  "d58677b5c7c67481f484b9c3b6d2f25be87223da517d0cc3dbe1db332fe16e17"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
from difflib import unified_diff
doc(3051)
doc(3020)
for j,s in enumerate(doc(3047),1):
    if 16<=j<=24:print('PLAN',j,s)
for i in (2902,3070,3071,3072,3073,3039,3040,3041):raw(i)
for j,s in enumerate(raw(2952),1):
    if j in (25,32):print('groups',j,s)
for a,b in ((3058,3074),(3059,3075),(3067,3076)):
    old,new=raw(a),raw(b)
    x,y=[(T/ref[str(i)][0]).read_bytes() for i in (a,b)]
    print(*unified_diff(old,new,ref[str(a)][0],ref[str(b)][0],lineterm=''),sep='\n')
    if a==3058:
        x=x.replace(b'int(active),i,i+j/4.',b'int(active),2 if i==3 else i,i+j/4.')
    else:
        if a==3067:
            x=x.replace(b"sys.path.insert(0,str(D.parent/'r2'))",b"sys.path.insert(0,str(D))")
            x=x.replace(b"(z[0]-z[2])/250",b"(z[0]-z[2])/((0+0+250+250)/4)")
        for i,j in ([(3058,3074)] if a==3059 else [(3058,3074),(3059,3075)]):
            for orig,revised in zip(ref[str(i)],ref[str(j)]):
                x=x.replace(orig.encode(),revised.encode())
    ck('only declared edits '+str(b),hashlib.sha256(y).hexdigest(),hashlib.sha256(x).hexdigest())
print('RESULT: PASS')
