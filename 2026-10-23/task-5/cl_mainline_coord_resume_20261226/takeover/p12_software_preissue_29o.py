from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5211": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stdout.txt",
  "2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374"
 ],
 "6340": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AUDIT_29O.md",
  "a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"
 ],
 "6341": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AUDIT_29O.txt",
  "51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a"
 ],
 "6410": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/tree_o.py",
  "66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61"
 ],
 "6411": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_o.py.in",
  "f31228c61406818d02664ed10ae77724efc9052b5b6af270cfcda0d474151e03"
 ],
 "6419": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/private_o.py",
  "6a54723a86b539edd8006df663a2c6f34fee65114ab665de5411e02724296314"
 ],
 "6421": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/seal_o.py",
  "2331461550af5941d2e9652ba152498267f3aacdb16c2c739bde69d5a6b3adfd"
 ],
 "6422": [
  "cl_mainline_coord_resume_20261226\\takeover\\check_install_cg_dt_29o.py",
  "51e0859380b92e7c0a535f31c0a1a959ba7b10cb0e7d61a3bdd77c63a0e0be5f"
 ],
 "6423": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_install_cg_dt_29o.txt",
  "b114cd3d92185c0349997e41889f134c417b0f25059d59e6f40d8743d30d3a92"
 ],
 "6425": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/HANDOFF_NDP_PREFLIGHT_29O.md",
  "7843a6dcd5cacbada595492b8ea180206c62ca3226816b88009df8c80e00cd71"
 ],
 "6426": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/CLAIMS_HANDOFF_NDP_PREFLIGHT_29O.txt",
  "6c457652cc2601d2c5abcb25e588d3cd9da7f3f85c02c82b70ae3be3676b7909"
 ],
 "6430": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/software.py",
  "cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82"
 ],
 "6435": [
  "cl_mainline_coord_resume_20261226\\takeover\\PACKAGE_CONTACT_29O.md",
  "e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca"
 ],
 "6436": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PACKAGE_CONTACT_29O.txt",
  "64873655d1660c6ce48b3c0d0960f6c6af0e5f07761dcec4b9b764949e3f5e88"
 ],
 "6446": [
  "cl_mainline_coord_resume_20261226\\takeover\\check_stage_o_next.py",
  "ef4f03d3122f517bb35e7655c013c6a1cb84025f2be131f4422da65f85112309"
 ],
 "6447": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_stage_o_next.txt",
  "4e0ef368655657a9ff16b9e5129464042d6b679589ae70b55f593817f2bcb6b2"
 ],
 "6452": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/contact_o.py",
  "234bfc3473dc4d2f905045a47546202ccbdf99f21500b4b26c1999e97f348144"
 ],
 "6457": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/contact.py",
  "be6c22a1a813633368110aae8987004f4faffaf0ebfe89b06143355b1332ecf9"
 ],
 "6458": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/remote.py.in",
  "fd69fd2d4b5ad9a9acd3ce9f59ac352a03f2faf8afdc7814f9a5b8626b8c4409"
 ],
 "6459": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/custody_o.py",
  "9ab63a5cd959a02bfe53b51bde48b7f648ac83f4e69ee9f598c37ac3da375514"
 ],
 "6460": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/journal_o.py",
  "fec5087ba37ac9f7708d9480d4bfbb34eb30748d8aff65c06eec4a6eb72748dc"
 ],
 "6461": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/control_o.py.in",
  "e53c3e07b72032483dbb4a84bc2dd3196a934b96fd53b0260f95602d41cd6453"
 ],
 "6462": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/compose.py",
  "99539387894477935f8f528426e8dc34c42a16eab36fc5590e92a451cdbc953e"
 ],
 "6467": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/records/compose.txt",
  "65d430fcf3b0fa09cfd2f1d254bdc3f08f221c54a3a7d2dd870b268b6c6e37c7"
 ],
 "6477": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/invoke.ps1",
  "9bcc58600f2e2f3c73d3a94df87097a9ab744ff9e5f2b0cf898a456d1d045e02"
 ],
 "6484": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/local_bound.py",
  "786ec4a82874e1c4f0b8a6618be071fd97531c98881578343de109059a55f30c"
 ],
 "6485": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/hold.ps1",
  "86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce"
 ],
 "6486": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/records/e/verify_e.txt",
  "3e3b629e99a97612a208c508d7a9683b5e28ffeed72f4ca2335434273b435e80"
 ],
 "6487": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/records/prepare.txt",
  "64aacabca4121fea719161754b9f2746a2a7dfc812e2f762cbd0b94e3e5959d3"
 ],
 "6488": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/verify_e.py",
  "1b6e09d422680c692c984224d98455ec90fefa18bd760aeca95aad82c62183b9"
 ],
 "6489": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/records/diagnose.txt",
  "1d61f6e65bfe6d0f7839b32be5271d667a40795942b52285942983faea267a71"
 ],
 "6490": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/REPAIR_E.txt",
  "326c39fd472027bda9fe8765c0c08509861257accb219bb472afb77d89e9759c"
 ],
 "6491": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/records/verify_wire.txt",
  "482ecb253865536d90e8c7038f1781a6d548a0aa059e09760109c75030ffb63f"
 ],
 "6492": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/records/verify_contact.post",
  "a795bd593f17abc9d3acc975558b16f83082384d5e2323ce4cb3798792b5f26b"
 ],
 "6493": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [6340,6425,6435]:pair(j)
