"""host_effect.py: the first step of the stand-in is zero by construction; the ratio and the cell counts are taken over steps 2 to 30. Also prints how the changes are spread."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'host_effect.py'; s = p.read_text(encoding='utf-8')
for a, b in [
 ("    ratio = d / np.maximum(se, 1e-12); return d, ratio, np.bincount(k, minlength=10)\n", "    d, se = d[:, 1:], se[:, 1:]; return d, d / se, np.bincount(k, minlength=10)\n"),
 ("cells_over_1e-3_m {int((d > 1e-3).sum())} largest_change_over_sampling_error {ratio.max():.2e}", "cells_over_1e-3_m {int((d > 1e-3).sum())} median_change_m {np.median(d):.1e} largest_change_over_sampling_error {ratio.max():.3f} cells_with_ratio_over_0.1 {int((ratio > 0.1).sum())}"),
]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('edited 2')
