from hashlib import sha256
import json
from pathlib import Path


def agreement_bounds(agreement, majority):
    """Bounds for J given agreement, majority share and no zero donor signs."""
    minority = 1 - majority
    if not (0 < minority <= majority < 1 and 0 <= agreement <= 1):
        raise ValueError("Expected two represented classes and a valid agreement")

    # x is the mass of agreements contributed by the majority class.
    x_min = max(0.0, agreement - minority)
    x_max = min(majority, agreement)

    def j(x):
        return x / majority + (agreement - x) / minority - 1

    return j(x_max), j(x_min)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    source = root / "cl474_projection_sign_deletion_minade6" / "RESULTS_CL474.json"
    raw = source.read_bytes()
    if sha256(raw).hexdigest() != "4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1":
        raise SystemExit("Development aggregate hash mismatch")
    seeds = json.loads(raw)["seeds"]
    print("seed      actions  windows  own_hit   majority  agreement  J_min     J_max")
    for seed, result in sorted(seeds.items()):
        group = result["metrics"]["min6"]["delete"]["sign"]["1"]["all"]
        rates = group["action"]
        low, high = agreement_bounds(rates["donor"], rates["majority"])
        print(f"{seed}  {group['actions']:7}  {group['windows']:7}  "
              f"{rates['hit']:.6f}  {rates['majority']:.6f}  "
              f"{rates['donor']:.6f}   {low:.6f}  {high:.6f}")
