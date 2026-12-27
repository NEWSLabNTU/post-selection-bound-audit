# Read-only follow-up to t1_cgroup_look_01.sh (f5a17295...; research 11, 2026-12-24, 统筹 item 3).  01 read the
# systemd-oomd journal with -q, which also hides the warning a normal user gets when the system journal cannot be read,
# so its "0 lines" did not show whether the journal was readable.  02 prints: this account's groups; the first lines of
# that journal without -q; the kinds of the cgroups systemd-oomd watches for memory pressure (digits masked, no names);
# the scope's own cgroup type file.  Changes nothing, signals nothing.
set -u
say() { echo "$(date '+%F %T') $*"; }
say "CG2 start"
say "GROUPS $(id -nG)"
say "OOMD_JOURNAL_HEAD"
journalctl -u systemd-oomd --since "2026-12-17" --no-pager -o short-iso 2>&1 | head -5 | cut -c1-200
say "OOMD_JOURNAL_LINES_SINCE_1217 $(journalctl -u systemd-oomd --since 2026-12-17 --no-pager -q 2>/dev/null | wc -l)"
say "PRESSURE_MONITORED_KINDS"
oomctl dump 2>&1 | awk '/^[^ \t]/ { sect = $0; next } /Path: / && sect ~ /Memory Pressure/ { print $2 }' | sed 's/[0-9]\+/N/g' | sort | uniq -c
say "SCOPE_TYPE $(cat /sys/fs/cgroup/user.slice/user-1000090.slice/session-3718.scope/cgroup.type 2>&1)"
say "CG2 end"
