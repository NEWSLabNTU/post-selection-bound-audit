"""Loss-hit identity using reference CL474 rates and independent integer observations."""
from copy import deepcopy
from fractions import Fraction


def run(reference_seed, point):
    ref = reference_seed["metrics"]["min6"]["delete"]["sign"]["1"]["all"]
    n,h,m = ref["actions"],ref["action"]["hit"],ref["action"]["majority"]
    hits,major = round(n*h),round(n*m)
    candidates = (major,n-major)
    def exact(p):
        return Fraction(hits-p,n-p) if n != p else None
    observed = point["primary"]
    gains = point["gain_side"]["gains"]
    loss = observed["losses"]
    obs_l = Fraction(observed["loss_hits"],loss) if loss else None
    want = exact(gains)
    checks = dict(actions=observed["actions"] == n, gain_count=gains in candidates,
                  gain_side=point["gain_side"]["hits"] == gains,loss_count=loss == n-gains,
                  loss_hits=observed["loss_hits"] == hits-gains,
                  exact_L=obs_l == want,reported_L=observed["L"] == (float(obs_l) if obs_l is not None else None))
    return dict(N=n,h=h,M=m,H=hits,B0=major,
                candidates=[dict(P=p,L=str(exact(p)) if exact(p) is not None else None) for p in candidates],
                observed_P=gains,observed_loss_hits=observed["loss_hits"],observed_losses=loss,
                observed_L_fraction=str(obs_l) if obs_l is not None else None,checks=checks,passed=all(checks.values()))


def pretest(dry474,dry485):
    fixtures={}
    for s,point in dry485["seeds"].items():
        good = run(dry474["seeds"][s],point)
        bad = deepcopy(point)
        bad["primary"]["loss_hits"] += 1
        negative = run(dry474["seeds"][s],bad)
        fixtures[s]=dict(positive=good,negative=negative,
                         passed=good["passed"] and not negative["passed"] and not negative["checks"]["loss_hits"]
                         and not negative["checks"]["exact_L"])
    return dict(fixtures=fixtures,passed=all(v["passed"] for v in fixtures.values()))
