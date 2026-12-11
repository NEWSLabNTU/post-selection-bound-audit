# CL580 A item 3: read-only confirmation (note 02 A) that `timeout -k 5 30 nvidia-smi -L` works on 142.  Prints only.
timeout --version | head -n 1
timeout -k 5 30 nvidia-smi -L > /dev/null; echo "TIMEOUT_SMI rc=$?"
echo END_TIMEOUT_SMI
