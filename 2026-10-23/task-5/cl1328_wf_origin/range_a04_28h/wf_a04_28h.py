"""28H / Wayformer WOMD only. Pure field routing on invented paper-* records.
Input is a separated, projected, historical view. No reader or statistical path.
The common history_d1 types must be the same module instance used downstream.
"""
from collections import namedtuple
from math import isfinite
from history_d1 import Ref, Contract, Window, Menu

Cell = namedtuple("Cell", "domain model batch")
Key = namedtuple("Key", "recording_id anchor_us center_id window_id")
# Ordered references are supplied separately from both submitted streams.
RefRow = namedtuple("RefRow", "key slots candidates roster")
Evidence = namedtuple("Evidence", "cell ordered original_order full_support history_only full_pool axis")
Stream = namedtuple("Stream", "cell rows")
Track = namedtuple("Track", "identity valid samples")
# s0 includes ego and trailing None slots. Pose (x,y,yaw) or other (x,y).
# anchor_mps is a separate projection of the original anchor velocity, or None.
Frame = namedtuple("Frame", "key track_index_to_predict seconds s0 candidates anchor_mps")
Replacement = namedtuple("Replacement", "kind slot candidate object_id candidate_id")
Options = namedtuple("Options", "key complete replacements")


class MissingEvidence(ValueError):
    """Missing prerequisites for the whole cell. Eligibility has its own unknown state."""


def require(condition, code):
    if not condition:
        raise ValueError(code)


def paper(x):
    return type(x) is str and x.startswith("paper-") and len(x) > 6


def scalar(x):
    return type(x) in (int,float) and isfinite(x)


def populations(r):
    require(type(r.slots) is tuple and len(r.slots) == 32 and
            type(r.candidates) is tuple and type(r.roster) is tuple, "POOL_SCHEMA")
    end = next((j for j,x in enumerate(r.slots) if x is None),32)
    active = r.slots[:end]
    require(active and active[0] == r.key.center_id and
            all(x is None for x in r.slots[end:]) and
            all(paper(x) for x in active+r.candidates+r.roster), "SLOTS")
    require(not r.candidates or end == 32, "TRUNCATION")
    require(tuple(sorted(r.candidates,key=lambda x:x.encode("utf8"))) == r.candidates,
            "CANDIDATE_ORDER")
    pool = active[1:]+r.candidates
    require(len(set(active+r.candidates)) == len(pool)+1 and
            len(r.roster) == len(pool) and set(r.roster) == set(pool), "FULL_POOL")
    return active[1:],r.candidates


def project(t, identity, ego=False):
    require(type(t) is Track and t.identity == identity, "TRACK_BINDING")
    require(type(t.valid) is tuple and type(t.samples) is tuple and
            len(t.samples) == len(t.valid) == 21 and
            all(type(flag) is bool for flag in t.valid), "HISTORY_GRID")
    require(any(t.valid) and (not ego or t.valid[-1]), "EMPTY_OR_EGO_ANCHOR")
    result = []
    for valid, point in zip(t.valid,t.samples):
        if not valid:
            result.append(None)
            continue
        require(type(point) is tuple and len(point) == (3 if ego else 2) and
                scalar(point[0]) and scalar(point[1]), "POSITION")
        if ego:
            require(point[2] is None or scalar(point[2]), "YAW")
        result.append(point)
    return tuple(result)


def history(r, f, selected, outside):
    require(type(f.track_index_to_predict) is int and f.track_index_to_predict == 0,
            "EGO_POSITION")
    require(type(f.seconds) is tuple and len(f.seconds)==21 and f.seconds[-1]==0 and
            all(scalar(t) and t <= 0 and abs(t-(i-20)*0.1)<=1e-10
                for i,t in enumerate(f.seconds)), "AXIS")
    require(type(f.s0) is tuple and len(f.s0)==32 and
            all(t is None for t in f.s0[1+len(selected):]) and
            type(f.candidates) is tuple and len(f.candidates)==len(outside), "TRACK_COVERAGE")
    pose = project(f.s0[0],r.key.center_id,True)
    require(pose[-1][:2] == (0.,0.), "EGO_ORIGIN")
    tracks = {}
    for name, t in zip(selected+outside,f.s0[1:1+len(selected)]+f.candidates):
        tracks[name] = project(t,name)
    require(f.anchor_mps is None or (scalar(f.anchor_mps) and f.anchor_mps >= 0),
            "ANCHOR_SPEED")
    # Preserve independent original object order even if slot order differs.
    others = tuple((name,tracks[name]) for name in r.roster)
    return Window(r.key.recording_id,r.key.center_id,f.seconds,pose,f.anchor_mps,others)


