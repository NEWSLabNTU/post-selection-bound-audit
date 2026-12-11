# CL447 supplement 13 step 1.2: read-only, names only
nvidia-smi -L
date -Iseconds
set -f
X='( -iname *confirm* -o -iname *seal* -o -iname *truth* -o -iname *womd* -o -iname *waymo* -o -name env -o -name .git )'
timeout 30 find /mnt/wd/thsxw/unitraj_av2_v1/data -maxdepth 3 $X -prune -o -iname '*wayformer*' -print; echo "data rc=$?"
timeout 20 find /mnt/wd/thsxw -maxdepth 2 $X -prune -o -iname '*wayformer*' -print; echo "wd rc=$?"
