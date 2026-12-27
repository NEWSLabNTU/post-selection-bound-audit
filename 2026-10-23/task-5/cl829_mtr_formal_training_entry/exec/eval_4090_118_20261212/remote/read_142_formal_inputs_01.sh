nvidia-smi --query-gpu=index,uuid --format=csv,noheader
C=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json
sha256sum "$C"
echo "== CONFIG_JSON_BEGIN"
cat "$C"; echo
echo "== CONFIG_JSON_END"
A=$(grep -o '/[^"]*\.pkl' "$C" | sort -u | head -1)
echo "ANCHORS_PATH $A"
ls -la "$A"
sha256sum "$A"
echo "== ANCHORS_B64_BEGIN"
base64 -w 76 "$A"
echo "== ANCHORS_B64_END"
echo READ_142_INPUTS_DONE
