R=/home/thsxw/cl436_womd_reader; D=$R/dev_09
echo "== my harness processes (dev_09 only)"
pgrep -u thsxw -f "$D/harness.sh|standin.harness --root $R/harness_09|womdr.entry.*harness_09" -a | cut -c1-200
for p in $(pgrep -u thsxw -f "$D/harness.sh"); do pkill -TERM -s $(ps -o sid= -p $p | tr -d ' ') -u thsxw 2>/dev/null; done
sleep 3
echo "== after"; pgrep -u thsxw -f "harness_09" -a | cut -c1-200; echo "(end)"
ls $R/harness_09* -d
