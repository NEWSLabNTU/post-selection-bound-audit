#!/usr/bin/env bash
# CL115 remote read-only survey for 10.4.42.243. Reads metadata only: no writes, no imports, no signals, no sudo.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
sec() { echo; echo "=== $1"; }
sec "gpu (checked first)"; nvidia-smi 2>&1 | head -30
sec "gpu_compute_apps"; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv 2>&1
sec "host"; hostname; date -Is; uptime
sec "disk1"; df -B1 /mnt/disk1 2>&1; df -h /mnt/disk1 2>&1
sec "data_top"; ls -la "$P/data" 2>&1 | head -40
sec "h5_trainorder_roots (dir, apparent_bytes, allocated_bytes, files)"
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
d="/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full"; if [ -d "$d" ]; then printf "%s %s %s %s\n" "$d" "$(timeout 120 du -sb "$d" 2>/dev/null | cut -f1)" "$(timeout 120 du -sB1 "$d" 2>/dev/null | cut -f1)" "$(find "$d" -type f 2>/dev/null | wc -l)"; else echo "$d MISSING"; fi
sec "h5_trainorder_file_listing"
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full" 2>&1
ls -la --time-style=+%Y-%m-%dT%H:%M "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full" 2>&1
sec "h5_trainorder_total"; timeout 300 du -sb "$P/data/h5_trainorder" 2>&1; timeout 300 du -sB1 "$P/data/h5_trainorder" 2>&1
sec "env_sizes"; for d in "$P/env/miniforge3" "$P/env/miniforge3/envs/unitraj_cu128" "$P/repos/MetaDrive" "$P/repos/ScenarioNet" "$P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch" "$P/code/task_CL107_formal_v3"; do printf "%s %s files=%s\n" "$d" "$(timeout 300 du -sh "$d" 2>/dev/null | cut -f1)" "$(timeout 300 find "$d" -type f 2>/dev/null | wc -l)"; done
sec "conda_tools"; ls -la "$P/env/miniforge3/bin/conda" "$P/env/miniforge3/bin/conda-pack" "$P/env/miniforge3/envs/unitraj_cu128/bin/conda-pack" 2>&1; ls "$P/env/miniforge3/envs" 2>&1; ls -d "$P/env/miniforge3/pkgs/conda-pack"* 2>/dev/null || echo "no conda-pack in pkgs"
sec "env_python_version_file"; ls "$P/env/miniforge3/envs/unitraj_cu128/lib" 2>&1 | grep -E "^python3" 
sec "site_pth_files"; SP="$P/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages"; for f in "$SP"/*.pth; do echo "--- $f"; head -c 2000 "$f"; echo; done 2>&1
sec "rsync"; rsync --version 2>&1 | head -1
sec "end"
