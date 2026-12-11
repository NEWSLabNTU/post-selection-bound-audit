df -B1 /home/thsxw/cl812_s06_rehearsal_01
find /home/thsxw/cl812_s06_rehearsal_01/ledgers -mindepth 2 -maxdepth 2 -name INDEX.json -exec sha256sum {} +
