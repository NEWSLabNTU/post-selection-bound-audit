# reads the install job of CL1123 on this host once
for P in /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg; do [ -d "$P" ] && { echo "READ $(date -Iseconds) $P"; cat "$P/install_job.log"; }; done
nvidia-smi --query-gpu=uuid,memory.used,memory.free --format=csv,noheader
