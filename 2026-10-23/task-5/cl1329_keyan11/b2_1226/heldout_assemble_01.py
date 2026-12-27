"""Can the AutoBot nuPlan held-out own native error mean (registered weighting) be taken from the two summaries named
by the second note 3c907ee3 section 2 item 1?  (research 11, 2026-12-26; PC only).  Prints window counts and key names
only; no error value is printed.
For each seed and each of the two stratifications (P_diff, actual_J) of difficulty.json: the window count of the 15
cells, the L0 windows excluded, the unavailable count where present, and every entry (cell, margin, or other) whose
J_native window count equals the total (cells + L0_excluded + unavailable): such an entry would be the all-window mean.
For o11_totals.json: the quantity names per system and their window counts.
usage: python -I -B heldout_assemble_01.py <difficulty.json> <o11_totals.json>"""
import hashlib
import json
import sys


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def entries(block):
    for grp in ('cells', 'margins'):
        for name, v in block.get(grp, {}).items():
            yield grp, name, v


def main(pd, po):
    print('FILE difficulty.json', sha(pd))
    print('FILE o11_totals.json', sha(po))
    d = json.load(open(pd, encoding='utf-8'))
    print('TOP', ','.join(sorted(d)))
    print('NOTE_KEY note_actual_J type', type(d.get('note_actual_J')).__name__,
          'chars', len(d['note_actual_J']) if isinstance(d.get('note_actual_J'), str) else 'NA')
    for strat in ('P_diff', 'actual_J'):
        for seed in ('20261006', '20261007', '20261008'):
            b = d[strat][seed]
            cw = sum(int(v['counts']['windows']) for v in b['cells'].values())
            l0 = int(b.get('L0_excluded', 0))
            un = int(b.get('unavailable', 0)) if isinstance(b.get('unavailable', 0), int) else 0
            tot = cw + l0 + un
            hits = [(g, n) for g, n, v in entries(b)
                    if isinstance(v, dict) and 'J_native' in v and int(v['J_native']['windows']) == tot]
            jn = [(g, n) for g, n, v in entries(b) if isinstance(v, dict) and 'J_native' in v]
            mw = sorted(int(v['J_native']['windows']) for g, n, v in entries(b)
                        if g == 'margins' and isinstance(v, dict) and 'J_native' in v)
            print('STRAT %s %s cells=%d cell_windows=%d L0_excluded=%d unavailable=%d total=%d J_native_entries=%d '
                  'margin_windows=%s all_window_entries=%d keys=%s' % (
                      strat, seed, len(b['cells']), cw, l0, un, tot, len(jn), mw, len(hits),
                      ','.join(sorted(k for k in b if k not in ('cells', 'margins')))))
        avg = d[strat].get('average_same_name_cells', {})
        print('AVG %s names=%d all_names=%s' % (strat, len(avg), ','.join(sorted(avg))[:400]))
    o = json.load(open(po, encoding='utf-8'))
    print('O11 top', ','.join(sorted(o)), 'average_names', ','.join(sorted(o['average'])))
    for seed, v in sorted(o['systems'].items()):
        print('O11', seed, ' '.join('%s:windows=%d,days=%d' % (k.replace(' ', ''), x['windows'], x['days'])
                                     for k, x in sorted(v.items())))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
