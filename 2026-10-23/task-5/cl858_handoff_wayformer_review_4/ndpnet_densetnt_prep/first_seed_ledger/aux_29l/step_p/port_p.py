"""NDPNet A24. Supply independently bound projections in memory. No loader."""
import a24_m as api


def project(head, seed, route, w, actions, errors=None, choice=None):
    """actions: structure() tags. Each column: (own stamp, own rows, payload).
    Selection payload: (maxdisp, reps, first_row). The top1 route accepts
    the already authorized coordinates instead. Never infer a missing route.
    """
    pos = api.physical('NDPNet', w)
    n, l = w.occupied, w.outside
    api.need(type(actions) is list and len(actions) == w.action_count
             and all(type(tag) is list for tag in actions), 'nd-structure')
    layout = (('S0',),) + (('D',),)*n + tuple(
        ('R', 1+q//l, q%l) for q in range(n*l)) + (('O',),)*n
    api.need(api.same(tuple(map(tuple, actions)), layout), 'nd-physical-order')
    if not w.eligible:
        api.need(errors is None and choice is None, 'inactive-data')
        return api.Row(w)
    stamp = (head.batch, 'NDPNet', head.version, seed, w.key, w.fold, w.menu_ref)
    for col in (errors, choice):
        api.need(type(col) is tuple and len(col) == 3 and api.same(col[0], stamp)
                 and api.same(col[1], pos), 'nd-projection')
    if route == 'columns':
        first, reps, physical_first = choice[2]
        kind, value = 'selection', api.Selection(first, tuple(reps), physical_first)
    else:
        api.need(route == 'top1', 'nd-route')
        kind, value = 'top1_m', choice[2]
    return api.Row(w, api.Field(errors[0], errors[1], 'error_mm', errors[2]),
                   api.Field(choice[0], choice[1], kind, value))


def ndpnet(expected, source, scope, packets):
    """Preserve all seed packets. The common consumer checks draws and scores."""
    def rows(seed, records):
        for record in records:
            yield project(source, seed, scope.route, *record)
    return api.ndpnet(expected, source, scope, (
        (seed, gate, rows(seed, records)) for seed, gate, records in packets))
