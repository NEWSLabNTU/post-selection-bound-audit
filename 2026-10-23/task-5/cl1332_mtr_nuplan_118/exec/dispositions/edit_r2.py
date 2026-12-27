from pathlib import Path
H = Path(__file__).resolve().parent
s = (H / 'dispositions.py').read_text(encoding='utf-8')
for a, b in (("RECEIPTS_DIR OUT_DIR\"\"\"", "RECEIPTS_DIR OUT_DIR MODE\nMODE gates: the two gate functions alone (118 has no access module); MODE entry: the order cases go through the entry's whole precondition check (241)\"\"\""),
             ("import preconditions as PC  # noqa: E402\n", "MODE = sys.argv[11]\nassert MODE in ('gates', 'entry')\nif MODE == 'entry':\n    import preconditions as PC  # noqa: E402\n"),
             ("*(Path(x) for x in sys.argv[2:11])", "*(Path(x) for x in sys.argv[2:11])"),
             ("formal = PC.ledger_from(dict(path=str(INDEX), sha256=ISHA), 'formal')\nentry = lambda", "formal = PC.ledger_from(dict(path=str(INDEX), sha256=ISHA), 'formal') if MODE == 'entry' else None\nentry = (lambda decision, b=b10: settled(b, load(b['path']), decision)) if MODE == 'gates' else lambda"),
             ("real receipts, disposition filled in, entry preconditions'", "real receipts, disposition filled in, ' + MODE")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
compile(s, 'x', 'exec')
(H / 'dispositions_r2.py').write_bytes(s.encode('utf-8'))
m = (H / 'START_DISPOSITIONS_r1.sh').read_text(encoding='utf-8')
import hashlib
sha = lambda b: hashlib.sha256(b).hexdigest()
head = '''nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# label-free; processor only; second try: the access module exists only on 241, so here the two gate functions alone
set -uo pipefail
umask 077
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
cd $G/dispositions_r1
test ! -e dispositions_r2.py || exit 5
xxd -r -p > dispositions_r2.py <<'EOF_B'
@HEX@
EOF_B
echo "@SHA@  dispositions_r2.py" | sha256sum -c --quiet || exit 6
dis() { $PY -B dispositions_r2.py 202610$1 b$1 $G/view/prod_formal_s$1/index receipts_s$1 $G/near_r1/J2_s$1.json $G/cause_r1/cause_s$1/SUMMARY.json $G/packing_s$1 $P/cause_full_s$1/JUDGE_FULL.out receipts_s$2 out2_s$1 gates > disp2_s$1.txt 2>&1; }
dis 06 07 & dis 07 06 & wait
cat disp2_s06.txt disp2_s07.txt
for s in 06 07; do for f in receipts_s$s/RANK.json receipts_s$s/B10.json $G/near_r1/J2_s$s.json $G/cause_r1/cause_s$s/SUMMARY.json $P/cause_full_s$s/JUDGE_FULL.out; do echo "HEX $s $(basename $f) $(xxd -p $f | tr -d '\\n')"; done; done
echo START_END
'''
t = s.encode('utf-8').hex()
out = H.parent / 'score_gates/remote/START_DISPOSITIONS_r2.sh'
b = head.replace('@HEX@', '\n'.join(t[i:i + 120] for i in range(0, len(t), 120))).replace('@SHA@', sha(s.encode('utf-8')))
out.open('x', encoding='utf-8', newline='\n').write(b)
print(sha(b.encode()), out.name)
