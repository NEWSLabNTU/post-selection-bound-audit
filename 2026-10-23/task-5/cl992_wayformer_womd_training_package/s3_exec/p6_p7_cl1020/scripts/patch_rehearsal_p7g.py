"""Driver of the p7g rehearsal: the old driver's stand-ins and helpers, then only the cases the change touches."""
from pathlib import Path
D = Path(__file__).resolve().parents[1]
t = (D / 'code/p7f_rehearsal/rehearse_p7f.py').read_text(encoding='utf-8')


def r(a, b, n=1):
    global t
    assert t.count(a) == n, (a, t.count(a))
    t = t.replace(a, b)


cut = t.index('ref_2mm = bump(')
tail = t[cut:]
t = t[:cut]
r('rehearse_p7f.py ROOT(new) CODE(p7f) CONFIG_DIR"""', 'rehearse_p7g.py ROOT(new) CODE(p7g) CONFIG_DIR CODE_OF_THE_INPUT_GATES(p7f) HANDOVER(folder)"""')
r('ROOT, CODE, CONFIGS = (Path(x) for x in sys.argv[1:4])', 'ROOT, CODE, CONFIGS, OLD, HAND = (Path(x) for x in sys.argv[1:6])')
r("H.save_cache(ROOT / 'cache'", "H.save_cache(ROOT / 'action_cache'")
r("action_cache=str(ROOT / 'cache')", "action_cache=str(ROOT / 'action_cache')")
r("        gap = GAP if b == SIZE else 0.\n        return dict(predicted_trajectory=self.a(x).view(b, 6, 60, 5) + gap, predicted_probability=self.m(x * .1))\n",
  "        gap, p = torch.zeros(60, 1), self.m(x * .1)\n        if b == SIZE:\n            gap[FROM:TO] = GAP\n            p = p.roll(ROLL, 1)\n"
  "        return dict(predicted_trajectory=self.a(x).view(b, 6, 60, 5) + gap, predicted_probability=p)\n")
r("def landing(name, seed=7, gap=0., size=0):", "def landing(name, seed=7, gap=0., size=0, steps=(0, 60), roll=0, config='configs/run.json'):")
r("MODEL.replace('GAP', repr(gap)).replace('SIZE', str(size)).encode()",
  "MODEL.replace('GAP', repr(gap)).replace('SIZE', str(size)).replace('FROM', str(steps[0])).replace('TO', str(steps[1])).replace('ROLL', str(roll)).encode()")
r("put(files / 'configs/run.json'", "put(files / config")
r("config='configs/run.json', config_sha256=by['configs/run.json']", "config=config, config_sha256=by[config]")
r("'RESULT FAIL'", "'RESULT FAIL'", 1)
waiter_part = tail[tail.index("def scene(tag, segments"):tail.index("def take_and_free(d):")]
end = tail[tail.index("for f in sorted(CODE.rglob('*.py')):"):]
new = (D / 'scripts/rehearsal_p7g_cases.py').read_text(encoding='utf-8')
assert new.count('#WAITER_PART#\n') == 1
(D / 'code/p7g_rehearsal/rehearse_p7g.py').write_bytes((t + new.replace('#WAITER_PART#\n', waiter_part) + end).encode())
