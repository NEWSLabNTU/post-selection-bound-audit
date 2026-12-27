set -eu
date -Is
cd /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
nice -n 19 find native_v1 entry sources/ndpnet sources/shared -type f \( -name '*.py' -o -name '*.pb' -o -name '*.pb.gz' -o -name '*.json*' \) -print0 | nice -n 19 xargs -0 sha256sum
sha256sum venv/bin/python
ls -d venv/lib/python*/site-packages/{numpy-*,torch_scatter*,pytorch_lightning*,lightning*,google/protobuf} 2>/dev/null || true
date -Is
