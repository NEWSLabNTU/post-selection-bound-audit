from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'tools/make_start.py'
s = p.read_text(encoding='utf-8')
def sub(a, b):
    global s
    if s.count(a) != 1:
        raise SystemExit('%d times %r' % (s.count(a), a[:80]))
    s = s.replace(a, b)
sub("def start(tags=('s07', 's06')):\n", "def start(tags=('s07', 's06'), laid=()):\n    \"\"\"laid: folders an earlier start filled but never ran; they are checked by digest and not written again\"\"\"\n")
sub("'for s in %s; do test ! -e cause_full_$s; done' % ' '.join(tags),\n", "'for s in %s; do test ! -e cause_full_$s; done' % ' '.join(t for t in tags if t not in laid),\n         'for s in %s; do test -d cause_full_$s; test ! -e cause_full_$s/RUN.log; test ! -e cause_full_$s/PLAN.json; done' % ' '.join(laid),\n")
sub("        L += ['mkdir cause_full_%s' % t, 'cd $P/cause_full_%s' % t] + ['cp $P/%s .' % p for p, _ in SITE + [SELECT[t]]]\n",
    "        L += ([] if t in laid else ['mkdir $P/cause_full_%s' % t]) + ['cd $P/cause_full_%s' % t] + ([] if t in laid else ['cp $P/%s .' % p for p, _ in SITE + [SELECT[t]]])\n")
sub("        for i, (n, s) in enumerate(own.items()):\n", "        for i, (n, s) in enumerate(() if t in laid else own.items()):\n")
sub("    with open(out / 'START_CAUSE_FULL.sh', 'xb') as f:\n        f.write(start().encode())\n", "    with open(out / 'START_CAUSE_FULL_r2.sh', 'xb') as f:                # r1 (96fc10a9) stopped after filling cause_full_s07: it made the second folder inside the first\n        f.write(start(laid=('s07',)).encode())\n")
p.write_bytes(s.encode())
q = p.with_name('check_before_send.py')
s = q.read_text(encoding='utf-8')
sub("s == M.start().encode()", "s == M.start(laid=('s07',)).encode()")
sub("b'x\\n' != M.start().encode()", "b'x\\n' != M.start(laid=('s07',)).encode()")
q.write_bytes(s.encode())
