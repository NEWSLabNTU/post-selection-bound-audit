from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
P={
 "24": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "171": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "930": [
  "cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_PREP_30B.md",
  "b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8"
 ],
 "931": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_PREP_30B.txt",
  "00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e"
 ],
 "955": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\guard_b.py",
  "8a134ba10eb68ad122dbdac4ca7cff7e8e6f183fc928184e4d68b449ce779f21"
 ],
 "956": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\make_b.py",
  "cf54e30ad7cf792c66e59aca6563db4a45446ea7348ad1a351902d2d4020fa15"
 ],
 "958": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\toy_b.py",
  "177286260bd5f1d9907929ae3049284e6389935d6166c2f38efdddd8d2589785"
 ],
 "959": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\verify_b.py",
  "42114e2b7758b66d517919e203c9b2a809ec15f820f5be2ca94acd202cb0c748"
 ],
 "960": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\PLAN_PREOPEN_B.md",
  "dcb9f7dc5e4ab56f0e0d7268434f06995cf9faeac10646642dc856d06a959e01"
 ],
 "961": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\CLAIMS_PLAN_PREOPEN_B.txt",
  "faccf792ee025cbdb0455ab7b52b4ec2a5e0be63cc5723ae5fe944890554cd97"
 ],
 "963": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\verify_b.txt",
  "8dd7d479ca80f501bfcc02126d8249378b55acf699d09a7ecce226d607eecbd5"
 ],
 "973": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\raw_diag_b.txt",
  "b729980c3b939cd00f95c00575679efd92d23bcbcc186037ae15834d40210c10"
 ],
 "979": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\reason_b.txt",
  "7dcfb2f740059f343802b905066cb4db9ab06e5bb7d2c59bffdaaa307df4c52c"
 ],
 "980": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\python_b.txt",
  "d3141a7771b17f41878ee53f19b8ddee55c738a727b0d1a1ea464c716b4dcb58"
 ],
 "981": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\records\\change39.txt",
  "8809c4c5963d1b45d429cfc52ee72409325e5c4d9f30b112bca39a053d9637a8"
 ],
 "982": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\guard_line.py",
  "319aa228e70f390a10dc68a00971fdf1a51c4ae06722d55c510051d4b8b3506e"
 ],
 "983": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\verify_line.py",
  "99ad0b781c036d55aafbd844df41e0c4ca88597fbfc29e7dbca685cf1804a0c3"
 ]
}
import dis, difflib, json, types, sys
self_pin()
ticket(930,931)
ticket(960,961)
b={i:pin(i) for i in map(int,P)}
def delta(i,j):
    before,after=[b[k].decode().splitlines(True) for k in (i,j)]
    return ''.join(difflib.unified_diff(before,after,Path(P[str(i)][0]).name,Path(P[str(j)][0]).name))
diff=delta(955,982)+delta(959,983)
with (D/'records/compare39.diff').open('xb') as f:f.write(diff.encode('utf-8'))
print(diff)
ck('guard exact delta',b[982].replace(b'import dis\n',b'').replace(b'n for _, n in dis.findlinestarts(code)',b'n for _, _, n in code.co_lines()')==b[955],True)
x=b[983].decode()
for new,old in ((json.dumps(P['982'][0]),json.dumps(P['955'][0])),(P['982'][1],P['955'][1]),('PLAN_LOCAL39','PLAN_PREOPEN_B')):
    x=x.replace(new,old)
ck('original checker unchanged except pins and filenames',x.encode()==b[959],True)
for k in [24,171]:
    obj=compile(b[k],Path(P[str(k)][0]).name,'exec',dont_inherit=True)
    entry,=[x for x in obj.co_consts if isinstance(x,types.CodeType) and x.co_name=='run']
    ck('original start '+str(k),entry.co_firstlineno,53)
    ck('existing line target '+str(k),81 in [n for _,n in dis.findlinestarts(entry)],True)
print('interpreter',sys.executable,sys.version)
self_pin()
print('RESULT: PASS')
