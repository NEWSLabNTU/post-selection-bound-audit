# CL436 supplement 12, read-only: progress of the formal-scale stand-in generation. This task's own directory only.
C=/home/thsxw/cl436_womd_reader/t11/cohorts/formal
S=/home/thsxw/cl436_womd_reader/t11/cohorts/smoke
date -Ins
for root in $S $C; do
  echo "== $root"
  find $root -type f -printf '%T@ %s %h\n' | awk '
    { d=$3; sub(root"/?","",d); split(d,p,"/"); k=p[1]"/"p[2]"/"p[3]; n[k]++; b[k]+=$2; if($1>t[k])t[k]=$1; if(!(k in f)||$1<f[k])f[k]=$1 }
    END { for (k in n) printf "%-52s files %8d bytes %13.0f first %s last %s\n", k, n[k], b[k], strftime("%H:%M:%S", f[k]), strftime("%H:%M:%S", t[k]) }' root="$root" | LC_ALL=C sort -k7
done
echo "== end"
