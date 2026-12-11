"""CL565 D item 1: build checks/s18_rederive_agents_v2b.py from checks/s18_rederive_agents_v1.py with the same two corrections that v2 was meant
to carry (reason: checks/s18_rederive_agents_v2.reason.txt).  v2 never compared anything: a Bash heredoc had collapsed its doubled backslash,
which made a line continuation a SyntaxError (records/s18_rederive_agents_2.txt).  This builder is written with the file tool, not a heredoc,
and it compiles the result before saving.  Items: the same 46, same names and meanings."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
t = (H / 'checks/s18_rederive_agents_v1.py').read_text(encoding='utf-8')
pairs = [
    ('"""CL555 section 5: re-derive,',
     '"""v2b (CL565 D1; reason: checks/s18_rederive_agents_v2.reason.txt; v2 did not compile).  CL555 section 5: re-derive,'),
    ("for k, v in mine.items():\n    a = re.search(r'^%s = (\\d+)' % k, alarm, re.M)\n",
     "for k, v in mine.items():\n"
     "    if k == 'STALE_DEFAULT':\n"
     "        a = re.search(r\"^    ap\\.add_argument\\('--stale', type=float, default=(\\d+)\\.0\\)$\", alarm, re.M)\n"
     "    else:\n"
     "        a = re.search(r'^%s = (\\d+)' % k, alarm, re.M)\n"),
    ("item('G the entry hashes each 0.h5 in check_read_binding (entry_samples.py:83, :120)', es[82].startswith('def check_read_binding') and \"0.h5\" in es[119], (es[82][:60], es[119][:100]))",
     "item('G the entry hashes each 0.h5 in check_read_binding (entry_samples.py:83, :120)', es[82].startswith('def check_read_binding')\n"
     "     and es[99].strip() == 'for root in roots:' and \"expected = os.path.join(root['h5_dir'], str(frozen.get('h5_name')))\" in es[113]\n"
     "     and 'sha256_file(expected)' in es[119], (es[99].strip(), es[113].strip()[:90], es[119].strip()[:60]))"),
]
for a, b in pairs:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, b)
compile(t, 'checks/s18_rederive_agents_v2b.py', 'exec')
with open(H / 'checks/s18_rederive_agents_v2b.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('GENERATED %s checks/s18_rederive_agents_v2b.py' % hashlib.sha256(t.encode('utf-8')).hexdigest())
