"""29A joint fixture only. No real generator, paths, callbacks or target input.

run(cell, geometry, world) -> three seed blocks sharing read-only target arrays.
The anchor table and its view signals are toy data fixed BEFORE any seed is
projected. They have no scientific interpretation outside this small test.
"""
from dataclasses import dataclass
import numpy as np
import p12_bridge as bridge

__all__ = ['run']
need = bridge.require
_VIEWS={'AutoBot':'F0','Wayformer':'F0','NDPNet':'F0-29','DenseTNT':'F0-29'}
# window key, original synthetic anchor ID, horizontal coordinate, signal role
_AXIS=(('toy-left','pin-L',2562.5,'direct'),('toy-right','pin-R',3562.5,'move'),
       ('toy-empty','pin-E',4562.5,None))


@dataclass(frozen=True)
class Window:
    key: str
    fold: int
    anchor: str
    target: np.ndarray
    cal: np.ndarray
    u: np.ndarray
    actions: tuple
    delta: np.ndarray


@dataclass(frozen=True)
class Seed:
    cell: str
    seed: int
    view: str
    geometry: str
    world: str
    windows: tuple


def _fixed(t):
    # Immutable bytes back the array, so a downstream consumer cannot enable writes.
    return np.frombuffer(t.tobytes(),dtype=np.float64).reshape(t.shape)


def _main_view(cell,geometry,world):
    need(type(cell) is str and cell in _VIEWS,'cell')
    need(type(geometry) is str and geometry in ('axial','plane'),'geometry')
    need(type(world) is str and world in ('blank','direct','move','both'),'world')
    view=_VIEWS[cell]
    bank={}
    for key,pin,x,signal in _AXIS:
        y=np.empty((30,2),dtype=np.float64)
        y[:,0]=x
        y[:,1]=1375. if geometry=='plane' else 0.
        if signal and world in (signal,'both'):
            step={'direct':-250.,'move':125.}[signal]
            y[:15,0]+=step
            y[15:,int(geometry=='plane')]+=step
        bank[(cell,view,geometry,world,key,pin)]=_fixed(y)
    return bank


def _build(cell,geometry,world,bank):
    view=_VIEWS[cell]
    seeds=[]
    for seed in range(3):
        # Both helpers end before the old single-seed target constructor.
        projection=bridge._project(bridge._toy(cell,seed,geometry))
        need(tuple(r['key'] for r in projection)==tuple(a[0] for a in _AXIS),'window-order')
        windows=[]
        for row,(key,pin,_,_) in zip(projection,_AXIS):
            y=bank[(cell,view,geometry,world,key,pin)]
            cal=_fixed(row['cal'])
            windows.append(Window(key,row['fold'],pin,y,cal,_fixed(y-cal),
                                  row['actions'],_fixed(row['d'])))
        seeds.append(Seed(cell,seed,view,geometry,world,tuple(windows)))
    return tuple(seeds)


def _check(cell,geometry,world,bank,seeds):
    need(tuple(s.seed for s in seeds)==(0,1,2),'seed-order')
    view=_VIEWS[cell]
    for s in seeds:
        need(s.cell==cell and s.geometry==geometry,'cell-geometry')
        need(s.view==view,'view')
        need(s.world==world,'world')
        need(tuple(w.key for w in s.windows)==tuple(a[0] for a in _AXIS),'window-order')
        for w,(key,pin,_,_) in zip(s.windows,_AXIS):
            need(w.anchor==pin,'anchor')
            need(w.fold==bridge._fold(key),'fold')
            y=bank[(cell,view,geometry,world,key,pin)]
            need(w.target is y and not y.flags.writeable and y.shape==(30,2),'shared-target')
            need(w.cal.shape==w.u.shape==y.shape and np.isfinite(y).all()
                 and np.array_equal(w.u,y-w.cal) and np.array_equal(w.cal+w.u,y),'closure')
    return seeds


def run(cell,geometry,world):
    bank=_main_view(cell,geometry,world)
    return _check(cell,geometry,world,bank,_build(cell,geometry,world,bank))
