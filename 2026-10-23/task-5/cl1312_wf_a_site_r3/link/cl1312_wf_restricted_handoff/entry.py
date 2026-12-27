'''Only the two functions below are candidate parent entry points. No CLI.'''
from .bridge import Parent
from .custody import exchange,need

def move(authority,*,role,rx,tx):
    try:
        exchange(Parent(authority),role,rx,tx)
    except BaseException:
        raise SystemExit(41) from None

def seed_worker(authority,*,seed,r2,three,core,consumer,roster,model_identity,
                orders,primary,cuts,draws,independent,tolerance):
    try:
        from .use import one
        one(Parent(authority),seed=seed,r2=r2,three=three,core=core,consumer=consumer,
            roster=roster,model_identity=model_identity,orders=orders,primary=primary,
            cuts=cuts,draws=draws,independent=independent,tolerance=tolerance)
    except BaseException:
        raise SystemExit(41) from None
