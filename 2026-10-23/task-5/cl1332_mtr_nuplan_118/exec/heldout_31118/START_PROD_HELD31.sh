nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv,noheader
set -eu
umask 077
ulimit -c 0
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
D=/home/thsxw/labdrive_home
L=/home/thsxw/labdrive_home/mtr_formal/nuplan
date -Is
[ "$(hostname)" = newslab-118-server ]
cd "$P"
df -B1 --output=target,avail "$D"
mountpoint -q "$D" || { echo LAB_DRIVE_NOT_MOUNTED; exit 2; }
echo '07f444f87d8cbf51133cb3c761e83c8fbe9c88837d10ea3ec71c8a68cf89b381  /home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/WINDOWS.jsonl' | sha256sum -c --quiet || { echo INPUT_DIGEST_MISMATCH; exit 2; }
echo '338edf494de5f15a404e7cd375be27acfe1231e8b0cac357e6c231cf1e075164  tools/ledger_4090_held31.py' | sha256sum -c --quiet
test -w "$L" || { echo LAB_DRIVE_NOT_WRITABLE; exit 2; }
mkdir "$L/heldout_ledgers_4090_20261231_01"
echo "LAB_DRIVE_NEW heldout_ledgers_4090_20261231_01"
mkdir jobs/held31_gpu1 log/held31_gpu1
test ! -e tools/chain_prod_held31.sh
cat > tools/chain_prod_held31.sh <<'END_FILE_0'
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
PAUSE=60
SET=$1
CARD=$2
L=$P/log/$SET
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
cd "$P" || exit 2
while read -r JOB SHA CORE MIB SECOND; do
  case "$JOB" in
    held31_certificate_s06) : ;; # CL1017-27 K4f and K4c
    held31_certificate_s07) [ -f "$P/K407_F01/receipt.json" ] && [ -f "$P/K407_C01/receipt.json" ] || SECOND=0 ;;
    held31_certificate_s08) [ -f "$P/log/checks_gpu0_s08_w2/K4_PASS.txt" ] || SECOND=0 ;;
    *) SECOND=0 ;;
  esac
  WAITS=0
  FAILS=0
  while :; do
    echo "$(date -Is) start $JOB waits $WAITS failures $FAILS second_card_mib $SECOND"
    env $ENVV PYTHONHASHSEED=202610${JOB: -2} CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_held31.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB" --second-increment-mib "$SECOND" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    if [ $RC -eq 4 ] && [ $WAITS -lt 1440 ]; then WAITS=$((WAITS+1)); sleep $PAUSE; continue; fi
    if [ $RC -eq 3 ] && grep -Eiq 'checkpoint|digest|input identity|action count|weights.*sha' "$P/ctl/$JOB"/worker_*.err; then break; fi
    if [ $RC -eq 3 ] && [ $FAILS -lt 2 ]; then FAILS=$((FAILS+1)); SECOND=0; sleep 10; continue; fi
    break
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -ne 0 ]; then echo "$(date -Is) CHAIN_STOPPED at $JOB"; exit 1; fi
  "$PY" -IB - "jobs/$SET/$JOB.json" <<'CLOSE_LEDGER' || exit 1
import hashlib,json,sys
from pathlib import Path
j=json.loads(Path(sys.argv[1]).read_bytes())
out=Path(j['out'])
meta=json.loads((out/'RESULT.json').read_bytes())
header=(out/'HEADER.json').read_bytes()
lines=(out/'LEDGER.jsonl').read_bytes()
d=hashlib.sha256(lines).hexdigest()
if d!=meta['ledger_jsonl_sha256'] or hashlib.sha256(header).hexdigest()!=meta['header_sha256'] or json.loads(header)['ledger_jsonl_sha256']!=d:
    raise SystemExit('STOP digest')
windows=Path(j['windows_jsonl']).read_bytes()
if hashlib.sha256(windows).hexdigest()!=j['windows_jsonl_sha256']: raise SystemExit('STOP input digest')
ref=[json.loads(s) for s in windows.splitlines()]
rows=[json.loads(s) for s in lines.splitlines()]
if not len(rows)==len(ref)==meta['written']==4817: raise SystemExit('STOP count')
for w,r in zip(ref,rows):
    if w['window_id']!=r['window_id'] or 1+(w['n_slots']-1)*(1+w['n_candidates'])!=r['n_actions']: raise SystemExit('STOP action count or key')
