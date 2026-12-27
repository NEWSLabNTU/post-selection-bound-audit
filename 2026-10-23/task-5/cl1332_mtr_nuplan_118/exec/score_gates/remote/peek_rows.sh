nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: how many native windows have an empty slot (from the index of the formal ledger), and does the speed list equal the order list; then the cause runs
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOF_P'
import json
rows = [json.loads(x) for x in open('/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl', encoding='utf-8')]
print(sorted(rows[0]))
led = [json.loads(x) for x in open('/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s06/LEDGER.jsonl', encoding='utf-8')]
print(sorted(led[0]), {k: str(v)[:60] for k, v in led[0].items()})
print(len(json.load(open('B10_ORDERS.json'))['production']['actions']), sorted(json.load(open('B10_ORDERS.json'))['production']['actions'])[:2])
EOF_P
tail -n 2 local_r1/cause_wait.log; tail -n 1 local_r1/chain.log; ls cause_r1/cause_s06 cause_r1/cause_s07 | grep -c part_
cat packing_r1/run2.log; tail -qn 1 packing_r1/full_s0?.out | cut -c1-200; tail -qc 300 packing_r1/full_s0?.err
echo PEEK_DONE
