set -euo pipefail
nvidia-smi -L
date -Ins
root=/home/thsxw/cl722_supp04_20261129/src/unitraj
printf '%s  %s\n' c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 "$root/datasets/base_dataset.py" \
    9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b "$root/models/mtr/MTR.py" | sha256sum -c -
printf 'SUPP06_DATASET_METHODS\n'
rg -n 'def preprocess|def process\(|def postprocess|def collate_fn|only_train_on_ego|tracks_to_predict|center_gt_trajs|obj_trajs_future|return output_dict' "$root/datasets/base_dataset.py"
printf 'SUPP06_MTR_MODEL_INPUTS\n'
rg -n --glob '*.py' 'input_dict\[|self.training|def forward\(' "$root/models/mtr" -m 25
date -Ins
