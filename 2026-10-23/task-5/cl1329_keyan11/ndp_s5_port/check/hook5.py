"""PC only, research 11, 2026-12-22. Test-only hooks for pc_lane5.py --hook check/hook5.py:<name>.
Never part of a package.  Names:
  fault__<stage>   raise InjectedFault right after the lane records its first mark of <stage> (property 4)
  swap_target      the second group of bucket 1 gets the planted target of the third group (property 1 must-fail)"""


class InjectedFault(RuntimeError):
    pass


def _fault(stage_name):
    def hook(env, lanes5):
        need = lanes5.STAGES
        assert stage_name in need, stage_name
        orig = lanes5.Lane.stage

        def stage(self, g, name, seed):
            orig(self, g, name, seed)
            if name == stage_name:
                raise InjectedFault('injected')
        lanes5.Lane.stage = stage
    return hook


def swap_target(env, lanes5):
    from retained107.plants import Plants
    import s5_buckets_pc as B
    block = B.partition(env.engine)[1]
    victim, donor = block[1], block[2]
    orig = Plants.make

    def make(self, key):
        return orig(self, donor if key == victim else key)
    Plants.make = make


def __getattr__(name):
    if name.startswith('fault__'):
        return _fault(name[len('fault__'):])
    raise AttributeError(name)
