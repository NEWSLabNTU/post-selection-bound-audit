set -eu
date -Is
hostname
cd /home/thsxw/mtr_formal_241/throughput06_20261206/
CUDA_VISIBLE_DEVICES= /usr/bin/python3 -IBS - <<'END_CL1282_PRE'
from pathlib import Path as P
import json,hashlib,sys
def read(p,h):
 a=P(p).read_bytes(); actual=hashlib.sha256(a).hexdigest()
 if actual!=h:raise RuntimeError((p,h,actual))
 print('OK',str(p),actual,len(a),flush=True)
 return a
base=P('/home/thsxw/mtr_formal_241/throughput06_20261206/')
pins={
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/HEADER.json": "33ff5eaaa3a522d71d5765d85faf23bcc15d5e18bc2c8f355d68af1f7cd6c932",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/LEDGER.jsonl": "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/READBACK.json": "2641fff5b186eb0d5a7a8e752de28fdd3b1d154ab8901dc2a2b64edd6a18e5d7",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/RUN_IDENTITY.json": "0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/HEADER.json": "2c8487ea06f20870c8a2a3d9a8f34308b5fc801856a52a74f6be870cd8607308",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/LEDGER.jsonl": "3a993c2f059edc773ac51edaaf0da4c3279ac0960d1caca4ee271d1a2521aaa2",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/MERGE.json": "170b43c3675032d2d92eaa3d7d49867422ecb8391d10b2a3287299f4972a2e77",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/READBACK.json": "12a4cbe5b397abf210e04310b3c187544b6096830d09fc6dc00e02e8a068176b",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/RUN_IDENTITY.json": "aa5c9239612ffc718dc402654f6dff917edf18324ee1ae981601c723a30044af",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/editor.py": "048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py": "3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/mtr_adapter.py": "34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/derived/womd_production_s06.py": "c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/derived/womd_throughput_gpu0.py": "f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/attention_reference.py": "a8e63d0bc4322a36ef6e060ceceee1e90acd6285b4d04cb2f927a7ced5b0255a",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_budget.py": "98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_checkpoint.py": "c5ce221f379f8e5a28cd6f409c57f4f38a3a00c6783f159fbb939cd489180ead",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_config.py": "e2c900f0eceea096fbc2bad2240709a4d9f6c9a0d9df03f665799f1b48306548",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_determinism.py": "54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_env.py": "697e7b5e0c89fe89274e66473db830b979d849eb5f833d4679790b8aea2cd841",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_launcher.py": "f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_ledger.py": "829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_lr_adapter.py": "eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_samples.py": "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_stop.py": "6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_verification.py": "69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/lineage_check.py": "0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/mtr_ordered_data.py": "b1782431fa7a9cdbb224ec60a92b7e12fd05bad9a72fb045fe3dbfaae4fb5830",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/mtr_runtime.py": "272b2b2ba1197093ecde28139e8d28e42f7f011024e0af8cc3dfa759eb995b5f",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/replica_protocol.py": "86440fc248bc9321386ae7065ef74a80236bd74838e468ba5e65531880a8d6d1",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/train_entry.py": "2330bcf6591eff78f3ec946e66f831439a63be10ea90da54f70f8850fddb86af",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl722_mtr_trial_dispatch/trial_eval.py": "db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl131_post_seed2_tools/tools/cl131/common.py": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/INPUT.json": "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/SELECTION.json": "630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/BUILD_RECEIPT.json": "6aeb1dc8d69339a3246481814bd9a5b42da130bc94ef4d8eb7f79308b982dced",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json": "efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548",
 "/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0016/checkpoints/epoch=040-bc48603ed12b14ec1.ckpt": "37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/run.sh": "61c1c194bd888a3e1e6c7e83c766b32f5e236c59a3b32fb565304ab8e5f41390",
 "/home/thsxw/cl870_mtr_5090_short/venv/bin/python": "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"
}
indexes={}
for p,h in pins.items():
 a=read(p,h)
 if p.endswith('LEDGER.jsonl'): indexes[p]=[json.loads(x) for x in a.splitlines()]
 if p.endswith('INPUT.json'): inputs=json.loads(a)['windows']
 if p.endswith('RUN_IDENTITY.json'):
  z=json.loads(a)
  print('model',z['model']['seed'],z['model']['device'],z['model']['torch'],z['model']['matmul_precision'],z['model']['checkpoint_sha256'])
 if p.endswith('MTR_WOMD_S20261006_NAS.json'):
  print('config',list(json.loads(a).keys()))
 if p.endswith('MERGE.json'):assert json.loads(a)['parts'][0]['range_zero_based']==[0,718] and json.loads(a)['parts'][0]['host']=='241'
del a
draw=[300,471,260,292,125,399,25,105,553,669,214,210,654,626,10,564,132,78,327,546,712,342,666,326,681,192,212,470,352,586,613,93]
total=0
for k in draw:
 rec=inputs[k]
 m=rec['meta']
 read(base/'inputs_full_s06_20261209'/rec['file'],rec['sha256'])
 sizes=[]
 for src,rows in indexes.items():
  row=rows[k]
  assert row['window_id']==m['window_id']
  read(P(src).parent/row['file'],row['sha256'])
  sizes.append(row['n_actions'])
 assert len(sizes)==2 and sizes[0]==sizes[1]
 print('COUNT',k,sizes[0])
 total+=sizes[0]
print('READY',len(pins),len(draw),total)
END_CL1282_PRE
CUDA_VISIBLE_DEVICES= /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B - <<'END_CL1282_BUILD'
import torch,numpy,sys
print('BUILD',sys.version,torch.__version__,torch.version.cuda,torch.backends.cudnn.version(),numpy.__version__,torch.__file__)
assert (torch.__version__,torch.version.cuda)==('2.11.0+cu128','12.8')
END_CL1282_BUILD
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv
nvidia-smi -i 0 --query-compute-apps=gpu_uuid,pid --format=csv
date -Is
