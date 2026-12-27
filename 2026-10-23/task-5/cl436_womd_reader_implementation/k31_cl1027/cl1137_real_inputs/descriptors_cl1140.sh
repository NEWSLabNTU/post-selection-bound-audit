set -eu
for item in entry entry_s08; do
f=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/$item/scenario_descriptor_set.pb
wc -c < "$f"
sha256sum "$f"
base64 -w0 "$f"
echo
done
