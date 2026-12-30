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
 "569": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\ticket_p.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "610": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\review5\\code\\deps241.py",
  "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
 ],
 "611": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\review5\\code\\site241.py",
  "7fd253745a6e718dbe9658524e15933cb55f7e5048b0786a391a42c882be3910"
 ],
 "612": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\review5\\code\\contract.py",
  "e6336eb66a793f7f9ecd3766a6c2ee208fe25465fe9361c0073c675a7ccbfa8c"
 ],
 "613": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\review5\\code\\worker241.py",
  "bc6532846e2ee0bf29852586f4a1a6b8701a5f91ae57cbaa552ea3ba838324eb"
 ],
 "614": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\libs241.sh",
  "11dffca118ce6d4fe8d02c2bd073f37fe6c8c8a11205f172f7c20539084b7b04"
 ],
 "615": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\buildlibs.py",
  "728314e4f58321ffb68aa5b2ed74365ed39c71650199d8ab3319e15d84ab71ef"
 ],
 "5878": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ]
}
self_pin()
for k in P:
    i=int(k)
    raw=pin(i)
    if i in (411,412,413,414,7165):
        print('SOFTWARE',i,Path(P[k][0]).name,len(raw),sha(raw))
    elif i==569:
        path=D/'ticket_q.py'
        with path.open("xb") as f:f.write(raw)
        ck('unchanged gate launcher',sha(path.read_bytes()),P[k][1])
    elif i==5878:
        print('GOVERNING',raw.decode('utf-8-sig').splitlines()[4][:220])
    else:
        rows=raw.decode("utf-8-sig").splitlines()
        print('SCOPE',i,'ordinary scripts, no lookup of referenced objects')
        for term in ['h5py','cl149_gate','formal_s20261007','unitraj_cu128','BINARY','version_info']:
            print('LOCATE',i,term,[j for j,r in enumerate(rows,1) if term in r])
        if i in (610,615):
            for j,r in enumerate(rows,1):
                if re.search("BINARY|REAL=|ENV=|RUNTIME=|h5py|root=Path|glob[(]",r):
                    print('CODE',i,j,r)
self_pin()
print('PREPARATION ONLY')
