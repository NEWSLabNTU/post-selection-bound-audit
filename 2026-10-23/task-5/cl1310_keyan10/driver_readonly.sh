date -Is
hostname
uptime -s
nvidia-smi -i 0 --query-gpu=uuid,driver_version,pci.bus_id,memory.free --format=csv
nvidia-smi -i 1 --query-gpu=uuid,driver_version,pci.bus_id,memory.free --format=csv
for f in /dev/nvidiactl /dev/nvidia-uvm /dev/nvidia0 /dev/nvidia1; do
 if test -c "$f"; then stat -c '%n %a %F' "$f"; if test -r "$f" && test -w "$f";then echo ACCESS_OK;fi;else echo "MISSING $f";fi
done
for f in /sys/bus/pci/devices/0000:02:00.0 /sys/bus/pci/devices/0000:04:00.0;do
 if test -e "$f"; then echo "$f";cat "$f/vendor" "$f/device" "$f/current_link_width" "$f/current_link_speed";fi
done
cat /proc/driver/nvidia/version |head -1
date -Is
