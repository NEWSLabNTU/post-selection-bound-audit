from pathlib import Path
from hashlib import sha256
import base64,json
a={
 "msrc/verify_mtr06.py": [
  "cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/msrc/verify_mtr06.py",
  "6d9e66da845ee73a3ae35f88f365de8288d7b5f709ab47f85018b50915fefa0e"
 ],
 "msrc/139__s07_formal__HEADER.json": [
  "cl829_mtr_formal_training_entry/exec/cl1118_inputs/copies/139__s07_formal__HEADER.json",
  "485f81ce513c9e65e416981e58d62a8e79804bf91dd8aa440ca102ebaede5798"
 ],
 "msrc/139__s08_formal__HEADER.json": [
  "cl829_mtr_formal_training_entry/exec/cl1118_inputs/copies/139__s08_formal__HEADER.json",
  "d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8"
 ],
 "msrc/adapter.py": [
  "cl436_womd_reader_implementation/k31_cl1027/cl1114_h/mtr/adapter.py",
  "a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca"
 ],
 "ksrc/run_k31.py": [
  "cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/ksrc/run_k31.py",
  "b3951b2bf40021fc03e5d6bc7e6b007ded1be3e0617f31e9c29153f134fa06d9"
 ],
 "ksrc/history_k31.py": [
  "cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/ksrc/history_k31.py",
  "d43f1508311fba53cd8602b3e502a226a9cea3f110a343426336b479676d8531"
 ],
 "ksrc/policies.py": [
  "cl436_womd_reader_implementation/k31_cl1027/cl1114_h/policies/policies.py",
  "23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455"
 ],
 "ksrc/features_v1.py": [
  "cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162/features_v1.py",
  "7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af"
 ],
 "inputs/scenario_descriptor_set.pb": [
  "cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/scenario_descriptor_set.pb",
  "3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a"
 ],
 "inputs/windows.jsonl": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl",
  "7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
 ],
 "inputs/indexes/cache/WINDOWS.jsonl": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/indexes/cache/WINDOWS.jsonl",
  "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"
 ],
 "inputs/indexes/EXCLUDED_INPUT_WINDOWS.jsonl": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/indexes/EXCLUDED_INPUT_WINDOWS.jsonl",
  "ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d"
 ],
 "inputs/indexes/stage0/windows.jsonl": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/indexes/stage0/windows.jsonl",
  "968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac"
 ],
 "inputs/native_history_stream_v1.tar": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/native_history_stream_v1.tar",
  "83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794"
 ]
}
d=Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/n0_entry/records/cl1137_descriptors_01.txt').read_text().split('--- remote output ---\n')[1].split('--- end ---')[0].splitlines()
assert len(d)==6
for n in (0,3):
 b=base64.b64decode(d[n+2],validate=True)
 h=sha256(b).hexdigest()
 print(d[n+1],len(b),h,'expected',a["inputs/scenario_descriptor_set.pb"][1])
 assert int(d[n])==len(b)==11807 and h==d[n+1].split()[0]==a["inputs/scenario_descriptor_set.pb"][1]
 if n==0:
  with Path('cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/scenario_descriptor_set.pb').open("xb") as f:f.write(b)
 else: assert b==Path('cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/scenario_descriptor_set.pb').read_bytes()
original=Path('cl131_post_seed2_tools/phase_b/ssh_log.py').read_bytes()
assert original.replace(b"10.4.42.243",b"10.4.42.133")==Path('cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/ssh_log.py').read_bytes()
print("pre-supplement wrapper: host list only; disabled. 133 only cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/ssh_log/0001_10.4.42.133/stdout.txt")
old=Path('cl436_womd_reader_implementation/k31_cl1027/cl1125_k31_pc/history_k31.py').read_text().splitlines()
new=Path('cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/ksrc/history_k31.py').read_text().splitlines()
assert [l for l in old if not l.startswith(('FX=','T5='))]==[l for l in new if not l.startswith('FX=')]
for k,(s,e) in a.items():
 f=Path(s)
 h=sha256()
 with f.open('rb') as stream:
  for raw in iter(lambda:stream.read(2**20),b''):h.update(raw)
 print(k,f.stat().st_size,h.hexdigest(),'expected',e)
 assert h.hexdigest()==e
with Path('cl436_womd_reader_implementation/k31_cl1027/cl1137_real_inputs/records/inputs.json').open('x') as out:json.dump(a,out,indent=1)
print('PASS')
