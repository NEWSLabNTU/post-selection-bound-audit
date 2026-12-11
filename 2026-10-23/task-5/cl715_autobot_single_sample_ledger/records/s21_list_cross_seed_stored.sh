# CL715 s21 (read-only, writes nothing): locate the stored cross-seed readings needed by supplement 01 row K4 ("与已存的窗内秩相关
# 并列") and reading rule CL716 section 3 item 4 (within-window rank correlation; best-action migration). Lists the two cross-seed
# output dirs named in the supplement 01 plan and the stage report (section 15) to depth 3 with sizes, and the sha256 of their
# small result-like files. Prints no file contents.
date -Iseconds
B=/home/thsxw/cl131
for d in $B/cl168_cross_seed $B/cl183_seed1; do
  echo "==== $d"
  test -d $d || { echo "missing $d"; continue; }
  find $d -maxdepth 3 -printf '%y %s %TY-%Tm-%Td %p\n' | sort -k4 | head -300
done
echo "==== sha256 of json/csv/md/txt files to depth 3 (under 50 MB)"
find $B/cl168_cross_seed $B/cl183_seed1 -maxdepth 3 -type f \( -name '*.json' -o -name '*.csv' -o -name '*.md' -o -name '*.txt' \) \
  -size -50M 2>/dev/null | sort | xargs -r sha256sum
date -Iseconds
echo "=== end"