if sum(w['n_actions'] for w in rows)!=meta['actions']: raise SystemExit('STOP actions')
print('CLOSED',j['name'],len(rows),meta['actions'],d,meta['header_sha256'],meta['seconds'],flush=True)
CLOSE_LEDGER
done < "$P/jobs/$SET/ORDER.txt"
echo "$(date -Is) CHAIN_COMPLETE"
END_FILE_0
echo 'd5d34fdb36e47ef61eb25d5ed3d86bcb0098ec2d40f7c2ab9ea05903ffb3afc0  tools/chain_prod_held31.sh' | sha256sum -c --quiet
test ! -e payload/EVAL_FORMAL_118_GPU0_held31.json
cat > payload/EVAL_FORMAL_118_GPU0_held31.json <<'END_FILE_1'
{
  "fields": {
    "accelerator": {
      "value": "gpu"
    },
    "accumulate_grad_batches": {
      "value": 4
    },
    "approved_environment_exceptions": {
      "value": [
        {
          "kind": "metadata_missing",
          "metadata_version": null,
          "module": "lightning_fabric",
          "real_path": "/home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages/lightning_fabric/__init__.py",
          "sha256": "548300ef35a4c4cfde13441afe22592a90caf89bee6030595bc299d267916835",
          "version_attribute": "2.6.6"
        },
        {
          "kind": "version_attribute_missing",
          "metadata_version": "0.4.3",
          "module": "metadrive",
          "real_path": "/home/thsxw/cl820/venv/lib/python3.10/site-packages/metadrive/__init__.py",
          "sha256": "ea8917520e4b3bec24959e03a3458b64c02837f6f6c5792a24cafcf6ce77c532",
          "version_attribute": null
        },
        {
          "kind": "version_attribute_missing",
          "metadata_version": "0.0.1",
          "module": "scenarionet",
          "real_path": "/home/thsxw/cl820/venv/lib/python3.10/site-packages/scenarionet/__init__.py",
          "sha256": "9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228",
          "version_attribute": null
        }
      ]
    },
    "approved_verification_rule_version": {
      "value": "__PENDING_DECISION__"
    },
    "benchmark": {
      "value": false
    },
    "bound_import_sha256": {
      "value": {
        "h5py/__init__.py": "d4a46803087247cef67ee34a4d98d797be2f55b1f9230bc5f8a1fa358f8d1b87",
        "numpy/__init__.py": "6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236",
        "pytorch_lightning/trainer/trainer.py": "1f3e0b423fb88e68dbb2b1852ed71bbbb59f4c4a136acfc9cb5b77679b8e0b7b",
        "torch/optim/adamw.py": "54299056b7745c162192132bb6028f3387c05ff4203518ff0240058584968312",
        "torch/optim/lr_scheduler.py": "e5618b99182cb3fcbf6155e5b6f00fd471a0933272db098c375bdb90a64b2084",
        "torch/serialization.py": "ce5bc5ca6a8faa2b5aee2c72ff1f1d4b02c2a2d82e96886de74ae9fc436a7f67"
      }
    },
    "bound_source_sha256": {
      "value": {
        "unitraj/configs/config.yaml": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",
        "unitraj/configs/method/MTR.yaml": "19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74",
        "unitraj/data_analysis.py": "98f46730b3fe3f60c93287f585ead39d0cd11f2b24692bb2f63d1170b3eed51b",
        "unitraj/datasets/EMP_dataset.py": "9db63f17258e3133a25990a4cafa88c1852b1da22f478246bf5e2a3f0160b3d4",
        "unitraj/datasets/MTR_dataset.py": "4be79963d616b6074dceeb2bc2adddf0b26d7ec540d76e1bfb1349af629d0c6c",
        "unitraj/datasets/SMART_dataset.py": "5db232c8476a6609159e30f0802ce518e32983fa8f8330506964efbef06e46ad",
        "unitraj/datasets/__init__.py": "0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485",
        "unitraj/datasets/autobot_dataset.py": "620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41",
        "unitraj/datasets/base_dataset.py": "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",
        "unitraj/datasets/common_utils.py": "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a",
        "unitraj/datasets/fmae_dataset.py": "dc07eb4491d1757353c782f93226a28b872ce51cd8f2ce50508db5e48c735625",
        "unitraj/datasets/types.py": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",
        "unitraj/datasets/wayformer_dataset.py": "d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490",
        "unitraj/evaluation.py": "e46bdd2e3eefaa6abf1053f31f2cb61d1a50b79954cf8b1a10ac44e3059b2589",
        "unitraj/k_means.py": "311f5c7efa1666a5a2de9e061770b8df341b2bfdfd335cf00eecf62bce27d14e",
        "unitraj/models/__init__.py": "b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120",
        "unitraj/models/autobot/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/autobot/autobot.py": "ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431",
        "unitraj/models/base_model/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/base_model/av2_eval.py": "ca9da8e5c7df534454cfc7cffc3a799f005020bff4aa3f1ed4a6fc513d09d267",
        "unitraj/models/base_model/base_model.py": "86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65",
        "unitraj/models/base_model/model_utils.py": "08ad9c6de9eadaba1bcb6a1defbe9717f4c705cc5e5b95b86994b6469b8e7086",
        "unitraj/models/base_model/waymo_eval.py": "0a71525d36dfcb1a5cf6d5212332981065d557b7405984f7632b75b031e52ed1",
        "unitraj/models/emp/emp.py": "adfcfb841beccd7c3d617ebf2421e7e293f25e9711d6cf96df2943b7bc30db5b",
        "unitraj/models/emp/layers/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/emp/layers/lane_embedding.py": "78e2dd22a7e303cf0be305253dfb6dad443fa454f421e3002b1726430ae538e6",
        "unitraj/models/emp/layers/multimodal_decoder_emp.py": "8d33e3339be4291af254669c04089de6c326ae577d3564231d7918cc5bd7c541",
        "unitraj/models/emp/layers/multimodal_decoder_emp_attn.py": "7e8c81656318d4622cfa8e398d8c529b3d4d90ae9824ecbd6e316a28431446c1",
        "unitraj/models/emp/layers/transformer_blocks.py": "69f19472f124529707c66e4d562aa83e7ecfc5950fdfaf1719be0f2e464a7aa2",
        "unitraj/models/emp/optim.py": "5a602966f2f5c923c504ce1108129c94995d0aaa45204d4910254b630e042aaa",
        "unitraj/models/emp/trainer_forecast.py": "26004319aeed1d9c16441403a42556925a7e38579dac05f635d1c990b07ccb53",
        "unitraj/models/fmae/layers/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/fmae/layers/agent_embedding.py": "2095a9785d7a3b1d08f0ddac18ba1f460a0c5f217ec6aaeb0856068d46adc307",
        "unitraj/models/fmae/layers/lane_embedding.py": "78e2dd22a7e303cf0be305253dfb6dad443fa454f421e3002b1726430ae538e6",
        "unitraj/models/fmae/layers/multimodal_decoder.py": "2c5b3c2d012f7680fae780f883a5282171a68e80fb0942acd29769f1323f12c4",
        "unitraj/models/fmae/layers/transformer_blocks.py": "486d85b2bfa0666667a9cf03010eb3f93b7ae074eef06eb9e853579a7cda40e5",
        "unitraj/models/fmae/model_forecast.py": "d8ea3e9a31cdd19117145904da551aab1071b01f75f6c3ab512506461589159f",
        "unitraj/models/fmae/model_mae.py": "abde00ca81e751fe338b0ae6dcc017ea77d8e64286dd06f7bd259bfe7c9338f9",
        "unitraj/models/fmae/multiagent/model_forecast_ma.py": "54eabc674a00c7739adc09368802067e072b5440ee0ab467af827ed418f3a3c8",
        "unitraj/models/fmae/multiagent/trainer_forecast_ma.py": "4107a2d12e018a688a6892d7ec51fc9864c99529f1d7821994430923b2cb35ca",
        "unitraj/models/fmae/optim.py": "5a602966f2f5c923c504ce1108129c94995d0aaa45204d4910254b630e042aaa",
        "unitraj/models/fmae/trainer_forecast.py": "d01f5d380b4380d77c80a10a42f5f3d5e1b4fe91127b3b47bf167646dc34c7f3",
        "unitraj/models/fmae/trainer_mae.py": "beb87d6f20ccce0fbd6f75b2ec931acef9ab4c189ed8286ce866c118c331c108",
        "unitraj/models/mtr/MTR.py": "9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b",
        "unitraj/models/mtr/MTR_utils.py": "0dab597def901219700e8d0624f8b4f876072031a0aa1bf465d3046da812c0df",
        "unitraj/models/mtr/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/cluster_64_center_dict_6s.pkl": "c4239e2f6261e1811de43fcf5a65e19245cf0cc1bbb281c52119bf250d7bab88",
        "unitraj/models/mtr/loss_utils.py": "edc9aa03798de0b879cbb59afe9a46ebfc7caa074e789d37ed3b8b9d37af7b0e",
        "unitraj/models/mtr/motion_utils.py": "ffbe20ea9751ad09902b8073314dd8f669255d87625f7bd00f9dfd8cf6bd6a3d",
        "unitraj/models/mtr/ops/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/ops/attention/__init__.py": "df954419d0f1abab3e751f1ff8da149cac7c63ef04ff090a818137f943c3d4be",
        "unitraj/models/mtr/ops/attention/attention_cuda.cpython-310-x86_64-linux-gnu.so": "33aceb13fe0cf8c0470b180771c6da2c6937ca6b6b52967d11d12a7e82cc71a3",
        "unitraj/models/mtr/ops/attention/attention_utils.py": "7d33b2cd30e33e61a813fd6d1a69822b36a5eda4d8047ebe2e61bb37f91dfba1",
        "unitraj/models/mtr/ops/attention/attention_utils_v2.py": "5996c142d8fda15c2d5cff39877f4923cd15f64459d3103b83a761cad926f6f3",
        "unitraj/models/mtr/ops/attention/src/attention_api.cpp": "8cc9dba7349667470924b7b3bda7a684435e0673729ab0fbbf0227170e771b1d",
        "unitraj/models/mtr/ops/attention/src/attention_func.cpp": "4294b7bc2b1112655bff967baffc5a818675e6c4dc95ecf6b1810f9cd09297a0",
        "unitraj/models/mtr/ops/attention/src/attention_func.h": "8631c606e93d87e420962a1bfb5d056868985f67a2e269d2632d35a70dc80ef8",
        "unitraj/models/mtr/ops/attention/src/attention_func_v2.cpp": "d14f672c471af98f4c44564a39e382505e9416bc965628a1c51c3b9bde6a85ce",
        "unitraj/models/mtr/ops/attention/src/attention_func_v2.h": "1f795da949659faadbd36a23226c2fdde5df5443a8161bfee799557f89ca634a",
        "unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel.cu": "c9789ecac9f30bc2843e9d0d6368f6f65091228de64c5b3653a1f7d384becdc3",
        "unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu": "35ebd7d88879b2ea663ca454c078b596add35f3b629614fa6a13e23fc81d6e98",
        "unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel.cu": "e30fb04e1b951747e1cc4fb4598836c533b68857ae2a3c146561f41bcadde04e",
        "unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu": "fe7a5d9487d1c965f10e3a74373d5a7475c2b455d1ad1f8fa0cd91e79f9c1cc1",
        "unitraj/models/mtr/ops/knn/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/ops/knn/knn_cuda.cpython-310-x86_64-linux-gnu.so": "0c4a5aa42dcc3a5cb42025d7e01bd2c9e9f7551dcce097370fbf3f090847d844",
        "unitraj/models/mtr/ops/knn/knn_utils.py": "f81e8e3e640c4afbf4a66bda090213f0ffa2a05c174594b8005c362b33e22084",
        "unitraj/models/mtr/ops/knn/src/knn.cpp": "760263b7ace1c5cde8dcc5361b1e03c415b99c8863c880f595f6f857b0ecdafc",
        "unitraj/models/mtr/ops/knn/src/knn_api.cpp": "3bccb8876a65232acb6d3af6e9441be2a59d786af11ce9af994ddc66739ecba8",
        "unitraj/models/mtr/ops/knn/src/knn_gpu.cu": "d3470c1c625fee36b5e1c104489f0ce14a382b107b5df98e82f75cd93a153c50",
        "unitraj/models/mtr/ops/knn/src/knn_gpu.h": "f32fbd2f47726f40c1ac86bfa500a4edd4db976038b67556f63372441ace8e9e",
        "unitraj/models/mtr/transformer/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/transformer/multi_head_attention.py": "0ffc5876485ad2e29ec1fd8f61025e8e1d43a51ec11a93314d28e2c8f7f4d32a",
        "unitraj/models/mtr/transformer/multi_head_attention_local.py": "c59488d3546cdac2685d7ffda18db832246b885dfdec901450b6679648744c4c",
        "unitraj/models/mtr/transformer/position_encoding_utils.py": "8593a16a0bff2465541a7fc82bbde569fb3def737e6a490b6317f39506484267",
        "unitraj/models/mtr/transformer/transformer_decoder_layer.py": "d07da43219c2425a4547a7340870a41e553295ad6962c0ad40057c00f86244c0",
        "unitraj/models/mtr/transformer/transformer_encoder_layer.py": "cb35661bffea9cdaee6ccced52861f3803309193c816b15090ef9fcb1e6cfa7f",
        "unitraj/models/smart/layers/__init__.py": "69c0b8f73dc49f3a66622efb84fb3dc75db22bfb7644ac9dd31bec2224a18e16",
        "unitraj/models/smart/layers/attention_layer.py": "f391838ac3a5e6d12cf495ed2f281e4785362d357553a7e43a2894d5a98911b0",
        "unitraj/models/smart/layers/fourier_embedding.py": "1de04281fc300c13e0ea87a1c34c57fedb1af433bc134043c8c4806d28781f00",
        "unitraj/models/smart/layers/mlp_layer.py": "ef054d47211d0b4d6db07f272aef45bd3774b42aeb07c4d3e116f0af8fefb323",
        "unitraj/models/smart/metrics/__init__.py": "57af72f3718ff4106b0127696088ed097993346b382341431120f246776a102e",
        "unitraj/models/smart/metrics/min_ade.py": "b07cf10b2b5bb5a4ad31f9b9dcca22726b123b10c8e8b09ea3e132a865012c93",
        "unitraj/models/smart/metrics/min_fde.py": "921afb62a19ef9064773de10238d5421190ca7d54c8b870d3e26c510d71f43ab",
        "unitraj/models/smart/metrics/next_token_cls.py": "5a2fde2d7cda4c47320f903556a7a978d22bc6430b6987686e25a5e39c341739",
        "unitraj/models/smart/metrics/utils.py": "0509024e44f66d19b54ab3f45dec89a7519140b8dd24bad35f6725a84be75e9c",
        "unitraj/models/smart/modules/__init__.py": "6c304a3d05f3eaa6fdbb67f253c45597a59cb4a8106855714e9eeb4635905144",
        "unitraj/models/smart/modules/smart_decoder.py": "f674d9e2ff77bb5e6413658fe135b5d34ad1caeb7dc9db6252cbc765efedb060",
        "unitraj/models/smart/smart.py": "4f9cffea3ba7817d090b37a7a51e6111f0e68449b03002e4903e223d6bd66c61",
        "unitraj/models/smart/smart_utils.py": "c4f0cad0e5086769f9f093963ae35e31ff37c761a84685c216ef1f92980f16e9",
        "unitraj/models/wayformer/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/wayformer/wayformer.py": "98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873",
        "unitraj/models/wayformer/wayformer_utils.py": "c77e50ce7bda331ba3182fad81bd94d1488426a10adea5110db844508d41f369",
        "unitraj/train.py": "0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3",
        "unitraj/utils/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/utils/config.py": "386d02bef38aa777ab45f166d05f523f89702a0a55409ac918496f04db75b56d",
        "unitraj/utils/submission_av2.py": "76ac26fd096d7524269ca8a9639535577a2f21fabf48cdb6a37ecd7db709480c",
        "unitraj/utils/tsne.py": "165467124c42e82f52047826b3db7b49d137192e7adfaa0fb5de30cf2d5d26f2",
        "unitraj/utils/utils.py": "a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a",
        "unitraj/utils/visualization.py": "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80"
      }
    },
    "budget_failure_retention_reserve_bytes": {
      "value": 67108864
    },
    "budget_log_reserve_bytes": {
      "value": 268435456
    },
    "budget_recovery_copy_reserve_bytes": {
      "value": 268435456
    },
    "budget_reservation_bytes": {
      "value": 8589934592
    },
    "budget_save_hard_limit_bytes": {
      "value": 2147483648
    },
    "budget_verification_reserve_bytes": {
      "value": 16777216
    },
    "cache_path": {
      "value": "/home/thsxw/labdrive_home/cl820_sample1024"
    },
    "checkpoint_monitor": {
      "value": null
    },
    "controlled_stop": {
      "value": "__PENDING_DECISION__"
    },
    "coverage_declared": {
      "value": {
        "purpose": "two complete accumulation groups on the certified smoke subset"
      }
    },
    "data_order_seed": {
      "value": 20261006
    },
    "debug": {
      "value": false
    },
    "deterministic": {
      "value": true
    },
    "devices": {
      "value": [
        0
      ]
    },
    "drop_last": {
      "value": false
    },
    "entry_code_sha256": {
      "value": {
        "attention_reference.py": "a8e63d0bc4322a36ef6e060ceceee1e90acd6285b4d04cb2f927a7ced5b0255a",
        "entry_budget.py": "98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219",
        "entry_checkpoint.py": "1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6",
        "entry_config.py": "e2c900f0eceea096fbc2bad2240709a4d9f6c9a0d9df03f665799f1b48306548",
        "entry_determinism.py": "54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f",
        "entry_env.py": "697e7b5e0c89fe89274e66473db830b979d849eb5f833d4679790b8aea2cd841",
        "entry_launcher.py": "f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746",
        "entry_ledger.py": "829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988",
        "entry_lr_adapter.py": "eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0",
        "entry_samples.py": "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd",
        "entry_stop.py": "6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9",
        "entry_verification.py": "69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be",
        "lineage_check.py": "0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0",
        "mtr_ordered_data.py": "9e888edb3462d74ad2c154920f8c9819713a344d35c99ba818d9be39167b0a15",
        "mtr_runtime.py": "4f45baec64f2a9c6baa86333d3fa4eb8f8b31f712740b4213f8b7d0b65141aba",
        "train_entry.py": "1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0"
      }
    },
    "exp_name": {
      "value": "cl829-smoke"
    },
    "first_seed_lineage_sha256": {
      "value": "__PENDING_DECISION__"
    },
    "float32_matmul_precision": {
      "value": "medium"
    },
    "formal_run_application": {
      "value": "__PENDING_DECISION__"
    },
    "formal_stage_cap_bytes": {
      "value": "__PENDING_DECISION__"
    },
    "frozen_h_manifest": {
      "value": {
        "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/membership.jsonl",
        "sha256": "5024c7de939cb1282f37bada026dd160cac14e6c7665597fabf0d77f51620d7f"
      }
    },
    "frozen_root_record": {
      "value": {
        "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/root_record.json",
        "sha256": "b382427a72af857628f54eb6d7f7b2da404c888ad15633e9f5e6377442a42c7a"
      }
    },
    "gpu_allocator_limit_mib": {
      "value": null
    },
    "gpu_bus_id": {
      "value": null
    },
    "h5_path_map": {
      "value": null
    },
    "interpreter_path": {
      "value": "/home/thsxw/cl820/cl823/venv/bin/python"
    },
    "learning_rate": {
      "value": 0.0001
    },
    "ledger_endpoint": {
      "value": null
    },
    "load_num_workers": {
      "value": 0
    },
    "local_budget": {
      "value": {
        "free_floor_bytes": 1,
        "quota_bytes": 8589934592
      }
    },
    "logger": {
      "value": "none"
    },
    "lr_scale_with_batch": {
      "value": false
    },
    "max_epochs": {
      "value": 40
    },
    "method_yaml": {
      "value": {
        "path": "/home/thsxw/cl820/cl823/src/unitraj/configs/method/MTR.yaml",
        "sha256": "19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74"
      }
    },
    "multistep_lr_adapter": {
      "value": "drop_verbose_keyword_v1"
    },
    "num_sanity_val_steps": {
      "value": 0
    },
    "output_dir": {
      "value": "/home/thsxw/mtr_formal_118/smoke_v1/runs/cl829-reference-smoke-b"
    },
    "parent_roots": {
      "value": "__PENDING_DECISION__"
    },
    "pin_memory": {
      "value": false
    },
    "precision": {
      "value": "32-true"
    },
    "preregistered_recovery_reasons": {
      "value": "__PENDING_DECISION__"
    },
    "profiler": {
      "value": "none"
    },
    "remove_outliers": {
      "value": false
    },
    "required_process_env": {
      "value": {
        "CUBLAS_WORKSPACE_CONFIG": ":4096:8",
        "CUDA_DEVICE_ORDER": "PCI_BUS_ID",
        "CUDA_VISIBLE_DEVICES": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
        "PYTHONHASHSEED": "20261006",
        "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True"
      }
    },
    "run_identity": {
      "value": "cl829-reference-smoke-b"
    },
    "run_phase": {
      "value": "server_test"
    },
    "seed": {
      "value": 20261006
    },
    "seed_policy": {
      "value": {
        "first": 20261006,
        "required_followups": [
          20261007,
          20261008
        ]
      }
    },
    "segment": {
      "value": {
        "compare_checkpoint_epochs": [
          1,
          2
        ],
        "max_epochs": 2,
        "sample_indices_file": {
          "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/indices.json",
          "sha256": "656abe120dc1aaac07f8360af00dc771aa0e72f043c2862f1cb497357b0c7e2f"
        }
      }
    },
    "site_pth_bindings": {
      "value": {
        "files": {
          "cl820_runtime.pth": "ce6517cc321ee5dbb5a05e1e2988715684dbe48aadcb00696f47e4009c0a602b",
          "distutils-precedence.pth": "2638ce9e2500e572a5e0de7faed6661eb569d1b696fcba07b0dd223da5f5d224"
        },
        "purelib": "/home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages"
      }
    },
    "stage_name": {
      "value": "mtr_training"
    },
    "stage_test_cap_bytes": {
      "value": 17179869184
    },
    "strategy": {
      "value": "auto"
    },
    "test_application": {
      "value": null
    },
    "train_batch_size": {
      "value": 64
    },
    "train_roots": {
      "value": [
        {
          "artifact_sha256": "bcb026f6226227cddd135092cc66ae3dcaf176bb45b9f4cc61b3e4f50114e2f8",
          "h5_dir": "/home/thsxw/labdrive_home/cl820_sample1024",
          "h_count": 1024,
          "max_data_num": null,
          "root_id": "cl820_sample1024",
          "starting_frame": 0,
          "train_data_path": "/home/thsxw/labdrive_home/cl820_sample1024"
        }
      ]
    },
    "train_shuffle": {
      "value": false
    },
    "unitraj_root": {
      "value": "/home/thsxw/cl820/cl823/src"
    },
    "upstream_config_yaml": {
      "value": {
        "path": "/home/thsxw/cl820/cl823/src/unitraj/configs/config.yaml",
        "sha256": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b"
      }
    },
    "use_cache": {
      "value": true
    },
    "verification_roots": {
      "value": "__PENDING_DECISION__"
    },
    "write_domain": {
      "value": "/home/thsxw/mtr_formal_118/smoke_v1"
    }
  },
  "mtr": {
    "anchors": {
      "path": "/home/thsxw/mtr_eval_118_20261212/payload/nuplan_intention_points.pkl",
      "sha256": "c1d3ca46cde28bebfc4c41baf5f2cef699ceb242ccc4fea10bfdfd71633b38fa"
    },
    "dataset": "nuplan",
    "extra_purelib": [
      "/home/thsxw/cl820/venv/lib/python3.10/site-packages"
    ],
    "mount": {
      "fstype": "fuse.sshfs",
      "path": "/home/thsxw/labdrive_home",
      "source": "thsxw@140.112.28.100:/home"
    },
    "mount_status_path": "/home/thsxw/mtr_formal_118/smoke_v1/control/reference_mount_b.json",
    "order": {
      "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/ordered.jsonl",
      "sha256": "3f713e0ef494e74ce92cd6734664db438cff702c92e622103207a8a54b0175a0"
    },
    "purpose": "smoke",
    "reference_backward": true,
    "registered_identity": "cl829-reference-smoke-118",
    "registration": {
      "path": "/home/thsxw/mtr_formal_118/smoke_v1/control/reference_smoke_registration.json",
      "sha256": "0c243b3ea84855468f39ea58f619f4d0bfcffa9220ce7b76f4c33323bda6ea1e"
    },
    "replica": {
      "mount": {
        "fstype": "fuse.sshfs",
        "path": "/home/thsxw/labdrive_home",
        "source": "thsxw@140.112.28.100:/home"
      },
      "path": "/home/thsxw/labdrive_home/mtr_formal/reference_smoke_b"
    },
    "restart": null
  },
  "schema": "cl94-run-config-v2",
  "status": "CL829_SMOKE_ONLY"
}
END_FILE_1
echo '964a017f9737de8812fb816b3c836ef46120124d11ea55ab40c1ea4e5b84e45f  payload/EVAL_FORMAL_118_GPU0_held31.json' | sha256sum -c --quiet
test ! -e jobs/held31_gpu1/held31_formal_s06.json
cat > jobs/held31_gpu1/held31_formal_s06.json <<'END_FILE_2'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/held31_formal_s06",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_FORMAL_118_GPU1.json",
 "formal_config_sha256": "d0373c3cc703d9b4bb5bb94881fe95c037cbc3a283035169a791b483ef2745a0",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_inputs_split_r2.py e80b51ee, 241 heldout_input_20261231_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_06_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "held31_formal_s06",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/held31_formal_s06",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/held31_formal_s06.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261006,
 "selection": "all",
 "spool": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/.part_held31_formal_s06",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/WINDOWS.jsonl",
 "windows_jsonl_sha256": "07f444f87d8cbf51133cb3c761e83c8fbe9c88837d10ea3ec71c8a68cf89b381",
 "windows_total": 4817,
 "workers": 2
}
END_FILE_2
echo '5cb0b7ed2578bdf5ae1479cf58f94e65a04a5c016e594c3761c518ddb8271f65  jobs/held31_gpu1/held31_formal_s06.json' | sha256sum -c --quiet
test ! -e release/held31_formal_s06.json
cat > release/held31_formal_s06.json <<'END_FILE_3'
{
 "job_core_sha256": "d20dbb102e5b699650dcc45c62590b79add2d86f3e5378057ec855217be8c4b7",
 "release_doc_sha256": "e4860aacc2afe3ae92636f0dd6a1f81c21cd0f4701e8d78e36a305c6146b288d",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261006
}
END_FILE_3
echo '0909f4c81ab64ccded329329b0a6ecb051b811f61f8be18d93d52f901427b66a  release/held31_formal_s06.json' | sha256sum -c --quiet
test ! -e jobs/held31_gpu1/held31_formal_s07.json
cat > jobs/held31_gpu1/held31_formal_s07.json <<'END_FILE_4'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/held31_formal_s07",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_07_118_GPU1.json",
 "formal_config_sha256": "48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_inputs_split_r2.py e80b51ee, 241 heldout_input_20261231_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "held31_formal_s07",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/held31_formal_s07",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/held31_formal_s07.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261007,
 "selection": "all",
 "spool": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/.part_held31_formal_s07",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/WINDOWS.jsonl",
 "windows_jsonl_sha256": "07f444f87d8cbf51133cb3c761e83c8fbe9c88837d10ea3ec71c8a68cf89b381",
 "windows_total": 4817,
 "workers": 2
}
END_FILE_4
echo 'f3e50ca7c0093a2390957d40c538a6cb35309f7b3bcd79e3a8fa9acc1de8e9f9  jobs/held31_gpu1/held31_formal_s07.json' | sha256sum -c --quiet
test ! -e release/held31_formal_s07.json
cat > release/held31_formal_s07.json <<'END_FILE_5'
{
 "job_core_sha256": "199ff10ca68a65e145299915e20978b0429d64b40c0766882f5a11b1b4f0b4fe",
 "release_doc_sha256": "e4860aacc2afe3ae92636f0dd6a1f81c21cd0f4701e8d78e36a305c6146b288d",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261007
}
END_FILE_5
echo '2cfc90366afc6bb6904bc0cbf2058020b965ba909490cf8bf5597596e68fd42f  release/held31_formal_s07.json' | sha256sum -c --quiet
test ! -e jobs/held31_gpu1/held31_formal_s08.json
cat > jobs/held31_gpu1/held31_formal_s08.json <<'END_FILE_6'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/held31_formal_s08",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU1.json",
 "formal_config_sha256": "602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_inputs_split_r2.py e80b51ee, 241 heldout_input_20261231_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_08_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "held31_formal_s08",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/held31_formal_s08",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/held31_formal_s08.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
 "selection": "all",
 "spool": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/.part_held31_formal_s08",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/WINDOWS.jsonl",
 "windows_jsonl_sha256": "07f444f87d8cbf51133cb3c761e83c8fbe9c88837d10ea3ec71c8a68cf89b381",
 "windows_total": 4817,
 "workers": 2
}
END_FILE_6
echo '858e86ad4d647620c416efa90de8a9f6599c204316e9c996d892b02f09310caf  jobs/held31_gpu1/held31_formal_s08.json' | sha256sum -c --quiet
test ! -e release/held31_formal_s08.json
cat > release/held31_formal_s08.json <<'END_FILE_7'
{
 "job_core_sha256": "aa65af2cbafc3815c3ce719be97a1345bd5b2c432940fe392b14ea426277f0e5",
 "release_doc_sha256": "e4860aacc2afe3ae92636f0dd6a1f81c21cd0f4701e8d78e36a305c6146b288d",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261008
}
END_FILE_7
echo 'ce4b84ae7b1dfd6d3c41277f29da84c5e11f9b7c3312f0217eba2cd81823370f  release/held31_formal_s08.json' | sha256sum -c --quiet
test ! -e jobs/held31_gpu1/held31_certificate_s06.json
cat > jobs/held31_gpu1/held31_certificate_s06.json <<'END_FILE_8'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/held31_certificate_s06",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_FORMAL_118_GPU1.json",
 "formal_config_sha256": "d0373c3cc703d9b4bb5bb94881fe95c037cbc3a283035169a791b483ef2745a0",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_inputs_split_r2.py e80b51ee, 241 heldout_input_20261231_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_06_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "held31_certificate_s06",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/held31_certificate_s06",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/held31_certificate_s06.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "second_card": {
  "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_FORMAL_118_GPU0_held31.json",
  "formal_config_sha256": "964a017f9737de8812fb816b3c836ef46120124d11ea55ab40c1ea4e5b84e45f",
  "gpu_uuid": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
  "workers": 8
 },
 "seed": 20261006,
 "selection": "all",
 "spool": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/.part_held31_certificate_s06",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/WINDOWS.jsonl",
 "windows_jsonl_sha256": "07f444f87d8cbf51133cb3c761e83c8fbe9c88837d10ea3ec71c8a68cf89b381",
 "windows_total": 4817,
 "workers": 8
}
END_FILE_8
echo '21552371083ca02f1c663832cde9a41aaec77f10fc9874881d3454ad24d02750  jobs/held31_gpu1/held31_certificate_s06.json' | sha256sum -c --quiet
test ! -e release/held31_certificate_s06.json
cat > release/held31_certificate_s06.json <<'END_FILE_9'
{
 "job_core_sha256": "a368366d4c44d1ad23e7024ca0a85049763ffea2b1e071fc357f59d2893938bd",
 "release_doc_sha256": "e4860aacc2afe3ae92636f0dd6a1f81c21cd0f4701e8d78e36a305c6146b288d",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261006
}
END_FILE_9
echo '6d110a01ce3e68d41e4fbc60b116ea2c5aa4aa4bc4679260e09e13e7fba4554c  release/held31_certificate_s06.json' | sha256sum -c --quiet
test ! -e jobs/held31_gpu1/held31_certificate_s07.json
cat > jobs/held31_gpu1/held31_certificate_s07.json <<'END_FILE_10'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/held31_certificate_s07",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_07_118_GPU1.json",
 "formal_config_sha256": "48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_inputs_split_r2.py e80b51ee, 241 heldout_input_20261231_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "held31_certificate_s07",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/held31_certificate_s07",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/held31_certificate_s07.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "second_card": {
  "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/K407_C01/EVAL_07_118_GPU0.json",
  "formal_config_sha256": "7a4d21b67dc07c44c8986a7dab251df167185327932cd348c73c97020cc01315",
  "gpu_uuid": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
  "workers": 8
 },
 "seed": 20261007,
 "selection": "all",
 "spool": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/.part_held31_certificate_s07",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/WINDOWS.jsonl",
 "windows_jsonl_sha256": "07f444f87d8cbf51133cb3c761e83c8fbe9c88837d10ea3ec71c8a68cf89b381",
 "windows_total": 4817,
 "workers": 8
}
END_FILE_10
echo 'db2590b46e52d029167cd1d7b7fbec16b8847632ba92065947282e9ef90a08dc  jobs/held31_gpu1/held31_certificate_s07.json' | sha256sum -c --quiet
test ! -e release/held31_certificate_s07.json
cat > release/held31_certificate_s07.json <<'END_FILE_11'
{
 "job_core_sha256": "03744be409aa1e5d5cd28770c76370e8b8d1c8ea55caf10550d5e810483421f5",
 "release_doc_sha256": "e4860aacc2afe3ae92636f0dd6a1f81c21cd0f4701e8d78e36a305c6146b288d",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261007
}
END_FILE_11
echo '9c2af650f7d7064a904fd54546ef9c7efad34c101da50785366afa8b77c32078  release/held31_certificate_s07.json' | sha256sum -c --quiet
test ! -e jobs/held31_gpu1/held31_certificate_s08.json
cat > jobs/held31_gpu1/held31_certificate_s08.json <<'END_FILE_12'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/held31_certificate_s08",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU1.json",
 "formal_config_sha256": "602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_inputs_split_r2.py e80b51ee, 241 heldout_input_20261231_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_08_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "held31_certificate_s08",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/held31_certificate_s08",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/held31_certificate_s08.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "second_card": {
  "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU0.json",
  "formal_config_sha256": "4b12168976da121d01302821cde1348c6124911af470a657e2f1e91ad5e7550d",
  "gpu_uuid": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
  "workers": 8
 },
 "seed": 20261008,
 "selection": "all",
 "spool": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_ledgers_4090_20261231_01/.part_held31_certificate_s08",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/heldout_input_20261231_01/WINDOWS.jsonl",
 "windows_jsonl_sha256": "07f444f87d8cbf51133cb3c761e83c8fbe9c88837d10ea3ec71c8a68cf89b381",
 "windows_total": 4817,
 "workers": 8
}
END_FILE_12
echo '44a52b1359ab94338c1b793572bf0e83cc30bd172f63dc2bab342535c2b24e51  jobs/held31_gpu1/held31_certificate_s08.json' | sha256sum -c --quiet
test ! -e release/held31_certificate_s08.json
cat > release/held31_certificate_s08.json <<'END_FILE_13'
{
 "job_core_sha256": "5e9319a4649766913570cf35460c8b7370ceadba7b32ce324ab8353c61d4637e",
 "release_doc_sha256": "e4860aacc2afe3ae92636f0dd6a1f81c21cd0f4701e8d78e36a305c6146b288d",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261008
}
END_FILE_13
echo 'd061fcc376ce82db771628dd90e1dd5b7c447122b842dd41bce4a611b5cf9f30  release/held31_certificate_s08.json' | sha256sum -c --quiet
test ! -e jobs/held31_gpu1/ORDER.txt
cat > jobs/held31_gpu1/ORDER.txt <<'END_FILE_14'
held31_formal_s06 5cb0b7ed2578bdf5ae1479cf58f94e65a04a5c016e594c3761c518ddb8271f65 d20dbb102e5b699650dcc45c62590b79add2d86f3e5378057ec855217be8c4b7 13568 0
held31_formal_s07 f3e50ca7c0093a2390957d40c538a6cb35309f7b3bcd79e3a8fa9acc1de8e9f9 199ff10ca68a65e145299915e20978b0429d64b40c0766882f5a11b1b4f0b4fe 13568 0
held31_formal_s08 858e86ad4d647620c416efa90de8a9f6599c204316e9c996d892b02f09310caf aa65af2cbafc3815c3ce719be97a1345bd5b2c432940fe392b14ea426277f0e5 13568 0
held31_certificate_s06 21552371083ca02f1c663832cde9a41aaec77f10fc9874881d3454ad24d02750 a368366d4c44d1ad23e7024ca0a85049763ffea2b1e071fc357f59d2893938bd 8192 8192
held31_certificate_s07 db2590b46e52d029167cd1d7b7fbec16b8847632ba92065947282e9ef90a08dc 03744be409aa1e5d5cd28770c76370e8b8d1c8ea55caf10550d5e810483421f5 8192 8192
held31_certificate_s08 44a52b1359ab94338c1b793572bf0e83cc30bd172f63dc2bab342535c2b24e51 5e9319a4649766913570cf35460c8b7370ceadba7b32ce324ab8353c61d4637e 8192 8192
END_FILE_14
echo '59d7e67d12203c4492805455debecfa01f209793ba3bf9d16d33735cd2ced534  jobs/held31_gpu1/ORDER.txt' | sha256sum -c --quiet
tmux new-session -d -s mtr_held31_gpu1 -c "$P" "umask 077; bash tools/chain_prod_held31.sh held31_gpu1 GPU-911e7491-9515-5b40-860a-2a3e24c60be8 > log/held31_gpu1/chain.log 2>&1 < /dev/null"
echo SUBMITTED_mtr_held31_gpu1
tmux list-panes -t mtr_held31_gpu1 -F "SESSION_PID #{pane_pid}"
sleep 5
tail -n 3 log/held31_gpu1/chain.log
sleep 85
date -Is
tail -n 3 log/held31_gpu1/chain.log
J=held31_formal_s06
tail -n 3 "log/held31_gpu1/$J.out" | cut -c1-190
for f in "$P/ctl/$J"/rows_*.jsonl; do if [ -f "$f" ]; then wc -l "$f"; fi; done
tmux list-panes -t mtr_held31_gpu1 -F "SESSION_PID #{pane_pid}"
