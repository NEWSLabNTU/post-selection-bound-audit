"""In-memory link for feed29.Once and staged.seed_stage. No source or release.

Use the identical authenticated bundle and handoff30.binding at the original
custodian. Before claim_inputs_once, supply formal() as the F channel stream,
certificate() as the C channel stream and orders() as staged's order_c.
Each input is a lazy iterator over pairs of already verified windows.
The parent owns the one-shot right, including deferring C until F passes.
"""
from .order_view import project, require


class Pair:
    def __init__(self, binding, sealed):
        self.binding = binding
        self.z = sealed['order']
        require(binding.seed == self.z['seed'])
        require(self.z['precision'] == 'highest' and self.z['release'] is False)
        require((binding.F, binding.C) == (sealed['main']['formal'], sealed['main']['certificate']))
        require((binding.O, binding.O_CERT) == (self.z['O']['closed'], self.z['O_CERT']['closed']))
        self.spent = set()
        self.pending = None
        self.formal_exhausted = False
        self.done = False

    def once(self, name):
        require(name not in self.spent)
        self.spent.add(name)

    def rows(self, arm, source):
        self.once(arm)
        n = actions = orders = 0
        for fields, native_side, side, arrays in source:
            require(len(fields) == (4 if arm == 'F' else 2))
            m = fields[0]
            require(n < self.binding.counts[0] and len(m.physical) == native_side['n_actions'])
            require(side['checkpoint_sha256'] == self.z['checkpoint'])
            value = project(arm, self.binding.seed, m, native_side, side, arrays)
            n += 1
            actions += len(m.physical)
            orders += side['n_actions']
            yield fields, value
        require((n, actions, orders) == tuple(self.binding.counts))

    def formal(self, source):
        for fields, value in self.rows('F', source):
            yield (*fields, value)
        self.formal_exhausted = True

    def certificate(self, source):
        require(self.formal_exhausted)
        for fields, value in self.rows('C', source):
            self.pending = value
            yield tuple(fields)
            require(self.pending is None)
        self.done = True

    def orders(self):
        # Each C yield has exactly one O_CERT. Never prefetch the next window.
        self.once('O_CERT')
        while not self.done:
            require(self.pending is not None)
            value, self.pending = self.pending, None
            yield value
