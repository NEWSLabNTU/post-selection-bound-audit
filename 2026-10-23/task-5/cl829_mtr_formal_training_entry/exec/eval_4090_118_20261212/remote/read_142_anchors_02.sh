nvidia-smi --query-gpu=index,uuid --format=csv,noheader
A=/tmp3/thsxw_mtr_formal/artifacts/nuplan_intention_points.pkl
ls -la "$A"
sha256sum "$A"
echo "== ANCHORS_B64_BEGIN"
base64 -w 76 "$A"
echo "== ANCHORS_B64_END"
grep -c '"kind": *"checkpoint_complete"' /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/RUN_LINEAGE.jsonl
sha256sum /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/RUN_LINEAGE.jsonl
echo READ_142_ANCHORS_DONE
