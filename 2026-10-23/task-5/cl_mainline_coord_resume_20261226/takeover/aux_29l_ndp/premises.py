"""Read only the expressly named local handoffs, original code, contracts and tool versions."""
from pathlib import Path
from hashlib import sha256
import re
D = Path(__file__).resolve().parent
B, T = D.parent, D.parents[2]
def check(label, observed, expected):
    print(label, "expected", expected, "observed", observed, flush=True)
    if observed != expected:
        raise ValueError(label)
def h(path):
    return sha256(path.read_bytes()).hexdigest()
def verify(prefix, main, claims):
    p, c = B/(prefix+".md"), B/Path(prefix).parent/("CLAIMS_"+Path(prefix).name+".txt")
    check(str(p.relative_to(T)), h(p), main)
    check(str(c.relative_to(T)), h(c), claims)
    doc=c.read_text("utf8").splitlines()
    check("after fill", doc[1], "draft sha256 after fill: "+main)
    check("last line", doc[-1], "RESULT: PASS")
    return dict((key,(T / path, digest)) for key,path,digest in
                re.findall(r'^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$', p.read_text("utf8"), re.M))
rec=verify("RECEIPT_AUX_28K_r2","af7014d38578c747a7ceea8d3ec8321b8ff21c32e8503ef8d1fe190586d74ec3","c1b6d567230fe2a77ea8861aa159a7b946cde0aa4cb22a1573bb0f81047d2ce3")
plan=verify("aux_np_28k/HANDOFF_NDP_28K",rec['3640'][1],"7112d3e00d301bd579cbc2e3179e6d4f6c0c0c532f44f80e3384264965413c12")
port=verify("aux_ndp_reuse_28k/HANDOFF_NDP_REUSE_28K",rec['3736'][1],rec['3737'][1])
for book, topics in [(rec,('146','1800')), (plan,('10','18','22','23')), (port,('05','06','07','08','15','16'))]:
    for key in topics:
        p,digest=book[key]
        check(str(p.relative_to(T)), h(p), digest)
s=T/'cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv'
check(s.name,h(s),'36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b')
for line in s.read_text('utf8').splitlines():
    name,digest=line.split()
    check(name,h(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),digest)
for name,digest in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),
                    ('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    check(name,h(T/'cl958_reviewer_tools_v6/r3'/name),digest)
print('STEP_ZERO_OK')
