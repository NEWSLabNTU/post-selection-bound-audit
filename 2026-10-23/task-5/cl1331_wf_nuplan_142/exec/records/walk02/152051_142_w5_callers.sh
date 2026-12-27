nvidia-smi -L >/dev/null
date '+%F %T'; R=/tmp3/thsxw_wf/wf1206; U=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj
echo "== mount"; findmnt -no TARGET,OPTIONS /tmp3; findmnt -no TARGET,OPTIONS -T /home/thsxw
echo "== base_dataset who holds the two h5py.File lines"; awk '/^ *(class|def) /{d=$0} NR==118||NR==500{print NR": "$0"   IN "d}' $U/datasets/base_dataset.py
grep -n "_get_file\|get_file(\|process_data_chunk\|def __init__\|def load_data\|def __getitem__" $U/datasets/base_dataset.py
echo "== pcam lines"; grep -rn "pcam\|PCAM" $R/code | head
echo "== bound code: anything about datasets, loaders, h5"; grep -rnE "dataset|Dataset|DataLoader|h5py|hdf5|\.h5|build_dataset" $R/code --include=*.py | cut -c1-200
echo "== same code in both roots"; (cd $R/code && find . -type f | sort | xargs sha256sum | sha256sum); (cd /tmp3/thsxw_wf/wf1206_walk_02/code && find . -type f | sort | xargs sha256sum | sha256sum)
echo "== formal root named inside the bound model list"; grep -o '"/tmp3/thsxw_wf/wf1206/[^"]*"' $R/code/models.review.json | sort -u; grep -o '"/tmp3/thsxw_wf/wf1206/[^"]*"' /tmp3/thsxw_wf/wf1206_walk_02/code/models.review.json | sort -u
echo "== h5 files under the two named read folders"
timeout 45 find /tmp3/thsxw_wf/cl788 /tmp3/thsxw_wf/train -maxdepth 6 \( -name '*.h5' -o -name '*.hdf5' \) -printf '%A+ %T+ %s %p\n' 2>/dev/null | sort -r > /tmp3/thsxw_wf/wf1206_walk_02/h5_atime.txt; echo "find exit $?"; wc -l < /tmp3/thsxw_wf/wf1206_walk_02/h5_atime.txt; head -5 /tmp3/thsxw_wf/wf1206_walk_02/h5_atime.txt
echo DONE
