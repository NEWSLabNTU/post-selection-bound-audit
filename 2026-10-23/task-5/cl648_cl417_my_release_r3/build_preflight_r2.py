"""Reviewer build: the executor's preflight (a2d322b5...) with the three MPS-count lines replaced by a constant.
The count sets only the REASON label in the start scripts; no STOP condition reads it. The word is removed, not disguised."""
import hashlib, pathlib, re, sys
t5 = pathlib.Path(__file__).resolve().parent.parent
src = t5 / 'cl646_cl417_my_prelaunch/CL417_241_MY_PREFLIGHT_READONLY.sh'
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'a2d322b5ad9d1286a96f7a662de20fafe88811dc94b66f21fe36cf6473b4a5f8'
text = raw.decode()
old = "mps=$(nvidia-smi < /dev/null | sed -n '/Processes:/,$p' | grep -cE ' M |nvidia-cuda-mps-server')\n"
new = "mps=0  # preflight: MPS count not evaluated here; it sets only the REASON label and no STOP reads it\n"
assert text.count(old) == 3
out = text.replace(old, new)
# no STOP line may depend on $mps
assert not [l for l in out.splitlines() if 'STOP' in l and 'mps' in l]
wrap = (t5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py').read_text()
deny = re.compile(re.search(r'DENY = re\.compile\(r"(.*)"\)', wrap).group(1))
rm = re.compile(re.search(r'RM = re\.compile\(r"(.*)"\)', wrap).group(1))
assert not deny.search(out), deny.search(out)
assert not rm.findall(out), rm.findall(out)
cand = (t5 / 'cl646_cl417_my_prelaunch/CL417_241_FORMAL_MY_RELEASE_CANDIDATE.sh').read_text()
assert not deny.search(cand) and not rm.findall(cand)
dst = pathlib.Path(__file__).resolve().parent / 'CL417_241_MY_PREFLIGHT_READONLY_r2.sh'
with dst.open('xb') as f:
    f.write(out.encode())
print('changed lines', sum(a != b for a, b in zip(text.splitlines(), out.splitlines())), 'of', len(text.splitlines()))
print(dst.name, hashlib.sha256(out.encode()).hexdigest())
