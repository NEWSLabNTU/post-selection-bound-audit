"""Observable, causal history and sparse scene context for the enhanced predictor.

Frames follow the frozen prepared data: current ego anchor, +Y forward. Candidate
history rows are x,y,heading,speed,track_index,type[3],rounded_time. Ego columns
3/4 are longitudinal body velocity/acceleration, NOT world vx/vy. Vector dynamics
below therefore come from positions and exact history_times, never those columns.
The corrected current ego velocity is read exclusively from ego_present.
"""
import hashlib
import math
import numpy as np
from .core import require, rotate, valid_rows

HISTORY_FIELDS = (
    'local_x_over20', 'local_y_over20', 'local_vx_over20', 'local_vy_over20',
    'asinh_local_estimated_ax_over5', 'asinh_local_estimated_ay_over5',
    'sin_relative_heading', 'cos_relative_heading',
    'asinh_estimated_yaw_rate_over2', 'speed_over20', 'time_over2', 'observed',
    'pedestrian', 'vehicle', 'bicycle', 'ego', 'current_available',
    'velocity_observed', 'acceleration_observed')
CURRENT_FIELDS = ('x_over20', 'y_over20', 'vx_over20', 'vy_over20',
                  'sin_heading', 'cos_heading', 'current_available', 'ego')
EDGE_FIELDS = ('local_dx_over20', 'local_dy_over20', 'local_dvx_over20',
               'local_dvy_over20', 'sin_heading_difference',
               'cos_heading_difference', 'query_available', 'peer_available')


def _angle(x):
    return np.arctan2(np.sin(x), np.cos(x))


def _causal_dynamics(xy, heading, times, observed, current_velocity=None):
    """Each row uses that row and earlier valid observations only."""
    velocity = np.zeros_like(xy, dtype=np.float64)
    acceleration = np.zeros_like(xy, dtype=np.float64)
    yaw = np.zeros(len(times), dtype=np.float64)
    vm = np.zeros(len(times), bool); am = np.zeros(len(times), bool)
    valid = np.flatnonzero(observed)
    if len(valid)>1:
        row,previous = valid[1:],valid[:-1]
        dt = times[row]-times[previous]
        require(np.all(dt>1e-5), 'Non-increasing observed history clock')
        velocity[row] = (xy[row]-xy[previous])/dt[:,None]
        if valid[-1] == len(times)-1 and current_velocity is not None:
            velocity[valid[-1]] = current_velocity
        yaw[row] = _angle(heading[row]-heading[previous])/dt
        vm[row] = True
        if len(valid)>2:
            row,previous = valid[2:],valid[1:-1]
            acceleration[row] = (velocity[row]-velocity[previous])/(
                times[row]-times[previous])[:,None]
            am[row] = True
    return velocity, acceleration, yaw, vm, am


