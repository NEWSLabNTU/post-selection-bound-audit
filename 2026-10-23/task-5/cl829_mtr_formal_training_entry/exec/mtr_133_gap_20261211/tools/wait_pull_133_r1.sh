# Read-only, one connection: waits on 133 until the pull job's log matches $1 (or a failure), at most $2 x 10 s.
L=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/pull.log; P=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments
for i in $(seq 1 "$2"); do grep -qE "$1|PULL_FAILED|PULL_GAVE_UP|PULL_CHECK_BAD" "$L" && break; sleep 10; done
date -Iseconds; cut -c1-250 "$L"; ls "$P"; du -sb "$P"/*.copying 2>/dev/null; date -Iseconds
