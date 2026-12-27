nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
grep -o '"[a-z_]*root[a-z_]*": "[^"]*"\|"[^"]*[Uu]ni[Tt]raj[^"]*"' /home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_FORMAL_118_GPU1.json | sort -u | head -20
ls /home/thsxw/mtr_formal_118 /home/thsxw/mtr_formal_118/smoke_v1 /home/thsxw/mtr_formal_118/smoke_v1/entry
