"""One four-gate calculation, shared by deployment and pre-reservation."""
FLOOR = 4_000_000_000_000

class BudgetRejected(RuntimeError):
    pass

def integer(n, label):
    if type(n) is not int or n < 0:
        raise BudgetRejected('invalid nonnegative byte count: '+label)
    return n

def evaluate(sums, cfg, free, future_by_stage, next_by_stage):
    integer(free, 'free')
    if cfg['reserve_free_bytes'] != FLOOR:
        raise BudgetRejected('4 TB floor changed')
    budgets = cfg['budgets']
    if (set(future_by_stage) | set(next_by_stage)) - set(budgets):
        raise BudgetRejected('unknown forecast stage')
    for k,v in list(future_by_stage.items())+list(next_by_stage.items()): integer(v,k)
    inflight = integer(sums['unwritten'], 'unwritten')
    future, nxt = sum(future_by_stage.values()), sum(next_by_stage.values())
    gates = {'realtime': free-inflight-nxt >= FLOOR,
             'completion': free-inflight-future >= FLOOR}
    stages = {}
    for stage,b in budgets.items():
        committed = sum(integer(a['actual_allocated_bytes'], 'artifact') for a in sums['artifacts'] if a['stage']==stage)
        reserved = sum(integer(r['reserved_bytes'], 'reservation') for r in sums['reservations'] if r['stage']==stage and r['state'] in ('ACTIVE','HELD'))
        fixed, cap = integer(b['fixed_overhead_bytes'],'fixed'),integer(b['cap_bytes'],'cap')
        base = committed+reserved+fixed
        stages[stage] = {'committed':committed,'reserved':reserved,'fixed':fixed,'cap':cap,
          'future':future_by_stage.get(stage,0),'next':next_by_stage.get(stage,0),
          'completion_pass':base+future_by_stage.get(stage,0)<=cap,
          'next_pass':base+next_by_stage.get(stage,0)<=cap}
    passed = all(gates.values()) and all(s['completion_pass'] and s['next_pass'] for s in stages.values())
    return {'passed':passed,'free':free,'all_unique_unwritten':inflight,'future':future,'next':nxt,
      'projected_realtime_free':free-inflight-nxt,'projected_completion_free':free-inflight-future,
      'gates':gates,'stages':stages,'ledgers':sums.get('inventory',[])}

def require(result):
    if result.get('passed') is not True:
        raise BudgetRejected('four budget gates rejected: '+repr(result))
    return result

def deploy_boundary(preflight, write_deployment, payload):
    """The only write boundary: no callback runs until all four gates pass."""
    result = require(preflight())
    return write_deployment(payload, result)
