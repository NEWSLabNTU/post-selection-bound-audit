set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
sha256sum -c <<'SHA'
fe4411780a9b26df37b4e93ed9543a6e51da42d3cd93c8230f3dcbbd168adc4c  trial_segment_phase_c.sh
d2d905136b011568b544333a8701df2c9693cff45f8a5ac61a5112dafcdcfbc8  phase_c_run.py
f63999093a51621c491b49953663b3bfefb1f54a29088fd3bbc4e1a412eae797  trial_phase_c_binding_20261129.json
6c410ab76027af37349c2c47774d823b07cf729baac1226ba0a629cc4aeb63f4  TRIAL_PHASE_C_RELEASE_ADDENDUM_20261129.md
SHA
umask 077
for path in trial_C4w8_terminal.txt trial_C4w8_started_ns.txt trial_C4w8_stdout.log trial_C4w8_stderr.log trial_C4w8_session.log trial_c4w8; do
    if [[ -e "$path" || -L "$path" ]]; then printf 'Used Phase C output: %s\n' "$path" >&2; exit 2; fi
done
set -C
setsid -f bash /tmp3/thsxw_cl722_mtr_trial_20261128/trial_segment_phase_c.sh C4w8 --previous C4w4 --plan-sha b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc --binding /tmp3/thsxw_cl722_mtr_trial_20261128/trial_phase_c_binding_20261129.json --binding-sha f63999093a51621c491b49953663b3bfefb1f54a29088fd3bbc4e1a412eae797 --release /tmp3/thsxw_cl722_mtr_trial_20261128/TRIAL_PHASE_C_RELEASE_ADDENDUM_20261129.md --release-sha 6c410ab76027af37349c2c47774d823b07cf729baac1226ba0a629cc4aeb63f4 </dev/null > trial_C4w8_session.log 2>&1
printf 'PHASE_C_SUBMITTED C4w8\n'
date -Ins
