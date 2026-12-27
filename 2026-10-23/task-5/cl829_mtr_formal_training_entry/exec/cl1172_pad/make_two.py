"""pad_two.py out of pad_tail.py: the windows 1276 and 4466 of the sample again, with the differences between the three arrangements in metres and the number of valid agents of each batch. usage: python -I -B make_two.py"""
import hashlib
from pathlib import Path
s = Path("pad_tail.py").read_text(encoding="utf-8")
head, body = s.split('out = open(dst, "x")\n')
tail = '''out = open(dst, "x")
adapter, ident, _ = z.build_real(runtime)
for k in (1276, 4466):
    meta, arrays, _, _ = b.load_window(inputs, items[k])
    actions = b.editor.enumerate_actions(meta["slot_ids"], meta["cand_ids"])
    for name in ("formal", "n2"):
        use = arrays if name == "formal" else b.n2_perturb(meta, arrays, 0, 0.01)[0]
        u0, uc = ({f: use[p + f] for f in F} for p in ("s0_", "cand_"))
        n = len(actions)
        x = b.editor.build_actions(u0, uc, actions)
        filler = b.editor.build_actions(u0, uc, [actions[q % n] for q in range(128 - n)])
        s0 = {f: np.repeat(arrays["s0_" + f][None], 128 - n, axis=0) for f in F}
        batches = {"a": join(x, s0), "b": join(x, filler), "c": join(filler, x)}
        res = {q: forward(v, arrays, meta) for q, v in batches.items()}
        res = {q: cut(v, 128 - n, 128) if q == "c" else cut(v, 0, n) for q, v in res.items()}
        again = cut(forward(batches["b"], arrays, meta), 0, n)
        for j in range(n):
            one = {q: cut(v, j, j + 1) for q, v in res.items()}
            say("TWO", {"ordinal": k, "kind": name, "row": j, "action": str(actions[j]), "b_against_a": apart(one["b"], one["a"]), "c_against_a": apart(one["c"], one["a"]), "c_against_b": apart(one["c"], one["b"]),
                        "b_again_equal": same(cut(again, j, j + 1), one["b"]) == 1})
say("PAD_END", dict(SPENT, utc=b.utc()))
'''
Path("pad_two.py").write_bytes((head.replace('"""CL1172 section 1 item 5:', '"""Supplement of pad_tail.py (see make_two.py). CL1172 section 1 item 5:', 1) + tail).encode())
L = Path("../cl1172_pos06/launch_pad_gpu1.py").read_text(encoding="utf-8")
L = L.replace('(P / "pad").mkdir()', '(P / "pad2").mkdir()').replace('str(P / "pad")', 'str(P / "pad2")').replace('P / "pad/pad.log"', 'P / "pad2/pad.log"').replace('P / "pad_tail.py"', 'P / "pad2_two.py"').replace('"pad/PAD.txt"', '"pad2/TWO.txt"').replace("Runs pad_tail.py", "Runs pad2_two.py").replace("the folder pad is then taken, so run_gpu0.sh does not measure again", "folder pad2")
assert '"pad"' not in L
two, sh = Path("pad_two.py").read_text(encoding="utf-8"), lambda t: hashlib.sha256(t.encode()).hexdigest()
Path("send_two.sh").write_bytes(('''set -eu
# 241: the two windows of the padding measurement again, on GPU1 beside the twin, in tmux; own folder, no labels, deletes nothing, no signal
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1/pos06; cd $X; [ ! -e pad2 ]; [ ! -e pad2_two.py ]; echo "SEND $(date -Iseconds)"
cat > pad2_two.py <<'PY'
%sPY
cat > launch_pad2.py <<'PY'
%sPY
[ "$(sha256sum < pad2_two.py | cut -d' ' -f1)" = %s ]; [ "$(sha256sum < launch_pad2.py | cut -d' ' -f1)" = %s ]; echo DIGESTS_OK
tmux new-session -d -s mtr06_pad2 -c $X "/usr/bin/python3 -I -B launch_pad2.py $X 2>&1 | tee pad2_job.log"
for i in $(seq 12); do sleep 10; grep -q PAD_RC pad2_job.log && break; done; cat pad2_job.log; tail -n 3 pad2/pad.log | cut -c1-300; cat pad2/TWO.txt; sha256sum pad2/TWO.txt; echo "SEND_END $(date -Iseconds)"
''' % (two, L, sh(two), sh(L))).encode())
print(sh(two), "pad_two.py"); print(sh(L), "launch_pad2.py"); print(hashlib.sha256(Path("send_two.sh").read_bytes()).hexdigest(), "send_two.sh")
