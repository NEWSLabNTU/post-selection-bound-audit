# P2 verified local configuration

The uploaded local preflight and native probe were reviewed on 2026-09-30.
This folder contains the two-model configuration and review record; it does
not modify transfer_pilots_p2_v1 or the original P1 package/results.

The direct project contains version_0 only in the scanned scope. Both ckpt
files are byte-identical. Native prediction strictly loaded the checkpoint,
ran frozen in eval mode without labels, and returned finite [1,1,30,5].
The reviewed call is model.predict(..., num_query=1), selecting the highest
model score. Only x/y channels are scored over 30 future steps.

Native direct preprocessing uses 19 neighbors+ego=20 total rows. P2 retains
the shared 18 neighbors+ego=19 rows: a common-budget intervention, not a
reproduction of the native direct baseline. Its objective is Top-1 XY ADE,
not the original evaluation minADE@6. Positive transfer alone would not
establish causal agent value or a skill-latent mechanism.

Run in the local PyCharm Ubuntu terminal:

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python -m zipfile -e /mnt/c/Users/12254/Downloads/transfer_p2_verified_v1.zip .
python transfer_p2_verified_v1/check_ready.py --panel diagnostic_transfer_panel_v1/panel.json
```

After a successful check, run:

```bash
mkdir -p diagnostic_logs
set -o pipefail
python -u -m transfer_pilots_p2_v1 run \
  --config transfer_p2_verified_v1/models_p2_verified_v1.json \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --models skillformer_v3 direct_wayformer \
  --device cuda:0 \
  --output diagnostic_transfer_p2_runs_v1 \
  2>&1 | tee -a diagnostic_logs/transfer_p2_v1.log
p2_status=${PIPESTATUS[0]}
printf 'P2 exit code: %s\n' "$p2_status"
```

The SkillFormer v3 worker validates and replays the existing legacy matrices;
the direct worker enumerates 23094 swaps. Each model runs in a separate
interpreter. Numerical repeat checks precede completed scene publication.
Repeat the same command to resume completed scenes with identical provenance.
The worker stops if pool/code/weights/environment change; do not bypass checks.

After exit code 0, summarize both directions and normalized sensitivity:

```bash
python -m transfer_pilots_p2_v1 summarize \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --results diagnostic_transfer_p2_runs_v1 \
  --models skillformer_v3 direct_wayformer \
  --bootstrap 2000 \
  --output diagnostic_transfer_p2_tables_v1
```

Provide summary.json, transfer_summary.csv and sensitivity_per_scene.csv
from diagnostic_transfer_p2_tables_v1 for analysis. Existing tests cover the
formal adapter/harness; true transfer effectiveness is established only by
these new inference results, not by this interface certification.
