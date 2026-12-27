# reads check K and the waiting queue on 139 once
P=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg; echo "READ $(date -Iseconds)"; tail -n 6 "$P/k.log"; grep -c "K_PART PASS" "$P/k.log"; grep -v PASS "$P/k.log" | tail -n 5; tail -n 2 "$P/queue.log"; du -sh "$P/../k" | cut -f1; uptime
