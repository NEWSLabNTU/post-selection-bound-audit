nvidia-smi -L >/dev/null
cd /home/thsxw/cl464/src && find UniTraj_dea7c744_worker_patch -type f -print0 | sort -z | xargs -0 sha256sum && find ScenarioNet MetaDrive -type f -print0 | sort -z | xargs -0 sha256sum
