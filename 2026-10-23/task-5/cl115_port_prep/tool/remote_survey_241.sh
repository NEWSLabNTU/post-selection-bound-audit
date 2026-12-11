#!/usr/bin/env bash
# CL115 remote read-only survey for 10.4.42.241. Reads metadata only: no writes, no imports, no signals, no sudo.
set -u
export LC_ALL=C
sec() { echo; echo "=== $1"; }
sec "gpu (checked first)"; nvidia-smi 2>&1 | head -30
sec "gpu_compute_apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
sec "host"; hostname; date -Is; uptime
sec "evo"; df -B1 /mnt/evo 2>&1; df -h /mnt/evo 2>&1; ls -ld /mnt/evo/thsxw 2>&1
sec "evo_top_level (names, owners)"; ls -la /mnt/evo 2>&1 | head -40
sec "miniconda"; M="$HOME/miniconda3"; ls -ld "$M" 2>&1; timeout 300 du -sh "$M" 2>/dev/null; "$M/bin/conda" --version 2>&1; ls "$M/envs" 2>&1
sec "envs_detail"; for e in "$HOME/miniconda3" "$HOME"/miniconda3/envs/*; do [ -d "$e" ] || continue; echo "--- $e"; "$e/bin/python" --version 2>&1; for sp in "$e"/lib/python3*/site-packages; do ls "$sp" 2>/dev/null | grep -iE '^(torch|torchvision|pytorch_lightning|lightning|lightning_fabric|numpy|scipy|h5py|hydra|omegaconf|metadrive|scenarionet)[-_].*(dist-info|egg-info)$|\.pth$'; done; done
sec "home_top_level"; ls -la "$HOME" 2>&1 | head -40
sec "rsync"; rsync --version 2>&1 | head -1
sec "end"
