nvidia-smi --query-gpu=index,memory.used --format=csv
# Read-only: the binding digest in the first line of seed 08's lineage; where the MIG instance sits on GPU0.
head -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/RUN_LINEAGE.jsonl | grep -o '"binding_config_sha256": *"[0-9a-f]*"'
nvidia-smi -L
nvidia-smi mig -lgi 2>&1 | head -12; nvidia-smi mig -lci 2>&1 | head -12
date -Is
echo READ_DONE