def build_context(inputs, neighbors=8):
    """Construct scene arrays from current/past inputs only; no file or GT access.

    Token zero is ego; tokens 1..N are all candidates, in caller order. The nine
    peer slots are ego plus up to eight currently observed other candidates.
    Empty peer slots reference ego but are masked. Exact distance ties are broken
    by observable token content rather than input order; identical tied content
    has identical embeddings and is interchangeable.
    """
    pool = np.asarray(inputs['pool'], dtype=np.float64)
    ego = np.asarray(inputs['ego'], dtype=np.float64)
    present = np.asarray(inputs['present'], dtype=np.float64)
    ep = np.asarray(inputs['ego_present'], dtype=np.float64)
    times = np.asarray(inputs['history_times'], dtype=np.float64)
    n = len(pool)
    require(pool.shape == (n, 20, 9) and ego.shape == (20, 9), 'Bad frozen history schema')
    require(present.shape == (n, 7) and ep.shape == (5,), 'Bad current-state schema')
    require(times.shape == (20,) and np.all(np.diff(times) > 1e-5) and times[-1] < 0,
            'Requires exact twenty past timestamps strictly before t0')
    require(np.isfinite(pool).all() and np.isfinite(ego).all() and
            np.isfinite(present).all() and np.isfinite(ep).all(), 'Nonfinite observable input')
    require(int(neighbors) == neighbors and neighbors >= 1, 'Invalid context-neighbor budget')
    clock = np.r_[times, 0.]
    state = np.zeros((n+1, 7), np.float64)
    state[0] = np.r_[ep, 1., 1.]
    state[1:] = present
    history = np.zeros((n+1, 21, len(HISTORY_FIELDS)), np.float32)
    mask = np.zeros((n+1, 21), bool)
    for k in range(n+1):
        a = ego if k == 0 else pool[k-1]
        observed = np.r_[np.ones(20, bool) if k == 0 else valid_rows(a), state[k, 5] == 1]
        require(observed.sum() >= 2, 'Insufficient observed history')
        xy = np.vstack([a[:, :2], state[k, :2]])
        heading = np.r_[a[:, 2], state[k, 2]]
        v, acc, yaw, vm, am = _causal_dynamics(xy, heading, clock, observed,
                                              state[k, 3:5] if observed[-1] else None)
        angle = math.pi/2 - state[k, 2]
        h = history[k]
        h[:, :2] = rotate(xy-state[k, :2], angle)/20.
        h[:, 2:4] = rotate(v, angle)/20.
        h[:, 4:6] = rotate(acc, angle)/5.
        h[:, 6] = np.sin(heading-state[k, 2]); h[:, 7] = np.cos(heading-state[k, 2])
        h[:, 8] = yaw/2.
        speed = np.linalg.norm(v, axis=1) if k == 0 else np.r_[a[:, 3], np.linalg.norm(state[k, 3:5])]
        h[:, 9] = speed/20.; h[:, 10] = clock/2.; h[:, 11] = observed
        if k == 0:
            h[:, 15] = 1.
        else:
            kind = a[np.flatnonzero(observed[:20])[-1], 5:8]
            h[:, 12:15] = kind
        h[:, 16] = state[k, 5]; h[:, 17] = vm; h[:, 18] = am
        h[~observed] = 0.
        mask[k] = observed
    current = np.column_stack([state[:, :2]/20., state[:, 3:5]/20.,
                               np.sin(state[:, 2]), np.cos(state[:, 2]), state[:, 5],
                               np.arange(n+1) == 0]).astype(np.float32)
    index = np.zeros((n, neighbors+1), np.int64)
    edge_mask = np.zeros_like(index, dtype=bool)
    geometry = np.zeros((n, neighbors+1, len(EDGE_FIELDS)), np.float32)
    observed_peers = np.flatnonzero(present[:, 5] == 1) + 1
    keys = [hashlib.sha256(history[k].tobytes()+current[k].tobytes()).hexdigest()
            for k in range(n+1)]
    # Position-difference acceleration/yaw rate are estimates affected by
    # tracking noise. Fixed asinh compression limits extreme-feature scale
    # without learning a cutoff from observed outcomes or GT futures. Canonical
    # peer tie keys deliberately use the uncompressed observable arrays above,
    # so feature conditioning cannot silently change the sparse edge domain.
    history[:,:,4:6] = np.arcsinh(history[:,:,4:6])
    history[:,:,8] = np.arcsinh(history[:,:,8])
    # Compute all query-to-observed-peer distances once. Lexicographic content
    # ranks preserve the original distance/content tie convention exactly.
    edge_mask[:,0] = True
    if len(observed_peers):
        distance = np.square(state[1:,None,:2]-state[observed_peers][None,:,:2]).sum(-1)
        distance[np.arange(1,n+1)[:,None] == observed_peers[None,:]] = np.inf
        ranks = np.searchsorted(np.asarray(sorted(set(keys))),np.asarray(keys)[observed_peers])
        order = np.lexsort((np.broadcast_to(ranks,distance.shape),distance),axis=1)
        take = min(neighbors,len(observed_peers))
        selected = order[:,:take]
        available = np.isfinite(np.take_along_axis(distance,selected,axis=1))
        index[:,1:take+1] = np.where(available,observed_peers[selected],0)
        edge_mask[:,1:take+1] = available
    relative = state[index]-state[1:,None,:]
    angle = math.pi/2-state[1:,2]
    cosine,sine = np.cos(angle)[:,None],np.sin(angle)[:,None]
    for offset,source in ((0,0),(2,3)):
        x,y = relative[:,:,source],relative[:,:,source+1]
        geometry[:,:,offset] = (cosine*x-sine*y)/20.
        geometry[:,:,offset+1] = (sine*x+cosine*y)/20.
    geometry[:,:,4] = np.sin(relative[:,:,2]);geometry[:,:,5] = np.cos(relative[:,:,2])
    geometry[:,:,6] = state[1:,5,None];geometry[:,:,7] = state[index,5]
    geometry[~edge_mask] = 0.
    require(np.isfinite(history).all() and np.isfinite(current).all() and
            np.isfinite(geometry).all(), 'Nonfinite context features')
    return dict(history=history, history_mask=mask, current=current,
                edge_index=index, edge_mask=edge_mask, edge_geometry=geometry,
                candidate_count=n)


