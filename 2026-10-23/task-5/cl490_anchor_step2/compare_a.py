"""Compare the registered CL474 subtree, including value types, empty values, and digests."""
from copy import deepcopy
import math

from check_step1 import compare

FIELDS = ("metrics", "donor_sha256", "truth_sha256")


def seed_fields(seed):
    return {k:seed[k] for k in FIELDS}


def selected(packet):
    return dict(seeds={s:seed_fields(v) for s,v in packet["seeds"].items()},
                primary=packet["primary"],seed_mean=packet["seed_mean"])


def check(expected, actual):
    return compare(selected(expected), selected(actual))


def pretest(source):
    changed = deepcopy(source)
    old = changed["primary"]["p"]
    changed["primary"]["p"] = math.nextafter(old, math.inf)
    equal = check(source, source)
    unequal = check(source, changed)
    expected_path = "$.primary.p"
    passed = not equal["differences"] and unequal["differences"] == [[expected_path,old,changed["primary"]["p"]]]
    return dict(equal=equal, one_changed=unequal, expected_path=expected_path,passed=passed)
