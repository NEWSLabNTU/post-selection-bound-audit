set -eu
cd /home/thsxw/cl1282_mtr06_gpu0
cat EXIT.txt
sha256sum run.log
grep -E '^(START|CELL|FINISHED|TIMED|READY|LAYOUT)' run.log
