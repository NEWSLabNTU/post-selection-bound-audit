"""On the PC: the scripts of release CL1058's two preparations.  Nothing is sent or run here.
make_cl1058.py let_go OUT_DIR SS ATTEMPT [SITE_JSON]                  seed 06's chain goes on after seed SS's main segments failed (F-1)
make_cl1058.py later OUT_DIR SS P6_MANIFEST CHAIN_BEFORE [SITE_JSON]  zero gates and positive sets of seed SS after the waiter folder CHAIN_BEFORE completed (Z)
Both use make_main_first.py (released, unchanged) for paths, package and tmux start; another program takes the place of card_step.py in the start command."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_main_first as M  # noqa: E402
K = M.K


def with_program(name, made):
    cfg, script = made
    old, new = b'/card_step.py ', b'/' + name.encode() + b' '
    assert script.count(old) == 1
    return cfg, script.replace(old, new).replace(b'one step of dispatch CL1038', b'one step prepared under release CL1058')


def let_go(s, ss, attempt):
    p7, name = s['p7'], 's%s_main_first_failed_let_go_a%d' % (ss, int(attempt))
    programs = [['%s/waiter_s%s' % (p7, ss), 'waiter.py', '%s/RELEASE/RELEASE_P7_S%s.json' % (p7, ss)], ['%s/handover_s%s_main' % (p7, ss), 'handover.py', None],
                ['%s/waiter_s%s_main' % (p7, ss), 'waiter.py', '%s/RELEASE/RELEASE_P7_S%s_MAIN.json' % (p7, ss)]]
    cfg, script = with_program('let_go.py', M.step(s, name, dict(step='let_go', aside=s['chain_release'] + '.held_for_s' + ss, before='%s/s%s_main_first_2_start' % (p7, ss), programs=programs),
                                                   [('let_go.py', (HERE / 'let_go.py').read_bytes())]))
    return {'STEP_LET_GO.json': cfg, 'step_failed_let_go_241.sh': script}


def later(s, ss, manifest, chain_before):
    p7, number, name = s['p7'], 20261000 + int(ss), 's%s_noise_from_ledger' % ss
    assert json.loads(manifest)['seed'] == number and ss != '06'
    pkg, place, tool = '%s/%s_package' % (p7, name), '%s/s%s_' % (s['sets'] or p7 + '/sets', ss), (HERE / 'make_later_release.py').read_bytes()
    old = json.loads(K.config('waiter_s%s' % ss, s['allocator']))       # seed 06's hand-over config: context, margin, digest of the gates' code
    config = dict(step='later', p7=p7, ss=ss, seed=number, main_step='%s/s%s_main_first_2_start' % (p7, ss), reference=place + 'reference_xy30', ledger=place + 'full_actions',
                  input_gates=p7 + '/sets/input_gates', input_gates_code_sha256=s['gates_code'] or old['input_gates_code_sha256'], tool=pkg + '/make_later_release.py', tool_sha256=M.sha(tool),
                  p6_manifest='%s/s%s/MANIFEST.json' % (s['p6'], ss), p6_manifest_sha256=M.sha(manifest), fit_exit=s['fit_exit'], context_mib=old['context_mib'], margin_mib=old['margin_mib'],
                  site=pkg + '/SITE.json', release_out='%s/%s/release' % (p7, name), later_waiter='%s/waiter_s%s_later' % (p7, ss))
    files = [('later_step.py', (HERE / 'later_step.py').read_bytes()), ('handover.py', (K.T / 'handover.py').read_bytes()), ('make_later_release.py', tool),
             ('SITE.json', M.dumps(dict(s['tool'], allocator=s['allocator'], **({'sets': s['sets']} if s['sets'] else {}))))]
    where = dict(s, chain='%s/%s' % (p7, chain_before))
    cfg, script = with_program('later_step.py', M.step(where, name, config, files, refused=[config['later_waiter'], config['later_waiter'] + '.json', '%s/RELEASE/RELEASE_P7_S%s_LATER.json' % (p7, ss),
                                                                                            *[place + n for n in ('zero_gates', 'N1_a0')]]))
    return {'STEP_LATER.json': cfg, 'step_later_241.sh': script}


def build(kind, args, change=None):
    s = dict(M.SITE, **(change or {}))
    assert set(s) == set(M.SITE)
    return let_go(s, *args) if kind == 'let_go' else later(s, args[0], Path(args[1]).read_bytes(), args[2])


if __name__ == '__main__':
    kind, target, args = sys.argv[1], Path(sys.argv[2]), sys.argv[3:]
    count = dict(let_go=2, later=3)[kind]
    files = build(kind, args[:count], json.loads(Path(args[count]).read_bytes()) if len(args) == count + 1 else None)
    target.mkdir(parents=True)
    for n, b in files.items():
        with (target / n).open('xb') as handle:
            handle.write(b)
        print(M.sha(b), len(b), n)
