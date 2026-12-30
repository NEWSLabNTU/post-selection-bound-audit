"""Whole-ledger layout from externally supplied sizes, with per-volume reservations.
This planner has no host defaults and does not open or change any file.
"""
from dataclasses import dataclass
from itertools import product

SLOTS = tuple((s, pack) for s in (20261006,20261007,20261008) for pack in ('formal','certificate'))


def positive(*xs):
    if any(type(x) is not int or x < 0 for x in xs):
        raise ValueError('missing or invalid integer')


@dataclass(frozen=True)
class Disk:
    # free is the lesser of available unprivileged space and known quota headroom.
    # other covers existing commitments not yet reflected in that sample.
    identity: str
    block: int
    free: int
    inodes: int
    other: int
    other_inodes: int
    overhead: int
    overhead_inodes: int
    margin: int
    directory_bytes: int

    def __post_init__(self):
        if not self.identity or not isinstance(self.identity, str) or not self.block or not self.directory_bytes:
            raise ValueError('volume')
        positive(*(v for k,v in vars(self).items() if k != 'identity'))

    def round(self, size):
        return size + (-size) % self.block

    def system(self):
        return self.other + self.overhead + self.margin, self.other_inodes + self.overhead_inodes

    def cost(self, files):
        # The four files are blocks.bin, INDEX.json, HEADER.json, receipt.json.
        # Directory allocation is separately supplied by the custodian.
        if len(files) != 4 or not all(files):
            raise ValueError('incomplete files')
        positive(*files)
        return sum(self.round(x) for x in (*files, self.directory_bytes)), 5


def place(ledgers, volumes):
    if set(ledgers) != set(SLOTS) or not volumes:
        raise ValueError('six ledgers and volumes required')
    if len({d.identity for d in volumes}) != len(volumes):
        raise ValueError('duplicate physical volume')
    costs = [[d.cost(ledgers[k]) for d in volumes] for k in SLOTS]
    best = None
    for choices in product(range(len(volumes)), repeat=len(SLOTS)):
        used = [list(d.system()) for d in volumes]
        for i, v in enumerate(choices):
            used[v][0] += costs[i][v][0]
            used[v][1] += costs[i][v][1]
        if any(b > d.free or n > d.inodes for d,(b,n) in zip(volumes,used)):
            continue
        # Prefer keeping pairs together, then leave maximal worst-volume byte slack.
        key = (sum(a != b for a,b in zip(choices[::2],choices[1::2])),
               -min(d.free-b for d,(b,_) in zip(volumes,used)), choices)
        if best is None or key < best[0]:
            best = key, dict(zip(SLOTS, [volumes[x].identity for x in choices])), {
                d.identity:(b,n,d.free-b,d.inodes-n) for d,(b,n) in zip(volumes,used)}
    if best is None:
        raise ValueError('no whole-ledger placement')
    return best[1:]
