nvidia-smi -L >/dev/null
cd /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source && nice -n 19 ionice -c2 -n7 find UniTraj_dea7c744_worker_patch -type f -print0 | sort -z | xargs -0 nice -n 19 sha256sum
cd /mnt/disk1/thsxw/unitraj_av2_v1/repos && nice -n 19 ionice -c2 -n7 find ScenarioNet MetaDrive -type f -print0 | sort -z | xargs -0 nice -n 19 sha256sum
