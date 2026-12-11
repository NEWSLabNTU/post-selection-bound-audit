nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds
P=/mnt/disk1/thsxw/unitraj_av2_v1
echo "=== H5 stat (size mtime name), 20 roots"
cd $P/data/h5_trainorder && stat -c '%s %Y %n' */0.h5
echo "=== env/source SHAs as the seed-2 payload binds them, on 243 paths"
E=$(cat <<'SUMS'
548300ef35a4c4cfde13441afe22592a90caf89bee6030595bc299d267916835  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/__init__.py
ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524  /mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py
ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524  /mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py
9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228  /mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py
9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228  /mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py
df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.yaml
d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml
86a1330a188f0fd6b2e5dcbd22cf89f5ce51de77e8cbdcdeda20bed3f0079b97  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__editable__.metadrive_simulator-0.4.3.pth
95ac7af33b6c43de554f70b98cc78a02294eb8fdc58b6ddd542243b02e4cd138  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__editable__.scenarionet-0.0.1.pth
28d86507e791da835cf8b9dd21fe98b579b77b3ca27e3ad27bae6239bc94f769  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/_cuda_bindings_redirector.pth
2638ce9e2500e572a5e0de7faed6661eb569d1b696fcba07b0dd223da5f5d224  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/distutils-precedence.pth
d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml
df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.yaml
0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__init__.py
620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/autobot_dataset.py
c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py
f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py
ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/types.py
b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/__init__.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/__init__.py
ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/autobot.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/__init__.py
86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/base_model.py
0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/train.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/__init__.py
a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/utils.py
55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80  /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/visualization.py
20029e057d725d42c0daf57ac16d7ac9c24c8a39f08cdeaa1f28a30817a6452d  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/connector.py
40c114cad1c1c829f51d4fff9626fb7777875bfc671dd64d1c17681acab9f45c  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/plugins/io/torch_io.py
80c1b205dbdf888fa3ca6fd45dbb82f096165f91007efed8d2430651aa6897a6  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/plugins/precision/precision.py
7cb74d78e5ea1ae3753ce7d78f88a833d743dc67c5230f93a5c91753905ffcb9  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/utilities/data.py
0e89e77a8f6a0e1718c84c417bfed22bb8932eb26d89165dd3bf9badb03dee00  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/utilities/seed.py
1762212dfbbe68b67e8d0edc698441c31133d0eae7489518002c4a57416a6798  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/callbacks/model_checkpoint.py
9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/plugins/precision/precision.py
c5448852fb1f7db40b100f295cf55d7b9dbc4f2cfb445d1629f4d44a4be57c48  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/strategies/single_device.py
15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/strategies/strategy.py
ec39fac7ea9597a638d982123cdb442494866728b227ea91b70ce304712c702e  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/connectors/accelerator_connector.py
e4f2e44de24ebd017a9ead8dd9c0ca33799d31ae7f8a6d4fb3359cbea888afeb  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/connectors/callback_connector.py
db5f27d87dca3a8db777dfb2ecfb4bce2e763128d6c53663a0916e92b6b76a80  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/connectors/checkpoint_connector.py
9da7c23ff296f47ffcce86698788414d3ed7176460beec1a802d38294af5ad39  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/utilities/data.py
7e5c8482c91b88e355a8bdf1d4b1930e8d961fb99f00c2179946b164a03652b6  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/optim/adam.py
e5618b99182cb3fcbf6155e5b6f00fd471a0933272db098c375bdb90a64b2084  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/optim/lr_scheduler.py
ce5bc5ca6a8faa2b5aee2c72ff1f1d4b02c2a2d82e96886de74ae9fc436a7f67  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/serialization.py
95866f953c4d71f5b9cac5d6dafbea641c14de760cca69a2ddde39ff768d73b2  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/utils/data/distributed.py
817f818a4897f0c12569aa88edb951c3d9912cc20b4a47d62bff3b70cadf1ac5  /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/utils/data/sampler.py
SUMS
)
echo "$E" | sha256sum -c - 2>&1 | grep -v ': OK$'; echo "env_check: $(echo "$E" | sha256sum -c - 2>/dev/null | grep -c ': OK$') OK of $(wc -l < /dev/shm/cl417_env_expected.$$)"
ls -ld $P/repos/MetaDrive $P/repos/ScenarioNet
echo "=== formal frozen manifest + addendum on 243"
sha256sum $P/code/task_CL107_formal_v3/frozen/* 
echo "=== arm inputs as built"
for a in mx my; do echo "-- $a"; ls -la /mnt/disk1/thsxw/cl417_exposure/$a/inputs/data/h5_trainorder/train-s02-batch-0001-autobot-full; (cd /mnt/disk1/thsxw/cl417_exposure/$a/inputs/data/h5_trainorder && sha256sum */file_list.pkl | sha256sum); sha256sum /mnt/disk1/thsxw/cl417_exposure/$a/inputs/frozen/frozen_h_manifest.jsonl; find /mnt/disk1/thsxw/cl417_exposure/$a/inputs -type l | wc -l; done
