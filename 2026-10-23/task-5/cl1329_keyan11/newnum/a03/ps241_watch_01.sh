set -u
# read-only, research 11, 2026-12-21: is my a03 memory recorder (watch_01) still running on 241?
date '+%Y-%m-%dT%H:%M:%S%z'
pgrep -af 'k11_k6_a03/watch_01' || echo 'WATCH_PROCESS NONE'
ls -l --time-style=+%m-%d_%H:%M:%S /home/thsxw/k11_k6_a03/watch_01/peak.json
