"""Item 6: gate simple model, no-agent reference and constant velocity (registration 4.2, 4.3, 4.6).

Execution notes (readings fixed by the task statement):
  a. "63 -> 128 -> 128, ReLU" and "3 -> 64 -> 128, ReLU": every Linear is followed by ReLU (same as the explicit ego branch).
  b. "valid agent" = slot with at least one valid frame among the 21 history frames; "valid point"/"valid polyline" follow the masks likewise.
  c. Invalid positions: x, y of masked-out history frames / map points are set to zero before the network, the mask channel is kept.
     Max-pools run on valid elements only (masked_fill with -inf); if a whole level is invalid the pooled result is replaced by zeros with
     torch.where BEFORE any following layer, so -inf never enters a Linear or an activation. A polyline without valid points is zeroed
     before Linear128 and is still excluded from the polyline-level pool. No valid agent / no valid polyline -> all-zero branch output.
Inputs are the same tensors AutoBot reads: obj_trajs[..., :2], obj_trajs_mask, track_index_to_predict, map_polylines[..., :2], map_polylines_mask.
"""
import torch
import torch.nn as nn
import torch.nn.functional as F

N_SLOTS, T_HIST, N_AGENTS, N_POLY, N_PTS, N_MODES, T_FUT = 15, 21, 14, 256, 20, 6, 30


def extract_inputs(input_dict):
    """-> ego (B,21,3), agents (B,14,21,3), map (B,256,20,3); channels = x, y, mask. Shapes asserted at run time."""
    obj, om, idx = input_dict['obj_trajs'], input_dict['obj_trajs_mask'], input_dict['track_index_to_predict']
    mp, mm = input_dict['map_polylines'], input_dict['map_polylines_mask']
    B = obj.shape[0]
    assert obj.shape[:3] == (B, N_SLOTS, T_HIST) and obj.shape[-1] >= 2, obj.shape
    assert om.shape == (B, N_SLOTS, T_HIST), om.shape
    assert mp.shape[:3] == (B, N_POLY, N_PTS) and mp.shape[-1] >= 2, mp.shape
    assert mm.shape == (B, N_POLY, N_PTS), mm.shape
    idx = idx.view(-1).long(); assert idx.shape == (B,)
    xy = obj[..., :2].float(); m = om.bool()
    ar = torch.arange(B, device=obj.device)
    ego = torch.cat([xy[ar, idx], m[ar, idx].unsqueeze(-1).float()], -1)                        # (B,21,3)
    slots = torch.arange(N_SLOTS, device=obj.device).unsqueeze(0).expand(B, -1)
    others = slots[slots != idx.unsqueeze(1)].view(B, N_AGENTS)                                 # the 14 non-target slots, native order kept
    a_xy = torch.gather(xy, 1, others[:, :, None, None].expand(-1, -1, T_HIST, 2)); a_m = torch.gather(m, 1, others[:, :, None].expand(-1, -1, T_HIST))
    agents = torch.cat([a_xy, a_m.unsqueeze(-1).float()], -1)                                   # (B,14,21,3)
    mapt = torch.cat([mp[..., :2].float(), mm.bool().unsqueeze(-1).float()], -1)                # (B,256,20,3)
    assert ego.shape == (B, T_HIST, 3) and agents.shape == (B, N_AGENTS, T_HIST, 3) and mapt.shape == (B, N_POLY, N_PTS, 3)
    return ego, agents, mapt


def zero_invalid(t):
    """x, y := 0 where mask == 0; mask channel unchanged."""
    m = t[..., 2:3] > 0
    return torch.cat([torch.where(m, t[..., :2], torch.zeros_like(t[..., :2])), t[..., 2:3]], -1)


def count_nonzero_invalid(t):
    """descriptive: number of masked-out elements whose x or y is non-zero in the cache"""
    m = t[..., 2] > 0
    return int(((~m) & ((t[..., 0] != 0) | (t[..., 1] != 0))).sum())


def masked_max(feat, valid, dim):
    """max over `dim` on valid elements only; all-invalid groups -> zeros (via torch.where, before any later layer). valid: bool, feat without last dim."""
    neg = feat.masked_fill(~valid.unsqueeze(-1), float('-inf'))
    pooled = neg.max(dim=dim).values
    any_valid = valid.any(dim=dim)
    return torch.where(any_valid.unsqueeze(-1), pooled, torch.zeros_like(pooled)), any_valid


