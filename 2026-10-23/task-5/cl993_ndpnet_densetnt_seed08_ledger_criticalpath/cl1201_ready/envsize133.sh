cd /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203 || exit 1
date -Is
P=venv/lib/python3.10/site-packages
find runtime -type f \( -name 'torch*.whl' -o -name 'triton*.whl' -o -name 'nvidia*.whl' -o -name 'numpy*.whl' \) -printf '%s %p\n' | sort -rn | head -40
du -sb "$P"/{torch,torch_cluster,torch_scatter,torchvision,nvidia,triton,numpy,torch_geometric,pytorch_lightning} sources/ndpnet sources/shared entry
ls -d "$P"/{torch*,triton*,nvidia*,numpy*}.dist-info
grep '^Requires-Dist: ' "$P"/torch-*.dist-info/METADATA | head -32
date -Is
