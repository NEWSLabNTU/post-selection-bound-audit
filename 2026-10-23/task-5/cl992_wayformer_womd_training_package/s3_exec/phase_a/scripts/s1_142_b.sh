nvidia-smi -L
# CL992-S3 phase A step 1 (b), 142, read-only: entry location, bound UniTraj sources, exception and counting lines,
# OneCycleLR / termination derivation, writer modules present on 142.  Only /tmp3/thsxw_wf/formal_v3_2 and /home/thsxw/cl464.
NAMEFILT='truth|sealed|confirmation|judgement|_s$|_s/|[0-9]s'
F=/tmp3/thsxw_wf/formal_v3_2
U=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
echo "=== date"; date -Iseconds
for d in control frozen logs refs tools; do echo "=== formal_v3_2/$d"; ls -la $F/$d | grep -v -i -E "$NAMEFILT"; done
echo "=== GATES_PASSED.json"; cat $F/GATES_PASSED.json; echo
echo "=== daemon_state.json"; cat $F/daemon_state.json; echo
echo "=== application_formal-s20261008-v1.json"; sha256sum $F/configs/application_formal-s20261008-v1.json; cat $F/configs/application_formal-s20261008-v1.json; echo
echo "=== find writer/entry modules by name (no venv)"
find $F /home/thsxw/cl464 -maxdepth 6 \( -path /home/thsxw/cl464/venv310 -o -type d \( -iname '*truth*' -o -iname '*sealed*' -o -iname '*confirmation*' -o -iname '*judgement*' -o -name '*_s' -o -name '*[0-9]s*' -o -name '*真值*' -o -name '*封存*' \) \) -prune -o -type f \( -name train_entry.py -o -name 'entry_*.py' -o -name run_dynamic_autobot_sample.py -o -name wf_native.py -o -name 'run_full_*h5.py' -o -name corrected_target_gate.py \) -print 2>&1 | grep -v -i -E "$NAMEFILT"
echo "=== bound UniTraj sources sha256 (unitraj_root of the baseline config)"
cd $U && sha256sum unitraj/configs/config.yaml unitraj/configs/method/wayformer.yaml unitraj/datasets/__init__.py unitraj/datasets/base_dataset.py unitraj/datasets/common_utils.py unitraj/datasets/types.py unitraj/datasets/wayformer_dataset.py unitraj/models/__init__.py unitraj/models/base_model/__init__.py unitraj/models/base_model/base_model.py unitraj/models/wayformer/__init__.py unitraj/models/wayformer/wayformer.py unitraj/models/wayformer/wayformer_utils.py unitraj/train.py unitraj/utils/__init__.py unitraj/utils/utils.py unitraj/utils/visualization.py unitraj/datasets/autobot_dataset.py 2>&1
echo "=== unitraj/datasets listing"; ls -la $U/unitraj/datasets | grep -v -i -E "$NAMEFILT"
echo "=== common_utils.py 185-200"; sed -n '185,200p' $U/unitraj/datasets/common_utils.py | cat -A | cut -c1-200
echo "=== common_utils.py 335-352"; sed -n '335,352p' $U/unitraj/datasets/common_utils.py | cat -A | cut -c1-200
echo "=== base_dataset.py 95-140"; sed -n '95,140p' $U/unitraj/datasets/base_dataset.py
echo "=== base_dataset.py 300-345"; sed -n '300,345p' $U/unitraj/datasets/base_dataset.py
echo "=== base_dataset.py grep def"; grep -n "def \|h5py.File\|_sample\|batch_id\|file_list" $U/unitraj/datasets/base_dataset.py | head -80
echo "=== wayformer_dataset.py"; cat $U/unitraj/datasets/wayformer_dataset.py
echo "=== wayformer.yaml"; cat $U/unitraj/configs/method/wayformer.yaml
echo "=== config.yaml"; cat $U/unitraj/configs/config.yaml
echo "=== OneCycleLR / steps / epochs in unitraj (named tree)"
grep -rn -E "OneCycleLR|total_steps|estimated_stepping_batches|max_steps|max_epochs|train_epoch|epochs" $U/unitraj --include=*.py --include=*.yaml | grep -v -i -E "$NAMEFILT" | head -60
echo "=== venv packages"; ls /home/thsxw/cl464/venv310/lib/python3.10/site-packages | grep -i -E '^h5py|^numpy-|^torch-|^omegaconf|^pytorch_lightning-|^lightning'
echo "=== date end"; date -Iseconds
