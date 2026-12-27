"""Rehearsal module: one of the three supplementary analyses of seed 06 fails at the same window every time, as a fault that lies in the data would."""


def files(doc, step):
    if step == 'seed_20261006':
        import endpoint40, profile39, staged_r10
        right = endpoint40.window

        def window(m, a, y):
            if m.sid == doc['rehearsal']['args']['sid']:
                raise ValueError('made-up, lasting')
            return right(m, a, y)
        endpoint40.window = window
    return None
