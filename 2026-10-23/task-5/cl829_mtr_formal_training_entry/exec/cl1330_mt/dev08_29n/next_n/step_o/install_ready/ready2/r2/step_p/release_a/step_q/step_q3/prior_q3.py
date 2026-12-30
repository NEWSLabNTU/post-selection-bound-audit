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
import json
P={
 "5": [
  "cl958_reviewer_tools_v6\\r3\\gate_all.py",
  "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
 ],
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "412": [
  "cl131_post_seed2_tools\\tools\\cl131\\ledger.py",
  "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
 ],
 "413": [
  "cl131_post_seed2_tools\\tools\\cl131\\semantics.py",
  "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
 ],
 "414": [
  "cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py",
  "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
 ],
 "618": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\ticket_q.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "620": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\map_q.py",
  "5aef4f45d491dde40ec56c3043fadf83a81a0ff042d234d829cb52eead710dcb"
 ],
 "621": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\origins_q.py",
  "2af256b92649b334a729ea2b30f5ac215c32d18b5b6d8a159975f61cc9b95efc"
 ],
 "627": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\DEPLOYMENT_29Q.json",
  "099eab9c1521c9b70d224043383e590af1b6e1273d6cbabe9cc3005548d8f199"
 ],
 "650": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_ASSEMBLY_29Q.md",
  "dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee"
 ],
 "5820": [
  "cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "7012": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7014": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "7175": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\HANDOFF_29P.md",
  "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
 ],
 "7176": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\CLAIMS_HANDOFF_29P.txt",
  "a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3"
 ],
 "7533": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\INSPECT_CL131_29Q.sh",
  "fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373"
 ],
 "7534": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\HANDOFF_29Q.md",
  "4e8e474855bcb553be55e26b0d13fedbc2b1c9cd53502cee26e1fa4e58642bb4"
 ],
 "7535": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\CLAIMS_HANDOFF_29Q.txt",
  "3775250d0c5f2e3654967f713c78b3b7d54b8756c597d9c78b1f7b84d15701b7"
 ],
 "7539": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CL131_FIVE_29Q.md",
  "148b51f4bd0eb383ed001efb0b350171173c2e49cf533aea53fb255eb915b70e"
 ],
 "7540": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CL131_FIVE_29Q.txt",
  "c031869ac03e1a8d6bc09a5fed3e16c444857f788b2029febf7f79391e067049"
 ],
 "7556": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12861_10.4.42.241\\meta.json",
  "36f480183eb258f355ef54d3b46426b7690af6070d121e0055f347a573ff3b23"
 ],
 "7557": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12861_10.4.42.241\\stdout.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "7558": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12861_10.4.42.241\\stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "7559": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12861_10.4.42.241\\request.txt",
  "37b14849dfb11322c35f6650de48598df0fd9da5c65508f778e1f0b63e416de7"
 ]
}
self_pin()
doc=pin(650).decode('utf-8-sig').splitlines()
for i in [7012,7013,7014,7556,7557,7558,7559,7533,7534,7535,7539,7540,7175,7176]:
    path,h=P[str(i)]
    ck('claim C'+str(i),[r for r in doc if r.startswith('C'+str(i)+' |')],['C'+str(i)+' | sha | T5\\'+path+' | '+h])
for i in [7012,7013,7014]:
    pin(i)
for i in [7539,7534,7175]:
    lines=ticket(i,i+1)
    for j,row in enumerate(lines,1):
        if row.startswith('SUPERSEDED-OK') or row.startswith('```claims'):break
        if i==7539 or (i==7534 and ('73' in row or '五件' in row)):
            print('ORDER',i,j,row)
for q in [7556,7557,7558,7559,7533]:
    raw=pin(q)
    print('EVIDENCE',q,len(raw),len(raw.splitlines()))
    if q==7556:
        for j,r in enumerate(raw.decode('utf-8-sig').splitlines(),1):
            print('META',j,r[:180])
    if q in (7557,7558):
        ck('stream bytes '+str(q),len(raw),0)
    if q==7559:
        for j,r in enumerate(raw.decode('utf-8-sig').splitlines(),1):
            print('REQUEST',j,r[:172])
    if q==7533:
        for j,r in enumerate(raw.decode('utf-8-sig').splitlines(),1):
            if 'need(' in r or 'SystemExit' in r or 'except' in r or 'stdout' in r:
                print('BRANCH',j,r)
for i in [620,621,627,5820,7165,411,412,413,414,5,618]:
    data=pin(i)
    if i in [7165,411,412,413,414]:
        print('SOURCE',i,Path(P[str(i)][0]).name,len(data),sha(data))
    if i==618:
        with (D/'ticket_q3.py').open('xb') as f:f.write(data)
        ck('launcher unchanged',sha((D/'ticket_q3.py').read_bytes()),P[str(i)][1])
self_pin()
print('ORDER AND NAMED VERSIONS VERIFIED')
