# Read-only: space on this host, and (139) the arithmetic measurement on CPU, one thread, nice 19.
echo "NOW $(date -Iseconds) $(hostname)"; df -B1 --output=avail,size,target / /var/tmp /mnt/wd /mnt/p5plus /home/thsxw/labdrive_home 2>/dev/null
for d in /var/tmp/thsxw_mtr_womd07_* /var/tmp/thsxw_mtr_womd06_* /var/tmp/thsxw_mtr_womd08_* /mnt/wd/thsxw/thsxw_mtr_*; do [ -d "$d" ] && echo "$(du -sb "$d" 2>/dev/null | cut -f1) $d"; done
D=/mnt/wd/thsxw/thsxw_mtr_womd06_139_noise_20261212; [ -d "$D" ] || exit 0; cd "$D"
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools" CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONHASHSEED=20261006 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 CUDA_VISIBLE_DEVICES=
nice -n 19 runtime/bin/python -B - "$D" <<'PY' 2>&1 | grep -v Warning | tail -n 12
"""CPU, read-only, label-free inputs: how often the 12-09 entry's displaced coordinates differ from the registered arithmetic
(noise registration addendum 01 section 3: float64 sum, one cast). 32 windows of the zero check, N1b first 128 tries per
amplitude, and the N2 0.1 m set. usage: FOLDER (cwd = folder; PYTHONPATH as the noise driver)"""
import json, sys
from pathlib import Path
import numpy as np
import womd_throughput_gpu0 as b
D = Path(sys.argv[1]); inputs = D / "full_inputs"; items = json.loads((inputs / "INPUT.json").read_text())["windows"]
want = json.loads((D / "ZERO_N2_WINDOWS_32.json").read_text()); print("window list keys", list(want)[:8] if isinstance(want, dict) else len(want))
pick = [i for i in items if i["meta"]["cand_ids"]][::len(items) // 32][:32]
tot = {}
for it in pick:
    meta, arrays, _, _ = b.load_window(inputs, it); s0 = {f: arrays["s0_" + f] for f in b.AGENT_FIELDS}
    for idx, amp in enumerate(b.N1_AMPLITUDES):
        t = b.noise_tries("n1b", meta, idx); hi = min(128, len(t["try_index"])); x, _, _ = b.build_noise_batch("n1b", s0, t, 0, hi, amp)
        th = t["theta"][:hi]; v = np.stack([amp * np.cos(th), amp * np.sin(th)], -1); src = s0["obj_trajs"][None, 1:, :, 0:2]; m = np.broadcast_to(s0["obj_trajs_mask"][None, 1:], (hi,) + s0["obj_trajs_mask"][1:].shape)
        reg = (src.astype(np.float64) + v[:, :, None, :]).astype(src.dtype)[m]; ent = x["obj_trajs"][:, 1:, :, 0:2][m]; assert reg.dtype == ent.dtype
        k = reg != ent; a = tot.setdefault(("n1b", amp), [0, 0, 0.0, 0, 0]); a[0] += k.size; a[1] += int(k.sum()); a[2] = max(a[2], float(np.abs(reg.astype(float) - ent).max()))
        r = (reg != ent); rows = np.zeros(hi, bool); w = np.nonzero(m)[0]; rows[w[k.any(-1)]] = True; a[3] += hi; a[4] += int(rows.sum())
print("dtype", s0["obj_trajs"].dtype, "max abs coordinate in last window", float(np.abs(s0["obj_trajs"][..., 0:2]).max()))
for key, a in tot.items(): print("ARITH", key[0], "amp", key[1], "values", a[0], "differ", a[1], "percent %.3f" % (100 * a[1] / a[0]), "max_abs_m %.3g" % a[2], "tries", a[3], "tries_with_a_difference", a[4])
print("MEASURE_END")
PY
