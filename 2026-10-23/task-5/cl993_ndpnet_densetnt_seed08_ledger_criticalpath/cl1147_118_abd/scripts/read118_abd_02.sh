nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147 step 1 on 118, read only, second part: processor count and affinity, locale, the 12-11 feature folder, sort order of
# the dependency listing. Writes nothing.
echo "NOW $(date -Is) NPROC $(nproc) ALL $(nproc --all) ENV_OMP ${OMP_NUM_THREADS:-unset} LANG ${LANG:-unset} LC_ALL ${LC_ALL:-unset}"
echo "AFFINITY shell $(taskset -pc $$) ; tmux server $(taskset -pc "$(pgrep -o -u "$(id -u)" -x 'tmux: server')" 2>&1)"
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do taskset -pc "$p"; tr '\0' '\n' < "/proc/$p/environ" | grep -E '^(LANG|LC_ALL|OMP_|CUDA_VISIBLE|N0_)' | tr '\n' ' '; echo; done
tmux list-panes -a -F '#{session_name} #{pane_pid} #{pane_current_command}'; pgrep -u "$(id -u)" -a tmux | cut -c1-200
O=/home/thsxw/ndp_hours118_20261211
ls -laR "$O/smoke" | head -30
cd "$O/sources/deps" || exit 1
for l in C en_US.UTF-8 C.UTF-8; do echo "DEPS $l $(find . -type f -print0 | LC_ALL=$l sort -z | xargs -0 sha256sum | sha256sum | cut -c1-64)"; done
find . -name '*.pyc' | wc -l; ls | head -60 | tr '\n' ' '; echo
ls -la /home/thsxw/dense_x118_20261211/run | cut -c1-160; nice -n 10 sha256sum /home/thsxw/dense_x118_20261211/run/N1_0.sqlite
df -B1 --output=target,avail /home/thsxw; uptime; echo "END $(date -Is)"
