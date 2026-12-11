"""Seed-process stages after items 1-8 (arms 13-14, item 12, noise items 9-10, N2). Each hook: prepare() on label-free
inputs before the provider exists, run(ctx) inside the single read."""


class ProjectionSignUnavailable:
    """The S1 module did not import: only that analysis fails (projection-sign registration 7.4)."""
    name = 'projection_sign'

    def prepare(self, seed, cfg, cache, metas):
        return {}

    def run(self, ctx):
        try:
            ctx['W'].json('seed/%d/PROJECTION_SIGN_FAILURE.json' % ctx['seed'],
                          {'analysis': 'projection_sign_S1', 'seed': ctx['seed'], 'status': 'failed',
                           'failure': {'stage': 'import', 'category': 'unexpected_failure'}}, 'GK')
        except Exception:
            pass


def default_hooks(cfg):
    stages = cfg.get('stages', [])
    hooks = []
    if 'item12' in stages:
        from .item12 import Item12Hook
        hooks.append(Item12Hook())
    if 'projection_sign' in stages:                                 # after item 12, whose donor draws it uses
        try:
            from .projection_sign import ProjectionSignHook
            hooks.append(ProjectionSignHook())
        except Exception:
            hooks.append(ProjectionSignUnavailable())
    if 'arms' in stages:
        from .arms import ArmsHook
        hooks.append(ArmsHook())
    if 'noise' in stages:
        from .noise import NoiseHook
        hooks.append(NoiseHook())
    return hooks
