nvidia-smi -L >/dev/null
U=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj
sha256sum $U/datasets/base_dataset.py
sed -n '28,110p;495,512p' $U/datasets/base_dataset.py
echo "== who builds a dataset in the files the forwards read"; grep -rnE "build_dataset|Dataset\(" $U --include=*.py | cut -c1-200 | head -30
echo "== entry"; grep -nE "build_dataset|Dataset\(|DataLoader" /home/thsxw/wf_train/entry/*.py | cut -c1-200 | head -20
echo "== how the forward builds the model"; grep -nE "import|build_model|load_from|torch.load" /tmp3/thsxw_wf/wf1206/code/forward142.py | head -40
