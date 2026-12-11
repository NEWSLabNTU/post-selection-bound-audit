#!/bin/bash
# After delivery: the checksum list, the top of the record, and whether the local read-only watcher still runs.
cd "$(dirname "$0")/.." || exit 1
echo "--- checksum list"
sha256sum -c records/SHA256SUMS_CL308_W2_SUPPLEMENT_03.txt
echo "list rc $?"
sha256sum records/MEMBER_ACCEPT_20261006.md records/SHA256SUMS_CL308_W2_SUPPLEMENT_03.txt
echo "--- local waits (process list)"
powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { \$_.CommandLine -match 's67_w2_wait|watch_w2' } | ForEach-Object { '{0} {1} {2}' -f \$_.ProcessId, \$_.CreationDate, \$_.CommandLine.Substring([Math]::Max(0, \$_.CommandLine.Length - 70)) }"
echo "--- record, up to the raw scan"
sed -n '1,/^原样输出/p' records/MEMBER_ACCEPT_20261006.md
