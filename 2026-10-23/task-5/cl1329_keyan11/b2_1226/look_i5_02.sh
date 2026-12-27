# Item 5, design page r4 section 9 step 1 read-only check (research 11, 2026-12-26), second look.  For NDPNet T1,
# DenseTNT T1 and Wayformer it prints the configuration keys (key and value strings only) whose names mention truth,
# label, ground truth, future, annotation, access, log, registration, contract or ledger, from the run's own
# configuration and release files; and the release-document lines (Chinese and English) that name the truth source,
# the access log, the contract or registration and the per-seed read count.  The files those values name are not
# opened.  No journal/, reader-journal/, restricted/ content, truth, stream or access-log file is opened.
# Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
D=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
W=/home/thsxw/WF-MAIN-CL1313-a01
E=/home/thsxw/WF-O-CL1307-a01.entry
K='"[A-Za-z0-9_]*([Tt]ruth|[Ll]abel|gt|GT|future|annotation|access|ACCESS|_log|LOG|registration|REGISTRATION|contract|CONTRACT|ledger|LEDGER|converted)[A-Za-z0-9_]*" *: *("[^"]*"|\[[^]]{0,200}\]|\{[^}]{0,200}\})'
keys() { echo "== KEYS $1 $(stat -c %s $1 2>/dev/null) $(sha256sum $1 2>/dev/null | cut -c1-16)"; grep -o -E "$K" "$1" 2>/dev/null | sort -u | head -30 | sed 's|^|  |' | cut -c1-260; }
for f in $N/code/s5_source_pins.json $N/launch/session.json $D/session $D/facts $D/KIT24.json $D/prepared $D/go $E/F.json $E/FILES.json $W/WF-MAIN-CL1313-06-a01/transaction.json $W/WF-MAIN-CL1313-06-a01/intent.json $W/WF-MAIN-CL1313-06-a01/qualification.json; do keys $f; done
echo "== NDP RELEASE.md lines naming truth, access log, contract, reads"
grep -n -E "真值|访问记录|访问日志|ACCESS_LOG|合同|登记|每颗.{0,6}次|三次|读一次|label|truth" $N/launch/RELEASE.md 2>/dev/null | head -30 | cut -c1-260
echo "== DT names one level in code/ and incoming/"; ls $D/code 2>/dev/null | tr '\n' ' '; echo; ls $D/incoming 2>/dev/null | tr '\n' ' '; echo
echo "== DT .md or .txt documents at top level (names, sizes)"; ls -la $D/*.md $D/*.txt 2>/dev/null | awk '{print $5, $9}'
echo "== WF prelabel names one level"; ls $W/prelabel 2>/dev/null | tr '\n' ' '; echo
echo "== WF entry names one level"; ls -la $E | awk '{print $5, $9}' | tr '\n' ' '; echo
echo "DATE $(date '+%F %T %z')"