class GateSimple(nn.Module):
    def __init__(self, with_agents=True):
        super().__init__()
        self.with_agents = with_agents
        self.ego = nn.Sequential(nn.Linear(T_HIST * 3, 128), nn.ReLU(), nn.Linear(128, 128), nn.ReLU())
        if with_agents:
            self.agent = nn.Sequential(nn.Linear(T_HIST * 3, 128), nn.ReLU(), nn.Linear(128, 128), nn.ReLU())
        self.map_point = nn.Sequential(nn.Linear(3, 64), nn.ReLU(), nn.Linear(64, 128), nn.ReLU())
        self.map_poly = nn.Sequential(nn.Linear(128, 128), nn.ReLU())
        self.fuse = nn.Sequential(nn.Linear(384 if with_agents else 256, 256), nn.ReLU(), nn.Linear(256, 256), nn.ReLU())
        self.traj_head = nn.Linear(256, N_MODES * T_FUT * 2)
        self.prob_head = nn.Linear(256, N_MODES)

    def encode(self, ego, agents, mapt):
        B = ego.shape[0]
        ego = zero_invalid(ego); agents = zero_invalid(agents); mapt = zero_invalid(mapt)
        parts = [self.ego(ego.reshape(B, -1))]
        if self.with_agents:
            a = self.agent(agents.reshape(B, N_AGENTS, -1))                                    # (B,14,128)
            a_valid = (agents[..., 2] > 0).any(-1)                                             # >=1 valid frame among 21
            a_pool, _ = masked_max(a, a_valid, dim=1)                                          # zeros if no valid agent
            parts.append(a_pool)
        p = self.map_point(mapt)                                                               # (B,256,20,128)
        pt_valid = mapt[..., 2] > 0
        poly, poly_valid = masked_max(p, pt_valid, dim=2)                                      # (B,256,128); empty polylines zeroed first
        poly = self.map_poly(poly)
        m_pool, _ = masked_max(poly, poly_valid, dim=1)                                        # empty polylines stay excluded; zeros if none valid
        parts.append(m_pool)
        return parts

    def forward(self, input_dict):
        ego, agents, mapt = extract_inputs(input_dict)
        parts = self.encode(ego, agents, mapt)
        h = self.fuse(torch.cat(parts, -1))
        B = h.shape[0]
        traj = self.traj_head(h).view(B, N_MODES, T_FUT, 2)
        logits = self.prob_head(h)
        return dict(predicted_trajectory=traj, predicted_probability=F.softmax(logits, -1), logits=logits)


def simple_loss(out, input_dict):
    """L = L_reg + 1.0 * L_cls, computed on the VALID future steps only (center_gt_trajs_mask).
    Per sample: ADE of every mode = mean Euclidean distance over that sample's valid future steps; best mode = smallest such ADE (first minimum on exact ties);
    L_reg = that ADE of the best mode; L_cls = cross-entropy with the best mode as label (unchanged). The batch value is the mean over the samples.
    A sample without any valid future step takes part in nothing (neither loss nor best-mode selection); their number is returned as n_excluded.
    A batch in which no sample has a valid future step raises. Ground truth at invalid steps is replaced by zeros before any arithmetic, so its values cannot matter."""
    pred, logits = out['predicted_trajectory'], out['logits']
    gt = input_dict['center_gt_trajs'][..., :2].float()                                          # (B,30,2)
    valid = input_dict['center_gt_trajs_mask'].bool()                                            # (B,30)
    assert gt.shape[1:] == (T_FUT, 2) and valid.shape == gt.shape[:2], (gt.shape, valid.shape)
    n_valid = valid.sum(-1)                                                                      # (B,)
    keep = n_valid > 0; n_excluded = int((~keep).sum())
    if n_excluded == keep.numel(): raise RuntimeError('simple_loss: no sample of the batch has a valid future step')
    if n_excluded:                                                                               # drop them before anything is computed
        pred, logits, gt, valid, n_valid = pred[keep], logits[keep], gt[keep], valid[keep], n_valid[keep]
    gt = torch.where(valid.unsqueeze(-1), gt, torch.zeros_like(gt))
    dist = torch.linalg.vector_norm(pred - gt.unsqueeze(1), dim=-1)                              # (b,6,30)
    dist = torch.where(valid.unsqueeze(1), dist, torch.zeros_like(dist))
    ade = dist.sum(-1) / n_valid.unsqueeze(1).to(dist.dtype)                                     # (b,6): mean over the valid steps
    best = ade.argmin(1)                                                                         # first minimum on ties
    l_reg = ade.gather(1, best.unsqueeze(1)).squeeze(1).mean()
    l_cls = F.cross_entropy(logits, best.detach())
    return l_reg + 1.0 * l_cls, dict(l_reg=l_reg.detach(), l_cls=l_cls.detach(), best=best.detach(), n_excluded=n_excluded, n_used=int(keep.sum()), ade=ade.detach())


def constant_velocity(input_dict):
    """k-th step = p20 + k * (p20 - p19), k = 1..30 (backward-difference velocity, dt cancels). Reads positions only, never a velocity field."""
    ego, _, _ = extract_inputs(input_dict)
    p20, p19 = ego[:, 20, :2], ego[:, 19, :2]
    k = torch.arange(1, T_FUT + 1, device=ego.device, dtype=ego.dtype).view(1, T_FUT, 1)
    return p20.unsqueeze(1) + k * (p20 - p19).unsqueeze(1)                                       # (B,30,2)


def expected_param_count(with_agents=True):
    lin = lambda i, o: i * o + o
    ego = lin(63, 128) + lin(128, 128); agent = ego if with_agents else 0
    mp = lin(3, 64) + lin(64, 128) + lin(128, 128)
    fuse = lin(384 if with_agents else 256, 256) + lin(256, 256)
    return ego + agent + mp + fuse + lin(256, N_MODES * T_FUT * 2) + lin(256, N_MODES)
