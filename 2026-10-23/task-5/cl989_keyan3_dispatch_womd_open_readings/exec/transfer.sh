set -eu
cd /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint
sha256sum READINGS.json
awk '$NF == "READINGS.json" || $NF == "./READINGS.json" || $NF == "joint/READINGS.json" || $NF == "*READINGS.json" {print}' SHA256SUMS.txt
base64 -w0 READINGS.json
