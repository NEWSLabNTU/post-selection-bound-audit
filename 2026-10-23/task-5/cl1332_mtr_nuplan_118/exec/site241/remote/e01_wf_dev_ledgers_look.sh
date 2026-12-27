nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'
df -B1G --output=avail,target /home | tail -n 1
for s in 06 07 08; do
  d=/home/thsxw/cl812_s${s}_rehearsal_01/ledgers/formal
  if test -r $d/INDEX.json; then
    echo "s$s READABLE index_bytes=$(stat -c %s $d/INDEX.json) entries=$(ls $d | wc -l) owner=$(stat -c %U $d) real=$(readlink -f $d)"
    ls $d | head -n 6 | tr '\n' ' '; echo
  else
    echo "s$s NOT_READABLE $d"
  fi
done
echo END_E01
