# CL534 section 3 and note 02 A.3: every external command behaviour that the package relies on, as it is on the target.
# Read-only: no file is written, no signal.  Each line "FACT name [value]".  The same file also runs in the local rehearsal world.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
W=/home/thsxw/wf_train
T=/tmp3/thsxw_wf
PY=/home/thsxw/cl464/venv310/bin/python
fact() { local n=$1; shift; echo "FACT $n [$*]"; }
fact bash "${BASH_VERSION}"
for c in mv sha256sum stat ls mktemp readlink df grep sed setsid pgrep; do
  fact "v_$c" "$($c --version 2>&1 | head -n 1)"
done
fact v_awk "$(awk -W version 2>&1 < /dev/null | head -n 1)"
fact v_python "$(/usr/bin/python3 --version 2>&1)"
fact os "$(sed -n 's/^PRETTY_NAME=//p' /etc/os-release 2>/dev/null)"
fact mv_n "$(mv --help | grep -c -- '-n, --no-clobber')"
fact mv_T "$(mv --help | grep -c -- '-T, --no-target-directory')"

d=$(pgrep -u thsxw -f '[f]ormal_daemon[^ ]*[.]py')
fact daemon_pid "$d"
fact cmdline "$(tr '\0' ' ' < "/proc/$d/cmdline")"
fact cmdline_equals "$([ "$(tr '\0' ' ' < "/proc/$d/cmdline")" = "$PY -B tools/formal_daemon_v3_1.py " ] && echo yes || echo no)"
fact cwd_equals "$([ "$(readlink "/proc/$d/cwd")" = "$(readlink -f $W)" ] && echo yes || echo no)"
fact fd1_equals "$([ "$(readlink "/proc/$d/fd/1")" = "$(readlink -f $T/formal_logs/formal_daemon_v3_1.log)" ] && echo yes || echo no)"
fact owner "$(stat -c %U "/proc/$d")"
fact state_letter "$(awk '{print $3}' "/proc/$d/stat")"
fact parent "$(awk '{print $4}' "/proc/$d/stat")"
fact start_ticks_digits "$(awk '{print $22}' "/proc/$d/stat" | grep -cE '^[0-9]+$')"
kids=$(pgrep -P "$d"); rc=$?
fact pgrep_P_no_child "out=$kids rc=$rc"
r=$(pgrep -u thsxw -f '[r]epack_daemon[.]sh' | head -n 1)
kids=$(pgrep -P "$r"); rc=$?
fact pgrep_P_child "some=$([ -n "$kids" ] && echo yes || echo no) rc=$rc"
none=$(pgrep -u thsxw -fc '[n]o_such_process_cl536[.]py'); rc=$?
fact pgrep_c_none "out=$none rc=$rc"
fact self_not_counted "$(pgrep -u thsxw -fc '[f]ormal_daemon[^ ]*[.]py')"
ign=$(awk '/^SigIgn:/{print $2}' "/proc/$d/status"); cgt=$(awk '/^SigCgt:/{print $2}' "/proc/$d/status")
fact sig_masks "$ign $cgt"
fact term_default "$(( ((16#$ign | 16#$cgt) >> 14) & 1 ))"

a=$W/GATES_PASSED.json
h=$(sha256sum < "$a" | cut -c1-64)
echo "$h  $a" | sha256sum --quiet --strict -c > /dev/null 2>&1; fact sha_c_good "rc=$?"
echo "0000000000000000000000000000000000000000000000000000000000000000  $a" | sha256sum --quiet --strict -c > /dev/null 2>&1; fact sha_c_bad "rc=$?"
echo "$h  $W/no_such_file_cl536" | sha256sum --quiet --strict -c > /dev/null 2>&1; fact sha_c_absent "rc=$?"
echo "x" | grep -qE 'A\(lzf sums\)=True|launched'; fact grep_nomatch "rc=$?"
grep -qE 'x' "$W/no_such_file_cl536" 2> /dev/null; fact grep_absent "rc=$?"
fact stat_owner_mode "$(stat -c '%U %a' "$T")"
fact same_device "$([ "$(stat -c %d "$T")" = "$(stat -c %d /tmp3)" ] && echo yes || echo no)"
fact df_digits "$(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ' | grep -cE '^[0-9]+$')"
fact ls_A "$(LC_ALL=C ls -A "$W/configs" | grep -E '^(approved_env|gate2b)' | tr '\n' ' ')"
fact ls_dirs "$(cd "$T/repack/lzf" && LC_ALL=C ls -d train-s02-batch-*/ | sed 's#/$##' | head -n 1)"
fact sed_batch "$(echo train-s02-batch-0011-wayformer-full-a3 | sed -nE 's/^train-s02-batch-([0-9]{4})-wayformer-full(-a[0-9]+)?$/\1/p')"
fact brace_zero "$(printf '%04d ' {1..20})"
fact unhex "$(echo 6f6b | /usr/bin/python3 -I -c 'import sys; sys.stdout.buffer.write(bytes.fromhex(sys.stdin.read()))')"
fact noclobber_devnull "$( (set -C; echo x > /dev/null) && echo ok || echo refused)"
fact umask "$(umask)"
fact tmp3_fstab "$(findmnt -s -n /tmp3 2>/dev/null | tr -s ' ')"
fact tmp3_mount "$(findmnt -n /tmp3 2>/dev/null | tr -s ' ')"
echo END_FACTS
