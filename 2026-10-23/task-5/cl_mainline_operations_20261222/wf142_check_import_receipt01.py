"""No imports from the bundle or network; compare receipt with the original command."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parents[1]
targets=[["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/service142/lock3265_pc/check3265.sh","d40d99d13ba34863a78bf29fadcf73ae0b235f94c5cce967ec479525136d7f6b"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/service142/lock3265_pc/prepare_r2.py","08009975b9475326889b34f40094ca4dc86ad0730c0a6dbb0fd8c2e79d6bfc3f"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/service142/lock3265_pc/probe142.py.in","289011372a42fdb9f8d42247e66b4f6f106442911419926b7781a5dba8f66b12"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/service142/dependencies142.py","16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/pc13/ends13.py","b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6"],["cl471_wayformer_training/remote/ssh142_log/3264_10.2.15.142/stdout.txt","58f5af3991a36f10e0dafde5aa8435c0126ea78b4a11e7f0278669e3261c804d"],["cl471_wayformer_training/remote/ssh142_log/3264_10.2.15.142/meta.json","fe9095dd00a54000f7f423fa401d51d5489e048bce1f7678f4d1c03ba2cdca31"],["cl471_wayformer_training/remote/ssh142_log/3265_10.2.15.142/stdout.txt","19d70bbc023952d88df947e6bf4f6ec77afd6873d031bedb751ee19857c8c7c1"],["cl471_wayformer_training/remote/ssh142_log/3265_10.2.15.142/meta.json","16ca3a3595eb32bf8c4411cdacfe1d55af49c30a4b73080be96ccd89ef57a96b"],["cl1330_keyan10/wf/approval22/preflight13/sw142_pc01/issue_WF142_SOFTWARE_ONLY/accepted.json","c61598e95b26646e74994e90c25042a5dcbaa33a1fb3db9262a1e146fa9ec537"],["cl_mainline_operations_20261222/WF142_SOFTWARE_RECEIPT_20261222.md","35895f60eeb60f684263b9324eb6f5f17a66e39900eaa9226e2a010624c41123"],["cl_mainline_operations_20261222/CLAIMS_WF142_SOFTWARE_RECEIPT_20261222.txt","037d7e946c65838e1049d296019697b5cb53d18d61aa545212802ecd49cb2b60"],["cl_mainline_operations_20261222/records/check_import142_pc01.txt","9d6fc9869d478772784f5204e76e33412e2c9492a072b8338151b3bc041bd96f"],["cl471_wayformer_training/remote/ssh142.py","03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d"],["cl_mainline_operations_20261222/WF142_IMPORT_ONLY.md","bf1f829b04756f934b784add12e83a0240a11304f9c2f4bf3ba5e28c9f99ffbe"],["cl_mainline_operations_20261222/CLAIMS_WF142_IMPORT_ONLY.txt","b44189ad5e5ace4367c16297fe2db82abc8e89a246bbf5d1fa50de20c5435da9"],["cl471_wayformer_training/remote/ssh142_log/3266_10.2.15.142/meta.json","efc0282e6220fbc6895189c541dd9ed2e3f1a481546ae13b7b7eb22e30ec6799"],["cl471_wayformer_training/remote/ssh142_log/3266_10.2.15.142/request.txt","f61e6a72fb2f4a861e1e44f7cd01e9b71389d90eb0482c39f1bb27144c1bb4b3"],["cl471_wayformer_training/remote/ssh142_log/3266_10.2.15.142/stdout.txt","dc4cd3363db28dc4fca37d4716b59e5d0b5be0a04cae9c20d10fe5d484c37c27"],["cl471_wayformer_training/remote/ssh142_log/3266_10.2.15.142/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],["cl1330_keyan10/wf/approval22/preflight13/records/pre_import_142_01.txt","ffd2ae8e147da080e0537ebdafad4c28ffaa83c7032738954c3bf44ed4e7619e"],["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/mig142_pc_r1/records/pc_import_3266_receive01.txt","70949a5aaea321aaa3fca4eb32cb23844309bf182a459b7f9ad47f4f9bfa8f6a"]]
H=lambda b:hashlib.sha256(b).hexdigest()
raw=[None]
for path,pin in targets:
    v=(D/path).read_bytes()
    assert H(v)==pin,path
    raw.append(v)
print('bound 22 expected and checked')
meta=json.loads(raw[17]); result=json.loads(raw[19]); prior=json.loads(raw[10])
assert meta['n']==3266 and meta['host']=='10.2.15.142' and meta['rc']==0
assert meta['request_sha256']==H(raw[1])
assert raw[1].replace(b'\r\n',b'\n')==raw[18].replace(b'\r\n',b'\n')
assert meta['stdout_sha256']==H(raw[19]) and meta['stderr_sha256']==H(raw[20]) and raw[20]==b''
assert result['n_install']==prior['n']==3265 and result['done']==prior['result']['done'] and result['original_files']==prior['result']['files']==29
assert result['binding']==H(raw[4]) and result['ends']==H(raw[5])
assert result['imported']=='split census receive relay30 channel30 prior30 attach142 port30_142 endpoint142'.split()
assert result['check']=='WF142_IMPORT_ONLY' and result['numpy']=='2.2.6'
assert all(result[k] is True for k in ('symbols','same_objects','same_paths_and_hashes','sys_path_unchanged'))
assert [o['name'] for o in result['anchors']]==['numpy','numpy._core._multiarray_umath']
assert [o['sha256'] for o in result['anchors']]==['6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236','3652e2422976aeefa7d6be767202268b75e25cc14d5c37299fa128a2e1ff782b']
print('PASS import only',meta['start'],meta['end'],meta['rc'],result['check'],'No handshake/proof of forwarding')
