set -eu
sha256sum /usr/bin/timeout /usr/bin/nvidia-smi /usr/bin/date /usr/bin/cat /usr/bin/grep
nvidia-smi --query-gpu=uuid,memory.free --format=csv,noheader
