"""Internal NDPNet T1 recipient only. No source access, activation, I/O or K6.
Pass bind(...) as the last argument to the existing same_pass.k31 once, in
the authorized reader process. The original runtime owns both destinations.
"""
import re
import paper1309
import paper23
import paper29

def bind(runtime, pin, primary, supplement):
    need = paper23.require
    need(runtime.scope == 'T1' and re.fullmatch('[0-9a-f]{64}', pin))
    sink = runtime.paper_summary
    need(isinstance(sink, paper1309.PaperSummary))
    need((sink.model, sink.pin) == ('NDPNet', pin))
    need(callable(primary) and callable(supplement))
    receiver = paper23.T1Receiver(pin, 'NDPNet', primary)
    finish = paper29.ndp_finish(runtime, receiver, supplement)

    def receive(model, passing, rows):
        need(runtime.paper_summary is sink and not receiver.used and sink.table is not None)
        need(model == sink.table.model == 'NDPNet' and rows is sink.rows)
        need(passing == sink.table.passing and sink.table.view == 'F0-29' and sink.table.units == 'mm')
        keys = [('seed', (s,)) for s in passing]
        if len(passing) >= 2:
            keys.append(('joint', passing))
        expected = [(group, members, field) for group, members in keys
                    for field, _ in paper1309.COLUMNS]
        need([(r[4], r[5], r[7]) for r in rows] == expected)
        need(all((r[0], r[2], r[3]) == (model, 'F0-29', 'mm') for r in rows))
        if getattr(sink, 'side21_error', None):
            need(primary('T1', pin, model, passing, rows) is True)
            raise ValueError('NDPNet supplement unavailable after primary acceptance')
        return finish(model, passing, rows)
    return receive
