"""Own draft edit (not yet run, deployed or digested): move config loading into main() and add cap_after_s."""
from pathlib import Path
D = Path(__file__).resolve().parents[1] / 'server_waiter'
jobs = {
 'handoff118_08.py': [
  ("CFG_PATH = Path(sys.argv[1]).resolve()\nCFG = json.loads(CFG_PATH.read_text())\nLOG = open(CFG['log'], 'x', buffering=1)\n",
   "CFG_PATH, CFG, LOG = None, {}, None\n"),
  ("def main():\n    cap = datetime.datetime.fromisoformat(CFG['cap'])\n",
   "def main():\n    global CFG_PATH, CFG, LOG\n    CFG_PATH = Path(sys.argv[1]).resolve()\n    CFG = json.loads(CFG_PATH.read_text())\n"
   "    LOG = open(CFG['log'], 'x', buffering=1)\n"
   "    cap = (now() + datetime.timedelta(seconds=CFG['cap_after_s'])) if 'cap_after_s' in CFG else datetime.datetime.fromisoformat(CFG['cap'])\n"),
  ("    except BaseException:\n        put('TRACEBACK', traceback.format_exc().replace('\\n', ' | '))\n        done(1, 'ERROR')\n",
   "    except BaseException:\n        if LOG is None:\n            raise\n        put('TRACEBACK', traceback.format_exc().replace('\\n', ' | '))\n        done(1, 'ERROR')\n"),
 ],
 'chain133_08.py': [
  ("CFG_PATH = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None\nCFG = json.loads(CFG_PATH.read_text()) if CFG_PATH else {}\nLOG = None\n",
   "CFG_PATH, CFG, LOG = None, {}, None\n"),
  ("def main():\n    global LOG\n    cfg = CFG\n    LOG = open(cfg['log'], 'x', buffering=1)\n    cap = datetime.datetime.fromisoformat(cfg['cap'])\n",
   "def main():\n    global CFG_PATH, CFG, LOG\n    CFG_PATH = Path(sys.argv[1]).resolve()\n    CFG = cfg = json.loads(CFG_PATH.read_text())\n"
   "    LOG = open(cfg['log'], 'x', buffering=1)\n"
   "    cap = (now() + datetime.timedelta(seconds=cfg['cap_after_s'])) if 'cap_after_s' in cfg else datetime.datetime.fromisoformat(cfg['cap'])\n"),
 ],
}
for name, subs in jobs.items():
    p = D / name; t = p.read_text(encoding='utf-8')
    for o, n in subs:
        assert t.count(o) == 1, (name, o[:60])
        t = t.replace(o, n)
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print('edited', name)
