"""Own draft, before any run: the model name becomes an argument of check_main.py (so that the checker can be walked on real NDPNet rows), and main_job.sh gets the total step. Refuses when a text is not found exactly once."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
def sub(f, pairs):
    p = H / f; t = p.read_text(encoding='utf-8')
    for a, b in pairs: assert t.count(a) == 1, (f, t.count(a), a[:60]); t = t.replace(a, b)
    p.write_bytes(t.encode())
sub('code/check_main.py', [("Usage: python -B check_main.py <seed>", "Usage: python -B check_main.py <densetnt|ndpnet> <seed>"), ("seed, run, wfile, s0_path, table_path, entry, weight, out = int(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), *sys.argv[4:9]", "model, seed, run, wfile, s0_path, table_path, entry, weight, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), *sys.argv[5:10]"),
    ("want = dict(model='densetnt', seed", "want = dict(model=model, seed"), ("(ms['seed'], ms['checkpoint_sha256'], ms['product'], ms['n0_sha256']) != (seed, weight, 'S0', entry)", "(ms['model'], ms['seed'], ms['checkpoint_sha256'], ms['product'], ms['n0_sha256']) != (model, seed, weight, 'S0', entry)"), ("of another seed, weight or entry'", "of another model, seed, weight or entry'")])
sub('code/main_job.sh', [('check_main.py" "$seed" "$o"', 'check_main.py" densetnt "$seed" "$o"'),
    ("""[ "$n" = 36 ] && date -Is > "$J/DONE"\n""", """rt=not_run\nif [ "$n" = 36 ]; then env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/total_main.py" "$J" "$Z/shards" "$N/windows.jsonl" "$S/TOTAL.json"; rt=$?; [ "$rt" = 0 ] && date -Is > "$J/DONE"; fi\n"""),
    ('shards done $n of 36 free', 'shards done $n of 36 total rc=$rt free')])
