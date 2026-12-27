set -u
# CL1017-07 read-only: the step-1 log and result digest in the own 133 directory. No writes.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D" || exit 3
date -Iseconds
grep -vE 'UserWarning|IntTensor' zero_n2_01.log | grep -v '^ZERO_N2_WINDOW' | cut -c1-2500
echo "WINDOW_LINES $(grep -c '^ZERO_N2_WINDOW' zero_n2_01.log) PASS_TRUE $(grep '^ZERO_N2_WINDOW' zero_n2_01.log | grep -c '"pass": true')"
sha256sum zero_n2_01/ZERO_N2_RESULT.json zero_n2_01.log zero_run.sh 2>&1
echo CL1017_07_ZERO_READ_END
