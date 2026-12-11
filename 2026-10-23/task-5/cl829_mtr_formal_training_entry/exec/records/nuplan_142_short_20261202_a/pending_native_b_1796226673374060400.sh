cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_b || exit 1
for f in control/requests/*.ready; do test -f "$f" || continue; printf '%s ' "$f"; cat "$f"; done
