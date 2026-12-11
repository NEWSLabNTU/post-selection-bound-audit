set -u
# CL992-S3 after P10: read-only collection on 142 of the inputs of the root record and the pre-training binding table
# (registration v1.0 section 1 item 7, section 3 items 2-3; schedule row F3): the three nuPlan baseline configs, the
# bound UniTraj files (the bound_source_sha256 list of the configs, both YAMLs among them), the training entry, the
# cache writer and repack code as deployed in womd_v1/code, the ordered lzf root list of P10, each lzf root's
# DONE_LZF.json and file sizes, and the per-root data fields of the s20261008 config (train_roots values counted by
# grep, frozen_root_record and frozen_h_manifest bindings printed; the files they point to are not opened).
# Writes nothing.  No here-documents.  Nothing goes to the null device.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1
C=$W/code
U=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
E=/home/thsxw/wf_train/entry
CD=/tmp3/thsxw_wf/formal_v3_2/configs
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
echo "== configs"
for s in 20261006 20261007 20261008; do sha256sum "$CD/formal-s$s-v1.json"; done
echo "== unitraj bound files"
for f in unitraj/configs/config.yaml unitraj/configs/method/wayformer.yaml unitraj/datasets/__init__.py unitraj/datasets/base_dataset.py unitraj/datasets/common_utils.py unitraj/datasets/types.py unitraj/datasets/wayformer_dataset.py unitraj/models/__init__.py unitraj/models/base_model/__init__.py unitraj/models/base_model/base_model.py unitraj/models/wayformer/__init__.py unitraj/models/wayformer/wayformer.py unitraj/models/wayformer/wayformer_utils.py unitraj/train.py unitraj/utils/__init__.py unitraj/utils/utils.py unitraj/utils/visualization.py; do
  [ -f "$U/$f" ] && sha256sum "$U/$f" || echo "ABSENT $U/$f"
done
echo "== entry"; ( cd "$E" && sha256sum *.py )
echo "== womd_v1 code"; ( cd "$C" && sha256sum *.py *.sh *.json *.txt )
echo "== womd_v1 code/E"; [ -d "$C/E" ] && ( cd "$C/E" && sha256sum * ) || echo "ABSENT $C/E"
echo "== lzf root list"; sha256sum "$W/logs/p10/lzf_roots.txt"; wc -l < "$W/logs/p10/lzf_roots.txt"
echo "== per-root DONE_LZF.json and sizes"
for r in $(cat "$W/logs/p10/lzf_roots.txt"); do
  echo "ROOT $r h5_bytes=$(stat -c %s "$r/0.h5") fl_bytes=$(stat -c %s "$r/file_list.pkl") done_lzf_sha256=$(sha256sum "$r/DONE_LZF.json" | cut -c1-64) done_lzf=$(tr -d '\n' < "$r/DONE_LZF.json")"
done
echo "== s20261008 config data fields (grep)"
F=$CD/formal-s20261008-v1.json
echo "max_data_num values: $(grep -o '"max_data_num": *[0-9]*' "$F" | sort | uniq -c | tr '\n' ';')"
echo "starting_frame values: $(grep -o '"starting_frame": *[0-9]*' "$F" | sort | uniq -c | tr '\n' ';')"
echo "root_id count: $(grep -o '"root_id": *"[^"]*"' "$F" | wc -l)"
grep -o '"frozen_root_record": *{[^}]*}' "$F" | head -n 3
grep -o '"frozen_h_manifest": *{[^}]*}' "$F" | head -n 3
echo "== receipts kept"
for f in $W/receipts/step8/p9_per_root.txt $W/receipts/step8/P13.txt $W/logs/p10/p10_receipt.json $W/logs/p10_child/P10_check.txt; do sha256sum "$f"; done
echo "CLOCK_END $(date '+%F %T %z')"
