"""PC only. Research 11, HP07-a05. Derive the a05 synthetic three-seed driver from research 10's trio.py.
Counted insertions only; everything else is research 10's text.

Added coverage (synthetic data only):
  - the projection holder (Quiet) is opened in the run domain, fed the shared part and each seed's
    part before that seed's fork, sealed inside the real confirm_all_three_historical_checks;
  - each forked child asserts that it gave up its copy of the holder;
  - durable_pending_pc and close_projection_lifetime are called at the end;
  - HOLD variant: the second seed's part carries a value the codec refuses, the save must stop
    with a marker and the whole flow must still pass.
The text holds the placeholder @HOLD@ (True / False), filled by the flow builder.

usage: python -I -B derive_trio_01.py <T5>
"""
import hashlib
import sys
from pathlib import Path

T = Path(sys.argv[1])
D = Path(__file__).resolve().parent
H = lambda b: hashlib.sha256(b).hexdigest()
src = (T / 'cl1329_hp_origin/a05_synth/trio.py').read_bytes()
assert H(src).startswith('1226ca8d'), H(src)
s = src.decode('utf-8')


def edit(s, a, b):
    assert s.count(a) == 1, (s.count(a), a)
    return s.replace(a, b)


s = edit(s, "from cl1307_keyan10.hp.receipt import wire\n",
         "from cl1307_keyan10.hp.receipt import wire\n"
         "import time\n"
         "import numpy as np\n"
         "from types import MappingProxyType as F\n"
         "from cl1306_keyan10.auto.core.identity import DigestList\n"
         "from projection_vault import Quiet\n"
         "HOLD=@HOLD@\n")
s = edit(s, "def work(site,seed,remote):\n try:\n",
         "def work(site,seed,remote):\n try:\n"
         "  assert site.staging.state=='left' and site.staging.vfd is None and site.staging.stage is None\n")
s = edit(s, "def main():\n",
         "def stage_pack(seed):\n"
         " # same recipe as research 10's policy_restore.py: one common synthetic cache across seeds\n"
         " ws,a=c.make_inputs(c.SEEDS[0])\n"
         " for row,win in zip(c.ROSTER,ws):\n"
         "  assert row[0]==win.key\n"
         "  win.system=seed;win.rec=row[1];win.day=row[2]\n"
         "  win.single=F({k:np.frombuffer(v.tobytes(),v.dtype).reshape(v.shape) for k,v in win.single.items()})\n"
         "  win.kind=win.single['a_type']\n"
         "  for k in ('tensor_sha256','post_ids_sha256'):win.side[k]=DigestList(win.side[k],len(win.kind))\n"
         "  win.side=F(win.side);win.hist=F(win.hist)\n"
         " plans=c.preflight(seed,ws,a)\n"
         " pchecks=F({win.key:H(c.transport.encode(p[3])) for win,p in zip(ws,plans)})\n"
         " pin=ledger.pin(seed)\n"
         " return NS(windows=ws,pin=pin,header=F({'mock':seed}),grant=pin.grant,authorised_roster=c.ROSTER,\n"
         "  coefficients=F(a),f0_columns=tuple(range(36)),bound_f0_columns=tuple(range(36)),\n"
         "  companions=F({r.key:tuple(sorted(p[1])) for r,p in zip(ws,plans)})),pchecks\n"
         "def main():\n")
s = edit(s, " site.counter=ledger.Counter(site.fd)\n",
         " assert site.staging is None\n"
         " site.staging=Quiet(site.fd,hashlib.sha256(raw).hexdigest())\n"
         " assert site.staging.state=='open' and os.path.isdir(fd.BASE+'/projection')\n"
         " site.counter=ledger.Counter(site.fd)\n")
# 02: the loop body is indented by three spaces (01 searched for four and stopped before writing anything)
s = edit(s, "   data[seed],remote=socket.socketpair()\n",
         "   pack,pchecks=stage_pack(seed)\n"
         "   if seed==c.SEEDS[0]:site.staging.shared((b'synthetic',tuple(c.ROSTER),tuple(r+('sim',) for r in c.ROSTER)),pack.windows)\n"
         "   if HOLD and seed==c.SEEDS[1]:pack.header=F({'mock':object()})\n"
         "   site.staging.seed(seed,pack,pchecks)\n"
         "   print('projection step',seed,site.staging.state,flush=True)\n"
         "   data[seed],remote=socket.socketpair()\n")
s = edit(s, "  assert site.confirm_all_three_historical_checks() and site.device_clear()\n",
         "  assert site.confirm_all_three_historical_checks() and site.device_clear()\n"
         "  assert site.staging.state==('held' if HOLD else 'sealed') and bool(site.staging.receipt)==(not HOLD) and site.staging.vfd is None\n"
         "  print('projection after CPU close',site.staging.state,flush=True)\n")
s = edit(s, "  print('transport, reducer, terminal, aggregate PASS',len(paths),len(reports),[i['exit'] for i in site.completed.values()],flush=True)\n",
         "  print('transport, reducer, terminal, aggregate PASS',len(paths),len(reports),[i['exit'] for i in site.completed.values()],flush=True)\n"
         "  site.first_ns=time.time_ns()\n"
         "  assert site.durable_pending_pc() and site.close_projection_lifetime(sources.RUN)\n"
         "  print('durable pending record and lifetime close PASS',flush=True)\n"
         # 03: read the saved projection back through research 10's Restore and run the strict
         # preflight on the restored packs (same check as its policy_restore.py), save variant only
         "  if not HOLD:\n"
         "   from projection_vault import Restore,Codec\n"
         "   ident=hashlib.sha256(raw).hexdigest();closed=hashlib.sha256((Path(fd.BASE)/'cpu.closed').read_bytes()).hexdigest()\n"
         "   used=[]\n"
         "   def claim(*x):\n"
         "    assert x==(site.staging.receipt,ident,site.history,closed) and not used\n"
         "    used.append(1);return True\n"
         "   vfd=os.open(fd.BASE+'/projection',os.O_RDONLY|os.O_DIRECTORY)\n"
         "   st=Restore(vfd,Codec(DigestList),site.staging.receipt,ident,site.history,closed,claim)\n"
         "   st.shared(lambda x,y,z:[q[:3] for q in z])\n"
         "   for seed in c.SEEDS:\n"
         "    p,q=st.seed(seed,ledger.pin(seed),c.transport.encode)\n"
         "    plans=c.preflight(seed,p.windows,p.coefficients)\n"
         "    assert all(hashlib.sha256(c.transport.encode(v[3])).hexdigest()==q[w.key] for w,v in zip(p.windows,plans))\n"
         "    print('restore read-back',seed,'strict preflight on restored projection PASS',len(plans),sum(len(w.kind) for w in p.windows),flush=True)\n"
         "   os.close(vfd)\n")
for hold in ('True', 'False'):
    compile(s.replace('@HOLD@', hold), 'trio.py', 'exec')
assert s.count('@HOLD@') == 1
out = D / 'trio_k11_02.src'
with out.open('x', newline='', encoding='utf-8') as f:
    f.write(s)
print('trio.py', H(src), len(src))
print(out.name, H(s.encode('utf-8')), len(s.encode('utf-8')))