import ast,json,zlib,zipfile
check('site history',json.loads(v[5211])['versions']['python'],'3.10.22')
check('core entry',all(pins[str(i)][1] in v[6452] for i in (6459,6460,6419,6421,6410,6461)),True)
check('DT contact',('PC CONTACT PASS.' in v[6492],'exit observed=0 expected=0' in v[6492]),(True,True))
check('ND stage',all(v[i].strip().endswith('RESULT: PASS') for i in (6467,6486,6487)),True)
check('ND invoke pins',all(pins[str(i)][1] in v[6477] for i in [6484,6485,3895]) and pins['6457'][1] in v[6484],True)
parsed=ast.parse(v[6462])
st={x.targets[0].id:ast.literal_eval(x.value) for x in parsed.body if isinstance(x,ast.Assign) and isinstance(x.value,ast.Constant)}
def blob(i):return Path(pins[str(i)][0]).read_bytes()
check('bound software',sha(blob(6430)),st['S'])
check('bound bill',sha(blob(6493)),st['M'])
arc=Path(pins['6425'][0]).parent/'software.zip'
check('pinned zip',sha(arc.read_bytes()),st['Z'])
with zipfile.ZipFile(arc) as f:
    check('ordinary count',len(f.infolist()),55)
    print('ND bytes',sum(z.file_size for z in f.infolist()))
def emit(name,data):
    h=zlib.compress(data,9).hex()
    rows=[name+'=(']+[repr(h[i:i+512]) for i in range(0,len(h),512)]+[')','']
    return '\n'.join(rows).encode('ascii')
raw=st['HEAD']+blob(6430)+blob(6458)+emit('ZIP_HEX',arc.read_bytes())+emit('BILL_HEX',blob(6493))+("PIN="+repr(st['Z'])+"\n").encode('ascii')+st['END']
check('request bytes',len(raw),255497)
check('request ordinary',sha(raw),'994f1fe57b47214547c6b7d4183639c86f91e584e7b87fa698b6dd752c8ff374')
check('request linkage',all(sha(raw) in v[k] for k in (6457,6467,6477)),True)
check('parent caution',all('parent' in v[k] for k in (6410,6458)),True)
check('source-only',raw.startswith(b'nvidia-smi --help ') and raw.isascii() and b'\r' not in raw,True)
check('post zip',sha(arc.read_bytes()),st['Z'])
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
