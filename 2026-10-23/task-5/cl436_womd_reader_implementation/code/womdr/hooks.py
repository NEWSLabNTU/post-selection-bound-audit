"""Seed-process stages after items 1-8 (arms 13-14, item 12, noise items 9-10, N2). Each hook: prepare() on label-free
inputs before the provider exists, run(ctx) inside the single read."""


def default_hooks(cfg):
    stages = cfg.get('stages', [])
    hooks = []
    if 'item12' in stages:
        from .item12 import Item12Hook
        hooks.append(Item12Hook())
    if 'arms' in stages:
        from .arms import ArmsHook
        hooks.append(ArmsHook())
    if 'noise' in stages:
        from .noise import NoiseHook
        hooks.append(NoiseHook())
    return hooks
