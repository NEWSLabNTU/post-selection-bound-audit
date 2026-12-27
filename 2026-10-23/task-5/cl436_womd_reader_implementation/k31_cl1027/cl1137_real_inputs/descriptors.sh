nvidia-smi --query-gpu=index --format=csv,noheader
set -eu
for item in entry entry_s08; do
echo "$item"
base64 -w0 "/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/$item/scenario_descriptor_set.pb"
echo
done
