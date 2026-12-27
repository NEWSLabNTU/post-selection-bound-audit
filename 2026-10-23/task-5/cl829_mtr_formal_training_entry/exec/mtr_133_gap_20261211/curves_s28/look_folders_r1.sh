# Read-only: what the seed folders hold (names, sizes, digests of small files), zero-check results of seed 07, queue state, and
# whether noise_window_index is the rank of the window id in UTF-8 byte order.
echo "NOW $(date -Iseconds) $(hostname)"
for D in /var/tmp/thsxw_mtr_womd07_139_noise_20261212 /var/tmp/thsxw_mtr_womd07_133_20261211 /mnt/wd/thsxw/thsxw_mtr_womd06_139_noise_20261212 /var/tmp/thsxw_mtr_womd06_133_noise_20261212 /mnt/wd/thsxw/thsxw_mtr_womd08_139_noise_20261212 /var/tmp/thsxw_mtr_womd08_133_noise_20261212; do
  [ -d "$D" ] || continue; echo "== $D"; ls -l --time-style=+%m%dT%H%M "$D" | awk '{print $5,$6,$7,$8,$9}' | head -n 40
  ls "$D/ref_formal/w" 2>/dev/null | wc -l; ls "$D/tools" | tr '\n' ' '; echo; cat "$D/noise/RESERVE.json" 2>/dev/null; echo
  grep -h '^ZERO_N2_COMPLETE' "$D"/zero_n2*.log "$D"/*/zero_n2*.log 2>/dev/null | cut -c1-420
  sha256sum "$D"/config_s0*.json "$D"/*.tensor_digests.json "$D"/ZERO_N2_WINDOWS_32.json "$D"/FULL_INPUTS_VERIFIED_133.json "$D"/REF_READY.json 2>/dev/null
  (cd "$D/shared" && find . -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum)
done
for P in /mnt/wd/thsxw /var/tmp; do [ -d $P/thsxw_mtr_womd0608_noise_pkg_20261212 ] && { tail -n 3 $P/thsxw_mtr_womd0608_noise_pkg_20261212/queue.log; tail -n 2 $P/thsxw_mtr_womd0608_noise_pkg_20261212/segpull.log 2>/dev/null; }; done
R=/var/tmp/thsxw_mtr_womd08_139_20261212; [ -d $R ] && { ls -l --time-style=+%m%dT%H%M $R $R/production $R/gate_a $R/trig | cut -c1-140; }
tmux list-windows -a -F '#S:#W' 2>/dev/null
D=$(ls -d /mnt/wd/thsxw/thsxw_mtr_womd06_139_noise_20261212 /var/tmp/thsxw_mtr_womd06_133_noise_20261212 2>/dev/null | head -n 1); cd "$D"
runtime/bin/python -I -B - <<'PY'
import json
w = json.load(open("full_inputs/INPUT.json"))["windows"]; m = [i["meta"] for i in w]
print("META_KEYS", sorted(m[0]))
for key in ("window_id", "scenario_id"):
    if key in m[0]:
        r = {v: k for k, v in enumerate(sorted((x[key] for x in m), key=lambda s: s.encode("utf-8")))}
        print("WINDOW_INDEX", key, "windows", len(m), "distinct", len(r), "index equals byte-order rank", sum(x["noise_window_index"] == r[x[key]] for x in m), "in manifest order", sum(x["noise_window_index"] == k for k, x in enumerate(m)))
print("REPLACEABLE", sum(bool(x["cand_ids"]) for x in m))
PY
echo LOOK_END
