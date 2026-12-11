# CL463 pass 2 on 142 (read-only).
nvidia-smi -L
echo "=== mounts"; for t in / /home /tmp2 /tmp3 /poc-zfs; do findmnt -no TARGET,SOURCE,FSTYPE,OPTIONS "$t"; done
echo "--- fstab (non-comment)"; grep -vE '^\s*(#|$)' /etc/fstab
echo "--- /tmp2"; ls -ld /tmp2; test -w /tmp2 && echo "/tmp2 writable=yes" || echo "/tmp2 writable=no"
echo "--- sticky-bit check"; stat -c '%A %U:%G %n' /tmp /tmp2 /tmp3 /home
echo "=== cuda toolkits"; for v in 12.8 12.6 12.4; do echo "-- $v"; /usr/local/cuda-$v/bin/nvcc --version 2>&1 | tail -2; done
readlink -f /usr/local/cuda; ls /usr/local/cuda-12.8/lib64/libcudnn* /usr/lib/aarch64-linux-gnu/libcudnn* 2>/dev/null | head -5
echo "=== compilers"; gcc --version 2>&1 | head -1; g++ --version 2>&1 | head -1; cmake --version 2>&1 | head -1; ninja --version 2>&1 | head -1
echo "=== system python packages"
python3 -B -c 'import torch,sys; print(torch.__file__)' 2>&1 | tail -1
pip3 --version 2>&1; python3 -m venv --help >/dev/null 2>&1 && echo "venv module: yes" || echo "venv module: no"
python3 -c 'import ensurepip' 2>&1 && echo "ensurepip: yes"
pip3 list --disable-pip-version-check 2>/dev/null | grep -iE '^(torch|numpy|h5py|scipy|pytorch-lightning|lightning|hydra-core|wandb|scenarionet|metadrive)' 
echo "=== scheduler / reservation tools"; for c in sbatch squeue srun qsub gpustat nvtop docker podman apptainer singularity enroot; do printf '%s: ' $c; command -v $c || echo none; done
echo "=== profile.d / motd scripts"; ls /etc/profile.d
sed -n '1,40p' /etc/update-motd.d/00-header | grep -vE '^\s*#'
echo "--- issue"; cat /etc/issue
echo "--- public notice-like files"; ls -la /home | grep -viE '^d' ; ls /usr/local/share/doc 2>/dev/null | head; ls /opt
echo "=== bandwidth source: 256 MiB of zeros to stdout"
