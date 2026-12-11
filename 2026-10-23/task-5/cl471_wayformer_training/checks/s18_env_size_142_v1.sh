# Re-derivation for review findings START_R3-1 and START_R3-2: read-only on 142.  Our own v3.1 daemon's environment SIZE and variable NAMES
# (values are not printed), and whether /tmp3/thsxw_wf/formal_tmp exists.  Prints only.
for p in $(pgrep -u thsxw -f '[f]ormal_daemon_v3_1[.]py'); do
  echo "DAEMON pid=$p environ_bytes=$(wc -c < /proc/$p/environ) names=$(tr '\0' '\n' < /proc/$p/environ | cut -d= -f1 | tr '\n' ' ')"
done
echo "FORMAL_TMP $(stat -c '%F %U %a' /tmp3/thsxw_wf/formal_tmp 2>&1)"
echo END_ENV_SIZE
