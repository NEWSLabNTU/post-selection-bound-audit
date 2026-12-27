set -u
# CL1154 section 2, on 241, CPU only, nice 19: do seed 08's checkpoint and configuration build the model in the environment of this host? Reads the same paths as the preflight of seed 06
# (released by CL1149), writes only preflight_01/ and preflight.log in cl1138_gpu1/s08. The stand-in model of the programs' own synthetic mode computes 2 reference windows on the CPU.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1/s08; D=$R/rt08; cd "$D" || exit 3
{ echo "PREFLIGHT_START $(date -Iseconds)"; (cd "$R/pkg" && sha256sum -c --quiet --strict PACKAGE_SHA256.txt) && echo PACKAGE_OK
export PYTHONPATH="$R/pkg:$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools" CURVE_SEED=08 CUDA_VISIBLE_DEVICES= CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
mkdir "$R/preflight_01" && nice -n 19 runtime/bin/python -B "$R/pkg/preflight.py" "$D" "$R/ref_cert" "$R/preflight_01" 2>&1 | grep -v Warning
echo "PREFLIGHT_END $(date -Iseconds)"; } 2>&1 | tee "$R/preflight.log"
