# CL447 supplement 13 step 2: landing checks on 241, mount points, and an import-only test of the namespace wiring
nvidia-smi
T=/mnt/evo/thsxw/cl447_s13
M=$T/mnt_disk1
REL=thsxw/unitraj_av2_v1
REF=$T/reference/train-s02-batch-0001-wayformer-full-a2
date -Iseconds
echo "== inputs"; (cd $M && sha256sum -c --quiet $T/inputs/inputs_0001.sha256) && echo "INPUTS_OK n=$(wc -l < $T/inputs/inputs_0001.sha256)" || { echo INPUTS_FAIL; exit 3; }
echo "files landed=$(find $M -type f | wc -l)"
echo "== code and plan"; (cd $M && sha256sum -c $T/inputs/code4.sha256) || { echo CODE_FAIL; exit 3; }
echo "== reference"; (cd $REF && sha256sum -c $T/inputs/reference.sha256) || { echo REF_FAIL; exit 3; }
(cd $REF && sha256sum -c <<'SIDE'
e3b2dcab0dea817eb8d4fceda9ba93076ab173a65dac03feb0f2c0db3cd163a1  full_sample.json
33374d6d80b8e4d59a6d26a0b16877f5f8001e55f946b90ed4942444c166f237  identities.json
SIDE
) || { echo SIDE_FAIL; exit 3; }
echo "== CL133 sources"; (cd /home/thsxw/cl133/src && sha256sum -c --quiet $T/inputs/cl133_src.sha256) && echo "SRC_OK n=$(wc -l < $T/inputs/cl133_src.sha256)" || { echo SRC_FAIL; exit 3; }
echo LANDING_VERIFIED
date -Iseconds
mkdir -p $M/$REL/env/miniforge3/envs/unitraj_cu128 $M/$REL/repos/MetaDrive $M/$REL/repos/ScenarioNet $M/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
export M T REL
echo "== import-only test"
systemd-run --user --scope --unit=h5-s13-import-$$ -p MemoryMax=4294967296 -p MemorySwapMax=0 -p CPUQuota=100% -- \
 unshare --user --map-root-user --mount -- /bin/bash -c 'set -e
mount --bind /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128 "$M/$REL/env/miniforge3/envs/unitraj_cu128"
mount --bind /home/thsxw/cl133/src/MetaDrive "$M/$REL/repos/MetaDrive"
mount --bind /home/thsxw/cl133/src/ScenarioNet "$M/$REL/repos/ScenarioNet"
mount --rbind "$M" "$T/ns_mnt/disk1"
mount --rbind "$T/ns_mnt" /mnt
mount -t tmpfs none /tmp
cd /tmp
ls /mnt
env -i HOME=/tmp MPLCONFIGDIR=/tmp CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 /mnt/disk1/$REL/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -c "import numpy,h5py,metadrive,scenarionet.common_utils as c;print(numpy.__file__,numpy.__version__,h5py.__version__);print(metadrive.__file__);print(c.__file__)"'
echo "import rc=$?"
date -Iseconds
