"""Supersedes site142/attach142.py for channel30 offer-before-prefix ordering. PC candidate peer of site241/attach241.py. No invocation or transport.
External WF-only verified_channel authenticates the unique grant, direction,
peer, phase, prefix, inventory, item13 and EOF before accepting/returning ACK.
Caller holds one-use lock, verifies original done/access/permit bindings, records
STOP on any failure and preserves private receipts. No PC plaintext.
"""
import split as s
import receive as rx
from census import require


def receive_history(ctx, channel):
    from return_bridge import project_in
    from wfledger import history
    from forward142 import lock_controls
    a = ctx.permit
    env = channel.checked_offer()
    rows = channel.checked_prefix()
    require(set(env) == {'pin', 'manifest', 'manifest_sha256', 'link', 'bytes'})
    pin, members = env['pin'], env['manifest']
    require(pin['comparison_sha256'] == a['accepted_comparison'])
    s.stage_link('project', 241, a['inventory_sha256'], rows,
                 {k: a['prior'][k] for k in s.PHASES[:2]})
    link = s.handoff_link(a['item13_sha256'], a['inventory_sha256'], 'project',
                          a['prior']['project'], pin, members, [])
    require(link == env['link'] == a['transfer_links']['project'])
    total = env['bytes']
    require(type(total) is int and 0 < total <= a['transfer_limit_bytes']['project'])

    def reconstruct(root, index):
        require(root == ctx.root)
        common = ctx.save('common_windows', [w['key'] for w in index['windows']])
        p = dict(common=common, windows=pin['windows'], cache_sha256=pin['cache_sha256'])
        return common, lock_controls(ctx, p)

    with channel.receive() as stream:
        p, ack = project_in(ctx.root, stream, pin=pin, cap=total, link=(link, env['link']),
                            manifest=members, manifest_pin=env['manifest_sha256'],
                            history=history, reconstruct=reconstruct)
    require(ack == dict(stage='project', link=link, manifest=env['manifest_sha256'],
                        files=len(members), bytes=total))
    ctx.save('project142', p)
    channel.send_ack(ack)
    return ack


def seed_offer(ctx, prior, stage):
    from wfledger.history import load_cache_index
    from forward142 import recheck_seed
    a = ctx.permit
    seed = int(stage[1:])
    # prior['project'] is the local, bound project142 projection. The raw 241
    # project done hash remains the authenticated a['prior']['project'].
    p, remote = prior['project'], prior[stage]
    require(p == ctx.output(ctx.root / 'project142.json'))
    require(p['comparison']['sha256'] == a['accepted_comparison'])
    ix = load_cache_index(ctx.root / 'cache', p['cache_sha256'])
    pin = s.project_pin(p, ix)
    links = []
    for k in s.PHASES[2:s.PHASES.index(stage)]:
        ack = ctx.read(a['transfer_acks'][k])
        require(ack['stage'] == k and ack['link'] == a['transfer_links'][k])
        if k == 'project':
            rx.accepted(ctx.root, k, ack)
            cache = s.cache_members(ix, p['cache_sha256'])
            require(ack['link'] == s.handoff_link(a['item13_sha256'], a['inventory_sha256'],
                                                  k, a['prior'][k], pin, cache, []))
        links.append(ack['link'])
    recheck_seed(ctx, seed, p, remote)
    pins, members = rx.seed_evidence(ctx.root, seed, ix, p['cache_sha256'])
    done = a['prior'][stage]
    link = s.handoff_link(a['item13_sha256'], a['inventory_sha256'], stage,
                          done, pin, members, links)
    require(link == a['transfer_links'][stage])
    total = sum((ctx.root / name).stat().st_size for name in members)
    require(0 < total <= a['transfer_limit_bytes'][stage])
    return dict(done=done, pins=pins, remote=remote, manifest=members,
                manifest_sha256=s.canonical_hash(members), link=link), total


def exchange(ctx, prior, channel, stage):
    """Inside authority.verified_channel(ctx, inventory_sha, permit_sha) only."""
    from forward142 import PIN142
    a = ctx.permit
    require(stage in s.PHASES[2:6] and a['attempt'] == 1 and a['truth_join'] is False)
    require(ctx.config['host'] == PIN142['host'] and ctx.config['mig_uuid'] == PIN142['mig_uuid'])
    prefix = s.PHASES[:s.PHASES.index(stage)+1]
    require(set(prior) == set(a['prior']) == set(prefix))
    require(a['accepted_comparison'] == prior['compare']['comparison']['sha256'])
    if stage == 'project':
        require(a['phase'] == 'receive_history')
        return receive_history(ctx, channel)
    require(a['phase'] == 'send_' + stage)
    env, total = seed_offer(ctx, prior, stage)
    with channel.send(env) as stream:
        rx.frame(ctx.root, stream, stage, env['manifest'])
    ack = channel.checked_ack()
    require(ack == dict(stage=stage, link=env['link'], manifest=env['manifest_sha256'],
                        files=len(env['manifest']), bytes=total))
    return ack
