"""CL1329 candidate r2. DenseTNT T1 receiver that carries the executed-window fields to
the final table. Wraps the original t1_receiver24 unchanged: the primary table, its
checks and the 18 original supplement columns come from that module. No provider or
approval. Same logic as ..\\t1_receiver29.py; it now joins through paper29 r2.
The original module accepts DenseTNT only. NDPNet goes through paper29.ndp_finish.
"""
import paper29
import t1_receiver24 as base


def receiver(reading, approval, original):
    held = {}

    class Final:
        # Everything except the last hand-over goes to the authenticated registrar as before.
        def __getattr__(self, name):
            return getattr(original, name)

        def receive_supplement_once(self, pin, text):
            base.need('side' in held)
            return original.receive_supplement_once(
                pin, paper29.safe(text, reading['model'], held.pop('side')))

    inner = base.receiver(reading, approval, Final())

    def accept(scope, config, model, passing, rows, side):
        base.need(not held)
        held['side'] = side
        return inner(scope, config, model, passing, rows, side)
    return accept
