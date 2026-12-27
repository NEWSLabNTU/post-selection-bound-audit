from pathlib import Path
p = Path(__file__).with_name('test_generated41.py')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("plain = io.BytesIO(); np.savez(plain, **x)\n", "plain = io.BytesIO(); np.savez(plain, **x); plain.seek(0)\n")
sub("            q = compact = json.dumps(side, ensure_ascii=False, sort_keys=True, separators=(',', ':'))\n", "")
sub("form.add((len(side), len(oside), json.dumps(oside, ensure_ascii=False, sort_keys=True, separators=(',', ':')) == G.compact(oside)))", "form.add((len(side), len(oside)))")
sub("form, {(18, 19, True)})", "form, {(18, 19)})")
sub("""for (p, h), (q, k) in zip(everything(a, e), reversed(list(everything(b, b.entries())))):
    pass
""", "")
sub("""finite = all(""", """texts = []
for p_, h_ in (one[n], one[n + n], one[n + 2 * n], one[n + 2 * n + 2], one[n + 3 * n]):      # F, C, O, O without neighbours, O_CERT
    with np.load(io.BytesIO(files.get(p_, h_))) as z:
        s_ = z['side_json'].tobytes()
    texts.append(json.dumps(json.loads(s_), ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode() == s_)
check('side_json is canonical text', texts, [True] * 5)
finite = all(""")
sub("import glob\n", "")
p.write_text(t, 'utf-8', newline='\n')
