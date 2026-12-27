"""Byte accounting for HP07. No discovery, device query, imports of guest code
or fallback budgets. References are partial sizing terms, not peak evidence.
All ten submitted totals and three simultaneous CPU totals need real upper
bounds. Do not add the reference column again to those inclusive totals.
"""
SEEDS=('6','7','8')
BASE=74832956439
W=4817
A=4081
N=3139908
FRAME=5*30*2*8
FULL_ROW=(6*60*5+6)*4
# Name, explicit sizing reference, what it measures, missing dimensions.
# Numeric values below describe source-level payloads, not live allocations.
TERMS=(
 ('models_cpu',None,'one model at a time',
  'max over seeds of resident model plus checkpoint buffer, decoded tensors and load copies'),
 ('cpu_scratch',2*128*FULL_ROW,'one paired 128-row output block',
  'actions, host feed and tags, tail buffers, copies, allocator scratch'),
 ('ipc_extra',3*32*(W+1),'three CPU replies including identity',
  'kernel socket buffers, framing copies and control descriptors above existing pipe reserve'),
 ('unpack_peak',41292947,'largest encoded A1 member, already in package proxy',
  'max concurrent raw shard, zip workspace, decoded member, immutable copy and parsed sidecar excess'),
 ('libs_and_sandbox',None,'one outer and guest parent, three CPU children, one active CUDA worker',
  'unique resident library pages, interpreter heaps, private tmpfs and namespace costs'),
 ('features_policy',2*((6*W+A)*60*8+A*36*8),'two policy array scenarios, including feature columns',
  'peak incremental feature arrays, selections, masks and temporaries after base overlap'),
 ('plan_objects',3*W,'plan tuples (count only)',
  'per-window dicts, tuples, arrays and metadata above packed payloads'),
 ('digest_work',3*W*64,'historical reply hex payload, before object overhead',
  'digest temporaries, hex conversion, retained maps and occurrence sets beyond packed digests'),
 ('parent_recompute',3*W*5*30,'frame certificate integers (count only)',
  'one comparison at a time, Python ints and tuples over packed certificate, Fraction cells and audit maps'),
 ('other_and_reserve',455191776,'prior full-index buffering allowance if needed',
  'page tables, journal and observer parsing, unassigned transients and explicit reserve'))
CPU_DETAIL=('private_pages','H_numeric','H_actions','H_objects')
# H_numeric includes per-window float32 gather + float64 conversion, scores,
# regression and scratch. Avoid charging the packed final trajectories twice.
def overlap(max_window_actions):
    if type(max_window_actions) is not int or not 1<=max_window_actions<=N:
        raise ValueError('unknown menu bound')
    arrays=(6*W+A)*60*8+A*36*8
    gather=max_window_actions*(30*2*(4+8)+8)
    # A prior iteration can retain its float64 Y while the next is computed.
    # Maximize 728*current + 480*previous subject to the seed total.
    # The variable with the larger coefficient receives capacity first.
    previous=min(max_window_actions,N-max_window_actions)*30*2*8
    return dict(policy_arrays=arrays,gather=gather,previous_Y=previous,
                three_numeric_scenario=3*(arrays+gather+previous))

def positive(n):
    if type(n) is not int or n<=0: raise ValueError('unresolved byte bound')
    return n

def effective(remaining):
    # Each axis includes its actual physical/available limit. Exclude a
    # nonbinding cap only after determining it is inapplicable or unlimited.
    if not isinstance(remaining,dict) or not remaining:
        raise ValueError('missing limit')
    return min(positive(x) for x in remaining.values())

def compute(o,activation,planned,cpu,allowance,gpu,limits):
    """Pure pre-P calculation. limits carry remaining bytes after other usage.
    Process limits are residual room for the private phase, after inherited
    address space, mappings, concurrent runtime and per-process commitments.
    """
    if set(cpu)!=set(SEEDS) or set(limits)!={'ram','gpu','disk','process'}:
        raise ValueError('incomplete inputs')
    if set(limits['process'])!=set(SEEDS):
        raise ValueError('process limits')
    cpu_h={}
    for s in SEEDS:
        if set(cpu[s])!=set(CPU_DETAIL): raise ValueError('incomplete CPU overlap')
        cpu_h[s]=sum(positive(x) for x in cpu[s].values())
    budget=dict(planned=planned,cpu_h=cpu_h,process_allowance=allowance,gpu=gpu)
    quota=dict(memory_headroom=effective(limits['ram']),gpu_headroom=effective(limits['gpu']),
               disk_headroom=effective(limits['disk']),
               process_headroom={s:effective(limits['process'][s]) for s in SEEDS})
    margins=activation.capacity(o,budget,quota)
    return budget,quota,margins
