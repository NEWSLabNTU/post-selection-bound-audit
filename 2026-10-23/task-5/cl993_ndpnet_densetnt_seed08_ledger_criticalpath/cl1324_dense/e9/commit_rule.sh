set -eu
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
date -Is
cat /proc/sys/vm/overcommit_memory
grep '^Cpus_allowed_list:' /proc/self/status
date -Is
