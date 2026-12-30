from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[10]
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
 "4406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4407": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "4563": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/engine.py",
  "dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810"
 ],
 "4564": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "4565": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/software.py",
  "cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82"
 ],
 "4566": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/control.py",
  "ba79cda570e753407b66a2b352103355eb7e8ca3a9953aa4a2bb3a39125c25f2"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "6250": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/REQUEST_NDP_BATCH_29N.json",
  "3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6308": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "6443": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re,ast,json
def show(i,n,s):
    print(i,n,re.sub('[0-9a-fA-F]{64}','[pin]',s))
bill=raw(4564)
for i in (6282,6281,6294,4406,4407,5922):
    path,h=ref[str(i)]
    raw(i)
    print('inventory',i,Path(path).name,'observed exact',sum(h in row for row in bill),'expected if in original install',1,'otherwise requires separate binding')
for i in (4563,4565,4566,5922,6305,6308):
    src=raw(i)
    for n,line in enumerate(src,1):
        if re.search(r'(^def |^class |^    def |valid_from|valid_until|confirmed_row|admitted_ns|approval|generation|expires_ns|grant_sha|scope|\.supervise\(|\.worker\(|\.acquire\(|\.entry\(|\.reconcile\(|elapsed_ns|\.retain_in_domain\()',line):
            show(i,n,line)
ck('engine',json.loads('\n'.join(raw(6250)))['software']['engine.py'],ref['4563'][1])
line,=[l for l in raw(6443) if l.startswith('REQUEST=')]
content=(T/ref['6366'][0]).read_bytes()
ck('software-only capacity request',hashlib.sha256(content.replace(b'\r\n',b'\n')).hexdigest(),ast.literal_eval(line.split('=',1)[1]))
print('RESULT: PASS')
