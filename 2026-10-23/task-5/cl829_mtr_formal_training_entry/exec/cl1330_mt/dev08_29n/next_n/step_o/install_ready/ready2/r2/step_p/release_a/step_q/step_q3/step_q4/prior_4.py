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
 "245": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_08_241.sh",
  "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb"
 ],
 "275": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\current_o.py",
  "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
 ],
 "279": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh",
  "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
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
 "570": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\software_p.py",
  "35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"
 ],
 "657": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\ticket_q3.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "680": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_RELEASE_ISOLATED_29Q4.md",
  "b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38"
 ],
 "681": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt",
  "2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2"
 ],
 "5820": [
  "cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "5821": [
  "cl131_post_seed2_tools\\tools\\cl131\\__init__.py",
  "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
 ],
 "5822": [
  "cl131_post_seed2_tools\\tools\\cl131\\common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
 ],
 "5823": [
  "cl131_post_seed2_tools\\tools\\cl131\\scoring.py",
  "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
 ],
 "5832": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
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
 "7169": [
  "cl_mainline_coord_resume_20261226\\takeover\\MTR_CL131_A_RELEASE_29P.md",
  "de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e"
 ],
 "7170": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_CL131_A_RELEASE_29P.txt",
  "625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313"
 ],
 "7175": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\HANDOFF_29P.md",
  "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
 ],
 "7176": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\CLAIMS_HANDOFF_29P.txt",
  "a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3"
 ],
 "7300": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "7574": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\five06\\STOP_CL131_FIVE_29Q.md",
  "1eafa3ebf883495be020ce11d91f70fc01e154d793b1e5a41ba4705fb6ce6753"
 ],
 "7575": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\five06\\CLAIMS_STOP_CL131_FIVE_29Q.txt",
  "4d6d60790fa7e32778aa2d347daee21b68c99b1f43b7c1eef8f6e1f4c0ad9eeb"
 ],
 "7598": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\LOCATE_CL131_29Q3.sh",
  "6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f"
 ],
 "7607": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\HANDOFF_Q3.md",
  "178d1aec4fcda2b08bcc2bd80d99afa1cdb4cb22952e666412adede5ec41b6f1"
 ],
 "7608": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\CLAIMS_HANDOFF_Q3.txt",
  "cea602fd942dea16548f5cc73970df8660d38ec6b2998c11905ab0dc46b5d51f"
 ],
 "7635": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CL131_LOCATE_29Q3.md",
  "f94e8f28f7d412b3a8555f1d1dc8cec491fd67869b59f6ee0130b304ce01881c"
 ],
 "7636": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CL131_LOCATE_29Q3.txt",
  "79c187f4975bc31111c7c3d58276b9c6937a872d1fb1748641a38fdec9f6e53c"
 ],
 "7654": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12862_10.4.42.241\\stdout.txt",
  "0abc0c5e1e9b4b38024cc85b3de6fc2a02cd99dd35d24121a7fcd1ec801f98ce"
 ],
 "7655": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12862_10.4.42.241\\stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "7656": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12862_10.4.42.241\\meta.json",
  "96d8a09f1f746290cafc6d7dc192dfea75b4cc86c4646ae131b4e1cdf0141ffc"
 ],
 "8517": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ]
}
self_pin()
lines=ticket(680,681)
for i in [7012,7013,7014,7654,7656,7655,7598,7607,7608,7574,7575,7635,7636,7175,7176,7165,7169,7170,7300]:
    name,h=P[str(i)]
    ck('C%d in dispatch'%i,'C%d | sha | T5\\%s | %s'%(i,name,h) in lines,True)
for k in (7012,7013,7014,7300):
    pin(k)
for k in (7607,7574,7635,7175,7169):
    doc=ticket(k,k+1)
    for j,x in enumerate(doc,1):
        if x.startswith('\x60\x60\x60claims'):break
        if k in (7635,7169) or (k==7574 and '73' in x) or j<4:
            print('SOURCE',k,j,x)
req=pin(7598)
meta=pin(7656)
print('META',meta.decode('utf-8-sig'))
m=json.loads(meta)
ck('run id / server / status',(m['n'],m['host'],m['rc']),(12862,'10.4.42.241',73))
ck('request',m['request_sha256'],sha(req))
for k,key in [(7654,'stdout'),(7655,'stderr')]:
    b=pin(k)
    print('RAW',key,repr(b))
    ck(key+' digest',sha(b),m[key+'_sha256'])
    ck(key+' original lines',b.splitlines(),[b'MT241-Q3 STOP cache_build.py LENGTH'] if k==7654 else [])
for j,l in enumerate(req.decode('ascii').splitlines(),1):
    if 'LENGTH' in l or 'os.open(name' in l or 'cache_build.py' in l:print('WIRE',j,l)
for k in [5,657,5820,570,275,8517,5832,279,245,5821,5822,5823,411,412,413,414,7165]:
    b=pin(k)
    if k in [5821,5822,5823,7165,411,412,413,414]:
        print('RELEASE',k,Path(P[str(k)][0]).name,len(b),sha(b),'CRLF',b.count(b'\r\n'))
        for j,l in enumerate(b.decode('utf-8-sig').splitlines(),1):
            if l.strip().startswith(('from .','import cl131','from cl131')):print('DEPENDENCY',k,j,l)
    if k==657:
        with (D/'ticket_4.py').open('xb') as f:f.write(b)
        ck('same gate launcher',sha((D/'ticket_4.py').read_bytes()),sha(b))
self_pin()
print('INTAKE COMPLETE')