def pack_context(contexts, torch, device):
    """Pad scenes without creating cross-scene edges or unmasked padding."""
    require(bool(contexts), 'Empty context batch')
    b = len(contexts); q = max(c['candidate_count'] for c in contexts)
    e = contexts[0]['edge_index'].shape[1]
    shapes = dict(history=(b,q+1,21,19), history_mask=(b,q+1,21), current=(b,q+1,8),
                  edge_index=(b,q,e), edge_mask=(b,q,e), edge_geometry=(b,q,e,8),
                  candidate_mask=(b,q))
    arrays = {k: np.zeros(s, dtype=np.int64 if k=='edge_index' else
              bool if k.endswith('mask') else np.float32) for k,s in shapes.items()}
    for j,c in enumerate(contexts):
        n = c['candidate_count']
        require(c['edge_index'].shape[1] == e, 'Mixed context edge budgets')
        for k in ('history','history_mask','current'):
            arrays[k][j,:n+1] = c[k]
        for k in ('edge_index','edge_mask','edge_geometry'):
            arrays[k][j,:n] = c[k]
        arrays['candidate_mask'][j,:n] = True
        # A padded query has an ego edge to keep softmax finite; output is masked.
        arrays['edge_mask'][j,n:,0] = True
    return {k: torch.as_tensor(v,device=device) for k,v in arrays.items()}


def make_model(torch, protocol):
    hidden = int(protocol.get('motion_hidden',64)); heads = int(protocol.get('motion_heads',4))
    require(hidden % heads == 0, 'Attention width must divide by head count')
    class ContextMotion(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.temporal = torch.nn.ModuleList([torch.nn.Conv1d(19,hidden,3),
                torch.nn.Conv1d(hidden,hidden,3,dilation=2),
                torch.nn.Conv1d(hidden,hidden,3,dilation=4)])
            self.history_readout = torch.nn.Sequential(torch.nn.Linear(hidden*2,hidden),
                                                      torch.nn.LayerNorm(hidden))
            self.current = torch.nn.Linear(8,hidden)
            self.q = torch.nn.Linear(hidden,hidden); self.k = torch.nn.Linear(hidden,hidden)
            self.v = torch.nn.Linear(hidden,hidden)
            self.relation = torch.nn.Sequential(torch.nn.Linear(8,hidden),torch.nn.ReLU(),
                                                torch.nn.Linear(hidden,hidden))
            self.relation_value = torch.nn.Linear(hidden,hidden)
            self.out = torch.nn.Linear(hidden,hidden)
            self.norm1 = torch.nn.LayerNorm(hidden); self.norm2 = torch.nn.LayerNorm(hidden)
            self.ff = torch.nn.Sequential(torch.nn.Linear(hidden,hidden*2),torch.nn.ReLU(),
                                          torch.nn.Linear(hidden*2,hidden))
            self.latent = torch.nn.Sequential(torch.nn.Linear(hidden,32),torch.nn.ReLU(),
                                              torch.nn.Linear(32,8))
        def forward(self,batch):
            h = batch['history']; mask = batch['history_mask']; b,m,t,d = h.shape
            x = h.reshape(b*m,t,d).transpose(1,2)
            valid = mask.reshape(b*m,t).unsqueeze(1)
            x = x * valid
            for conv in self.temporal:
                x = torch.nn.functional.pad(x,(conv.dilation[0]*(conv.kernel_size[0]-1),0))
                x = torch.relu(conv(x)) * valid
            avg = x.sum(-1)/valid.sum(-1).clamp_min(1)
            slots = torch.arange(t,device=x.device).reshape(1,t).expand(b*m,t)
            last = torch.where(valid.squeeze(1),slots,torch.full_like(slots,-1)).max(-1).values.clamp_min(0)
            last_x = x.gather(2,last[:,None,None].expand(-1,hidden,1)).squeeze(-1)
            token = self.history_readout(torch.cat([avg,last_x],-1)).reshape(b,m,hidden)
            token = token + self.current(batch['current'])
            token = token * mask.any(-1).unsqueeze(-1)
            count = batch['candidate_mask'].shape[1]
            query = token[:,1:count+1]
            idx = batch['edge_index']; e = idx.shape[-1]
            peer = token.gather(1,idx.reshape(b,-1,1).expand(-1,-1,hidden)).reshape(b,count,e,hidden)
            rel = self.relation(batch['edge_geometry'])
            q = self.q(query).reshape(b,count,heads,hidden//heads)
            k = (self.k(peer)+rel).reshape(b,count,e,heads,hidden//heads)
            v = (self.v(peer)+self.relation_value(rel)).reshape(b,count,e,heads,hidden//heads)
            scores = (q.unsqueeze(2)*k).sum(-1)/math.sqrt(hidden//heads)
            scores = scores.masked_fill(~batch['edge_mask'].unsqueeze(-1),float('-inf'))
            attention = torch.softmax(scores,dim=2)
            message = (attention.unsqueeze(-1)*v).sum(2).reshape(b,count,hidden)
            y = self.norm1(query+self.out(message)); y = self.norm2(y+self.ff(y))
            return self.latent(y) * batch['candidate_mask'].unsqueeze(-1)
    model = ContextMotion()
    require(sum(p.numel() for p in model.parameters()) < 1000000, 'Predictor exceeds fixed lightweight parameter cap')
    return model
