O=/home/thsxw/cl436_womd_reader/harness_16
cat $O/base/run/run/STATUS.json 2>/dev/null | tr -d '\n '; echo
cat $O/base/run/run/STOP.json 2>/dev/null; echo
ls $O/base/run/joint 2>/dev/null | tr '\n' ' '; echo
for d in $O/refusal_entry $O/tamper_*; do echo "$(basename $d): $(cat $d/run/STOP.json 2>/dev/null | tr -d '\n ')"; done