def menu(r, opt, selected, outside, cell):
    require(opt.complete is None or type(opt.complete) is bool, "COMPLETENESS")
    if opt.replacements is None:
        require(opt.complete is not True, "MENU_COVERAGE")
        return Menu(r.key.recording_id,cell.domain,cell.model,len(r.roster),selected,outside,None)
    require(type(opt.replacements) is tuple, "MENU_TYPE")
    pairs = []
    previous = -1
    for action in opt.replacements:
        require(type(action) is Replacement and action.kind=="R" and len(selected)==31 and
                type(action.slot) is int and 1<=action.slot<=31 and
                type(action.candidate) is int and 0<=action.candidate<len(outside), "R_INDEX")
        pos = (action.slot-1)*len(outside)+action.candidate
        require(pos>previous, "R_ORDER")
        previous = pos
        require((action.object_id,action.candidate_id)==
                (selected[action.slot-1],outside[action.candidate]), "R_IDENTITY")
        pairs.append((action.object_id,action.candidate_id))
    # An unproved empty or partial list cannot establish a negative or positive.
    legal = None
    if opt.complete is True:
        require(len(pairs)==len(selected)*len(outside), "MENU_COVERAGE")
        legal = tuple(pairs)
    return Menu(r.key.recording_id,cell.domain,cell.model,len(r.roster),selected,outside,legal)


def adapt(evidence, frames, options):
    """Return c, history, menus in original scenario order. There is no aggregate here."""
    require(type(evidence) is Evidence and type(evidence.cell) is Cell, "EVIDENCE")
    cell = evidence.cell
    require((cell.domain,cell.model)==("WOMD","Wayformer") and paper(cell.batch), "CELL")
    for attr in ("original_order","full_support","history_only","full_pool","axis"):
        if getattr(evidence,attr) is not True:
            raise MissingEvidence(attr)
    require(type(frames) is Stream and type(options) is Stream and
            type(frames.cell) is type(options.cell) is Cell and
            frames.cell == options.cell == cell, "BATCH")
    refs = evidence.ordered
    require(type(refs) is tuple and refs and type(frames.rows) is type(options.rows) is tuple and
            len(refs)==len(frames.rows)==len(options.rows), "SUPPORT")
    ordered, windows, menus = [], [], []
    previous, seen = None,set()
    for r, frame, opt in zip(refs,frames.rows,options.rows):
        require(type(r) is RefRow and type(r.key) is Key and paper(r.key.recording_id) and
                paper(r.key.window_id) and paper(r.key.center_id) and
                type(r.key.anchor_us) is int, "SOURCE_KEY")
        key = r.key
        name = key.recording_id.encode("utf8")
        require(previous is None or previous<name, "SCENE_ORDER")
        previous = name
        require(key.window_id not in seen, "WINDOW_DUPLICATE")
        seen.add(key.window_id)
        require(type(frame) is Frame and type(opt) is Options and
                type(frame.key) is type(opt.key) is Key and
                type(frame.key.anchor_us) is type(opt.key.anchor_us) is int and
                key==frame.key==opt.key, "ORDERED_JOIN")
        selected,outside = populations(r)
        ordered.append(Ref(key.recording_id,key.center_id,r.roster))
        windows.append(history(r,frame,selected,outside))
        menus.append(menu(r,opt,selected,outside,cell))
    return Contract(cell.domain,cell.model,0.1,21,tuple(ordered),True),tuple(windows),tuple(menus)
