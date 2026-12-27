set -eu
# CL1138: the layout of 241 (a runtime folder made of links) tried on 139, CPU only, nice 19. The bound entry code wants the anchor file itself under its own path, so it is copied.
umask 077
R=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214; D=/mnt/wd/thsxw/thsxw_mtr_womd06_139_curves_20261212; L=$R/links_06_try2; P=$R/pkg
mkdir "$L" "$L/shared" "$L/shared/repos" "$R/preflight_06_try2"
for p in "$D"/*; do case "${p##*/}" in shared|logs|reg_*|zero_*|amp*|n2*) ;; *) ln -s "$p" "$L/${p##*/}";; esac; done
for p in "$D"/shared/*; do case "${p##*/}" in repos|intention_A.pkl) ;; *) ln -s "$p" "$L/shared/${p##*/}";; esac; done
for p in "$D"/shared/repos/*; do ln -s "$p" "$L/shared/repos/${p##*/}"; done
cp "$D/shared/intention_A.pkl" "$L/shared/intention_A.pkl"
cd "$L"; echo "TRY2_START $(date -Iseconds)"; set +e
PYTHONPATH="$P:$L/shared/code/derived:$L/shared/repos/MetaDrive:$L/shared/repos/ScenarioNet:$L/tools" CURVE_SEED=06 CUDA_VISIBLE_DEVICES= CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 \
  PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 runtime/bin/python -B "$P/preflight.py" "$L" "$R/no_ref" "$R/preflight_06_try2" 2>&1 | grep -v Warning
echo "TRY2_RC ${PIPESTATUS[0]} $(date -Iseconds)"
