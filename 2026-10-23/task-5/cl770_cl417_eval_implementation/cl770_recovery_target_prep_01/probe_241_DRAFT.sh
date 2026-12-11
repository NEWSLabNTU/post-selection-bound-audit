#!/bin/bash
# Read-only aggregate inventory draft. Run at 241 only after its own approval.
set -euo pipefail
exec /usr/bin/nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.free,utilization.gpu --format=csv,noheader,nounits
