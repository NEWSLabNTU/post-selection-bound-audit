"""Members with a change, exit record renewed: what check_extra36 and check_statistics31 say."""
from common3 import *
root, fs = SEALED / 'jointA/aggregate', [SEALED / x for x in ('s06', 's07', 's08')]
W = [round(1000. + 7.3 * i, 1) for i in range(d.n)]
k = 0
def variant(name, member, change):
    global k
    r = rebuilt(root, 'b2_%02d' % k, {member: change}); k += 1
    c, b, h, st = judge(r, fs)
    print('extra %d statistics %d | %s | %s %s' % (c, st[0], name, b[:2], st[1][:2]), flush=True)
B = lambda x: x['beside_the_tables']
print('names in certificate_pairs', {q: sorted(v) if isinstance(v, dict) else v for q, v in B(J(root / N['statistics']))['certificate_pairs'].items()})
variant('unchanged', 'statistics', lambda x: None)
def pairs(x):
    p = B(x)['certificate_pairs']; p['20261006'], p['20261007'] = p['20261007'], p['20261006']
variant('statistics: certificate_pairs of seeds 06 and 07 exchanged', 'statistics', pairs)
def zero(x):
    c = B(x)['certificate_pairs']['joint']['W2']; c['C_minus_F'] = [0., 0., 0.]
variant('statistics: joint C_minus_F of W2 set to zero', 'statistics', zero)
variant('statistics: certificate_pairs of one seed gone', 'statistics', lambda x: B(x)['certificate_pairs'].pop('20261007'))
variant('statistics: item 12a keeps one ratio of six', 'statistics', lambda x: B(x).update(item_12a={'swap|donor': B(x)['item_12a']['swap|donor']}))
variant('statistics: mean of ratios changed', 'statistics', lambda x: B(x)['item_12a']['swap|donor'].update(mean_of_ratios=0.123))
variant('statistics: threshold changed', 'statistics', lambda x: B(x).update(threshold=[[20261006, 20261007, 20261008], 99., 20261007, 99.]))
variant('statistics: certificate_received empty', 'statistics', lambda x: B(x).update(certificate_received=[]))
variant('statistics: passers changed', 'statistics', lambda x: B(x).update(passers=[20261006]))
variant('projection: final_list_sha256 changed', 'projection', lambda x: x.update(final_list_sha256='f' * 64))
variant('projection: records hold one value per window as a text', 'projection', lambda x: x.update(records={'20261006': {'F_projection': ' '.join(map(str, W))}}))
variant('endpoint: records hold one value per window as 5 lists of 5', 'endpoint', lambda x: x.update(records={'20261006': {'F_endpoint': [W[i:i + 5] for i in range(0, 25, 5)]}}))
variant('profile: records gone', 'profile', lambda x: x.update(records={}))
variant('projection: a passer named as failed in records', 'projection', lambda x: x.update(records={'20261006': {'F_projection': 'OSError'}}))
