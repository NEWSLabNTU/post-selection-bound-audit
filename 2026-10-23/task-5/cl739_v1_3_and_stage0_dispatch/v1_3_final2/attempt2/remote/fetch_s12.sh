nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
set -eu
cd /home/thsxw/cl131/planted_signal_cl739/s12_final2b
date -Iseconds
for f in logs/*; do
  echo "BEGIN $f $(sha256sum "$f" | cut -c1-64)"
  base64 -w0 "$f"
  echo
  echo END
done
