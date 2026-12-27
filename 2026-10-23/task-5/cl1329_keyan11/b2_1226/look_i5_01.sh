# Item 5, design page r4 (4024e202...) section 9 step 1 read-only check (research 11, 2026-12-26), first look under the
# coordinator's order of 11:59.  For the four WOMD first-read roots on 241 it prints, compactly: run-record events with
# times and memory per seed; quoted absolute paths in configuration and release files that name truth, labels,
# annotation, converted data, ledgers, access logs, registrations or contracts (path strings only; those files are not
# opened); code-root and package digests named in run records.  It never opens journal/, reader-journal/, restricted/
# contents, custody folders, truth or stream files, and never opens an access log.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
D=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
A=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
W=/home/thsxw/WF-MAIN-CL1313-a01
P='(converted|truth|label|annotation|ledger|ACCESS|access_log|REGISTRATION|ADDENDUM|CONTRACT|contract|registration|governing)'
paths() { grep -o -E '"/[^"]*"' "$1" 2>/dev/null | grep -E "$P" | sort -u | head -40 | sed "s|^|  |" | cut -c1-220; }
echo "== NDP log event counts"
grep -o -E '"t": "[^"]*"' $N/admin/log.jsonl | sort | uniq -c | tr '\n' ' '; echo
echo "== NDP log events other than fit stage and fetch (t, seed, time, VmHWM)"
grep -v -E '"t": "(fit stage|fetch)"' $N/admin/log.jsonl | while read -r L; do
  echo "$L" | grep -o -E '"(t|seed|at_ns|VmHWM|peak_bytes|name|rc|reads|purpose|n)": ("[^"]*"|[0-9]+)' | tr '\n' ' ' | cut -c1-260; echo
done | head -70
echo "== NDP exit $(cat $N/admin/exit.json 2>/dev/null)"
echo "== NDP top and restricted names"; ls $N | tr '\n' ' '; echo; ls $N/restricted 2>/dev/null | tr '\n' ' '; echo
for f in $N/launch/RELEASE.md $N/launch/session.json $N/code/s5_source_pins.json; do echo "== NDP PATHS $f"; paths $f; done
echo "== NDP RELEASE lines naming reads, access log, contract"
grep -n -i -E "access log|ACCESS_LOG|at most|reads? per seed|three reads|contract|registration|每颗|三次" $N/launch/RELEASE.md 2>/dev/null | head -20 | cut -c1-240
echo "== DT top names"; ls $D | tr '\n' ' '; echo
for f in $D/session $D/facts $D/KIT24.json $D/T1.private $D/outer $D/returned $D/go $D/prepared; do echo "== DT PATHS $f"; paths $f; done
for f in $D/outer $D/returned $D/go $D/prepared $D/start $D/spawn $D/handoff; do echo "== DT SMALL $f $(cut -c1-500 $f 2>/dev/null)"; done
echo "== AB history events per seed"
for s in 20261006 20261007 20261008; do
  echo "-- $s"; grep -o -E '"(event|time|path_identity|result|reads|rc|purpose)": "[^"]*"' $A/history/$s.jsonl 2>/dev/null | paste -sd' ' | cut -c1-1400
done
for s in 20261006 20261007 20261008 joint; do echo "== AB capture $s $(cut -c1-560 $A/capture/$s.out 2>/dev/null)"; done
echo "== AB STATUS $(cut -c1-560 $A/run-root/run/STATUS.json 2>/dev/null)"
for f in $A/bindings/config.json $A/bindings/RELEASE.json $A/bindings/FORMAL_LAUNCH.json $A/bindings/USER_RELEASE_RULING.md; do echo "== AB PATHS $f"; paths $f; done
echo "== AB manifest $(sha256sum $A/bindings/CODE_MANIFEST.json | cut -c1-64) $(stat -c %s $A/bindings/CODE_MANIFEST.json)"
echo "== WF per seed exit, wait, start"
for s in 06 07 08; do
  R=$W/WF-MAIN-CL1313-$s-a01
  echo "-- $s exit $(cat $R/exit.json 2>/dev/null) wait $(cat $R/wait.json 2>/dev/null)"
  echo "   start $(cut -c1-360 $R/start.json 2>/dev/null)"
  echo "   commit keys $(grep -o -E '"[a-z_]+":' $R/commit.json 2>/dev/null | sort -u | tr '\n' ' ' | cut -c1-300)"
  grep -o -E '"(hwm_kib_at_commit|purpose|prior_source_accesses|at)": [^,}]*' $R/commit.json $R/prelog.json 2>/dev/null | tr '\n' ' ' | cut -c1-500; echo
  for f in $R/transaction.json $R/intent.json $R/commit.json; do echo "   PATHS $f"; paths $f; done
done
echo "== WF top names"; ls $W | tr '\n' ' '; echo; echo "internal $(cut -c1-480 $W/internal.json 2>/dev/null)"
echo "DATE $(date '+%F %T %z')"
