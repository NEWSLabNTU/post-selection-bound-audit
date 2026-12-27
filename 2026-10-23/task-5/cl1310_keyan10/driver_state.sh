date -Is
hostname
nvidia-smi -i 0 --query-gpu=uuid,pci.bus_id,driver_version,temperature.gpu,memory.free,pcie.link.gen.current,pcie.link.width.current --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,driver_version --format=csv
journalctl -k -b --since "2026-12-16 17:32:10" --no-pager | grep -E 'NVRM: (Xid|GPU [0-9]+:|.*fallen off the bus)|pcieport .* (AER:|PCIe Bus Error)' |cut -c1-170 |tail -15
date -Is
