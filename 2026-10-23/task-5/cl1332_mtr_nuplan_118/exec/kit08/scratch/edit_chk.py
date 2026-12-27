from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'check_gpu0_jobs.py'
s = p.read_text(encoding='utf-8')
a = s[s.index("    check('%s: packing, batch, workers"):s.index("c = load(S")]
s = s.replace(a, """    check('%s: packing, batch, windows as in seed 06' % x, all(b6[k] == b8[k] for k in ('packing', 'batch', 'selection', 'windows_sha256') if k in b6))
    a7 = load(W2 / ('gpu1_formal_off_s07.json')) if x == 'formal_off' else b6          # formal: two workers since seed 07 (shared card), seed 06 had three; certificate: eight in both
    check('%s: %d workers, as on GPU1 in this seed and as in %s' % (x, b8['workers'], 'the seed-07 check' if x == 'formal_off' else 'seed 06'), b8['workers'] == a8['workers'] == a7['workers'])
""").replace("S = Path(sys.argv[1])\n", "W2 = H.parents[1] / 'jobs_w2'\nS = Path(sys.argv[1])\n")
p.write_bytes(s.encode())
