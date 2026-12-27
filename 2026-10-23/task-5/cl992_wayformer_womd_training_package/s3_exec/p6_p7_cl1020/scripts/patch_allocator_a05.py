"""The later release names the allocator; its waiter starts first, its environment is checked, the release file comes last (as in the switch script)."""
from pathlib import Path
D = Path(__file__).resolve().parents[1]
t = (D / 'code/superseded/make_p7g_release_a04.py').read_text(encoding='utf-8')
def r(a, b):
    global t
    assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
r("ten positive sets' % ss,", "ten positive sets; allocator %s' % (ss, SITE['allocator'] or 'default'),")
r("""for path, data in (('{work}.json', '{cfg.hex()}'), ('{P7}/RELEASE/{name}', '{release.hex()}'), ('{P7}/RELEASE/{name}.sha256', '{side.hex()}')):
    open(path, 'xb').write(bytes.fromhex(data))
PY
( cd {P7}/RELEASE && sha256sum -c {name}.sha256 ) || exit 2
""", """open('{work}.json', 'xb').write(bytes.fromhex('{cfg.hex()}'))
PY
""")
r("""sleep 10
cat {work}/events.jsonl
""", """sleep 10
P=$({PY} -I -c "import json; print(json.loads(open('{work}/events.jsonl').readline())['pid'])")
tr '\\\\0' '\\\\n' < /proc/$P/environ | grep '^PYTORCH_CUDA_ALLOC_CONF=' > {work}.allocator
echo -n '{ALLOC.strip() and ALLOC.strip() + chr(92) + "n"}' | sed 's/\\\\\\\\n/\\\\n/' | cmp - {work}.allocator || {{ echo "STOP the waiter has another allocator setting; no release is placed"; exit 3; }}
{PY} -I -B - <<'PY'
for path, data in (('{P7}/RELEASE/{name}', '{release.hex()}'), ('{P7}/RELEASE/{name}.sha256', '{side.hex()}')):
    open(path, 'xb').write(bytes.fromhex(data))
PY
( cd {P7}/RELEASE && sha256sum -c {name}.sha256 ) || exit 2
sleep 2
cat {work}/events.jsonl
""")
# one plain line instead of the echo/sed construction above
a = t.index("tr '\\\\0' '\\\\n' < /proc/$P/environ"); b = t.index("{PY} -I -B - <<'PY'\nfor path, data in (('{P7}/RELEASE/")
t = t[:a] + """S=$(tr '\\\\0' '\\\\n' < /proc/$P/environ | grep '^PYTORCH_CUDA_ALLOC_CONF=')
if [ "$S" != "{ALLOC.strip()}" ]; then echo "STOP the waiter has another allocator setting; no release is placed: $S"; exit 3; fi
echo "ALLOCATOR ${{S:-default}}"
""" + t[b:]
(D / 'code/handover/make_p7g_release.py').write_bytes(t.encode())
