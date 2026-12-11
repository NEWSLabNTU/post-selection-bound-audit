"""CL135 step 5: summarise s5_speed.json by component / batch size / L stratum and extrapolate [estimate].
Timing numbers only; no model output is read.  Stratum assignment of all dev windows follows the 7a rule
(L>=1 windows sorted by (L, window_id UTF-8), divmod into 4 consecutive strata); L=0 windows (S0 + deletions only)
are given the stratum-0 rate - an assumption, stated in the output."""
import csv
import json
import sys

K = 14


def main(speed_json, lw_csv, cache_csv, out_json):
    sp = json.load(open(speed_json, encoding='utf-8'))
    occ = {r['window_id']: int(r['n_occ']) for r in csv.DictReader(open(cache_csv, encoding='utf-8'))}
    lw = list(csv.DictReader(open(lw_csv, encoding='utf-8')))
    legal = sorted((r for r in lw if int(r['L_w']) >= 1), key=lambda r: (int(r['L_w']), r['window_id'].encode('utf-8')))
    base, rem = divmod(len(legal), 4)
    stratum, cur = {}, 0
    for s in range(4):
        size = base + (1 if s < rem else 0)
        for r in legal[cur:cur + size]:
            stratum[r['window_id']] = s
        cur += size
    actions = {r['window_id']: 1 + occ[r['window_id']] + K * int(r['L_w']) for r in lw}
    out = {'batch_sizes': [], 'assumption': 'L_w=0 windows use the stratum-0 rate; dev total uses the engine count sum(1+n_occ+K*L_w)'}
    for res in sp['results']:
        if res.get('oom'):
            out['batch_sizes'].append({'batch_size': res['batch_size'], 'oom': True})
            continue
        ws = res['windows']
        tot = {k: sum(w[k] for w in ws) for k in ('read_s', 'build_check_s', 'forward_s', 'write_s', 'total_s', 'forwards')}
        per = {}
        for s in range(4):
            x = [w for w in ws if w['stratum'] == s]
            f, t = sum(w['forwards'] for w in x), sum(w['total_s'] for w in x)
            per[s] = {'windows': len(x), 'forwards': f, 'total_s': t, 'forwards_per_s': f / t,
                      'forward_only_per_s': f / sum(w['forward_s'] for w in x)}
        eta = sum(actions[w] / per[stratum.get(w, 0)]['forwards_per_s'] for w in actions)
        out['batch_sizes'].append({
            'batch_size': res['batch_size'], 'oom': False, 'peak_mem_allocated': res['peak_mem_allocated'],
            'peak_mem_reserved': res['peak_mem_reserved'], 'component_seconds': {k: tot[k] for k in ('read_s', 'build_check_s', 'forward_s', 'write_s', 'total_s')},
            'component_share': {k: tot[k] / tot['total_s'] for k in ('read_s', 'build_check_s', 'forward_s', 'write_s')},
            'forwards': tot['forwards'], 'overall_forwards_per_s': tot['forwards'] / tot['total_s'], 'per_stratum': per,
            'dev_total_actions': sum(actions.values()), 'dev_eta_hours_estimate': eta / 3600.0})
    recs = {}
    for r in lw:
        recs.setdefault(r['recording_id'], 0)
        recs[r['recording_id']] += actions[r['window_id']]
    mean_rec = sum(recs.values()) / len(recs)
    out['confirmation'] = {'assumption': 'confirmation = 243 recordings (one per vehicle-day); actions per recording = dev mean over 146 recordings; '
                                         'rate = overall rate at the batch size; the real counts are unknown before 7b',
                           'mean_actions_per_dev_recording': mean_rec, 'actions_estimate': mean_rec * 243,
                           'hours_estimate_by_batch': {b['batch_size']: mean_rec * 243 / b['overall_forwards_per_s'] / 3600.0
                                                       for b in out['batch_sizes'] if not b['oom']}}
    json.dump(out, open(out_json, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    for b in out['batch_sizes']:
        if b['oom']:
            print('bs', b['batch_size'], 'OOM')
            continue
        print('bs %d  overall %.0f fwd/s  peak alloc %.2f GB  share read %.3f build %.3f fwd %.3f write %.3f  dev ETA %.2f h' % (
            b['batch_size'], b['overall_forwards_per_s'], b['peak_mem_allocated'] / 1e9, b['component_share']['read_s'],
            b['component_share']['build_check_s'], b['component_share']['forward_s'], b['component_share']['write_s'], b['dev_eta_hours_estimate']))
        print('     per stratum fwd/s', [round(b['per_stratum'][s]['forwards_per_s']) for s in range(4)],
              'forward-only', [round(b['per_stratum'][s]['forward_only_per_s']) for s in range(4)])
    print('confirmation', json.dumps(out['confirmation']['hours_estimate_by_batch']), 'actions %.0f' % out['confirmation']['actions_estimate'])


if __name__ == '__main__':
    main(*sys.argv[1:5])
