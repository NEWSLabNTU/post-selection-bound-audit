set -u
# CL1138, on 241, CPU only, nice 19: are seed 06's own environment and the programs of this run usable together? To be run after the paths outside the MTR
# folder are released (python environment and model source /home/thsxw/cl870_mtr_5090_short, base environment and repositories /mnt/evo/thsxw/unitraj_av2_v1). Reads them,
# writes only preflight_01/ and preflight.log in cl1138_gpu1. The stand-in model of the programs' own synthetic mode computes 2 reference windows on the CPU.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; D=$R/rt06; cd "$D" || exit 3
{ echo "PREFLIGHT_START $(date -Iseconds)"; (cd "$R/pkg" && sha256sum -c --quiet --strict PACKAGE_SHA256.txt) && echo PACKAGE_OK
export PYTHONPATH="$R/pkg:$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools" CURVE_SEED=06 CUDA_VISIBLE_DEVICES= CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
mkdir "$R/preflight_01" && nice -n 19 runtime/bin/python -B "$R/pkg/preflight.py" "$D" "$R/ref_cert" "$R/preflight_01" 2>&1 | grep -v Warning
echo "PREFLIGHT_END $(date -Iseconds)"; } 2>&1 | tee "$R/preflight.log"
