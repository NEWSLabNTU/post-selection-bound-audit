# Synthetic example v0 for the D <= g diagnostic and the placebo-future ratio (exploratory, light process).
# Run 2026-12-11 by 科研（6） in Claude Science on the linked PC (runs run_104d113b3d4qc3cadm559kf6j7 and run_es4ps55h3s0kqmbhggdfah84jn).
import numpy as np, json
T = 30
def bound_forms(metric, n=200000, scales=(0.02, 0.1, 0.5, 2.0), seed=20261211):
    """Six-mode trajectories. Scored-output form: delta = scored output after - scored output before (frozen v0.10 definition).
    Same-mode form: delta = the same mode's displacement (what a gradient of the min/argmax loss would use)."""
    rng = np.random.default_rng(seed); out = {}
    for sc in scales:
        c = dict(viol_scored=0, viol_lower=0, viol_same=0, viol_same_switch=0, switch=0)
        for _ in range(n // 2000):
            B_ = 2000
            base = np.cumsum(rng.normal(0, 0.3, (B_, 1, T, 2)), axis=2)
            Y = base + np.cumsum(rng.normal(0, 0.15, (B_, 6, T, 2)), axis=2)
            y = base[:, 0] + np.cumsum(rng.normal(0, 0.15, (B_, T, 2)), axis=1)
            p = rng.dirichlet(np.ones(6), B_); p2 = p + rng.normal(0, 0.15 * min(sc, 1), (B_, 6))
            Y2 = Y + np.cumsum(rng.normal(0, sc * 0.05, (B_, 6, T, 2)), axis=2)
            A1 = np.linalg.norm(Y - y[:, None], axis=-1).mean(-1); A2 = np.linalg.norm(Y2 - y[:, None], axis=-1).mean(-1)
            b, a = (A1.argmin(1), A2.argmin(1)) if metric == 'minADE6' else (p.argmax(1), p2.argmax(1))
            idx = np.arange(B_); e = Y[idx, b] - y; en = np.linalg.norm(e, axis=-1, keepdims=True); eh = e / en
            D = A1[idx, b] - A2[idx, a]
            d_sc = Y2[idx, a] - Y[idx, b]; d_sm = Y2[idx, b] - Y[idx, b]
            g_sc = -(eh * d_sc).sum(-1).mean(-1); g_sm = -(eh * d_sm).sum(-1).mean(-1)
            dn = np.linalg.norm(d_sc, axis=-1); Bb = np.minimum(dn**2 / (2 * en[..., 0]), 2 * dn).mean(-1)
            s = a != b; v = D > g_sm + 1e-9
            c['viol_scored'] += int((D > g_sc + 1e-9).sum()); c['viol_lower'] += int((D < g_sc - Bb - 1e-9).sum())
            c['viol_same'] += int(v.sum()); c['viol_same_switch'] += int((v & s).sum()); c['switch'] += int(s.sum())
        out[sc] = c
    return out
def simulate(theta, sigma, tau=0.3, N=20000, K=8, Lc=8, seed=7):
    """Frozen linear set-predictor; theta = share of scenes whose default slots miss a relevant item that is identifiable at decision time."""
    rng = np.random.default_rng([20261211, int(theta*1000), int(sigma*1000), seed])
    M = np.array([[1.0, 0.4, -0.3, 0.2], [-0.2, 0.9, 0.5, -0.4]])
    C = rng.normal(0, 1, (N, K + Lc, 4)); eps = rng.normal(0, sigma, (N, 2))
    has = rng.random(N) < theta; o_star = rng.integers(0, K, N); i_star = rng.integers(K, K + Lc, N)
    miss = (C[np.arange(N), i_star] - C[np.arange(N), o_star]) @ M.T / K
    e = -(miss * has[:, None]) - eps
    d = ((C[:, None, K:, :] - C[:, :K, None, :]) @ M.T / K).reshape(N, K * Lc, 2)
    gains = lambda err: np.linalg.norm(err, axis=-1)[:, None] - np.linalg.norm(err[:, None, :] + d, axis=-1)
    D = gains(e); H = np.maximum(0, D.max(1)); perm = rng.permutation(N)
    Hp = np.maximum(0, gains(e[perm]).max(1)); Hs = np.maximum(0, gains(-e).max(1))
    en = np.linalg.norm(e, axis=-1); eh = e / en[:, None]; g = -(d * eh[:, None, :]).sum(-1); dn = np.linalg.norm(d, axis=-1)
    B = np.minimum(dn**2 / (2 * en[:, None]), 2 * dn); viol = int((D > g + 1e-9).sum() + (D < g - B - 1e-9).sum())
    loss = D < -1e-3 * sigma; Lsign = float((loss & (g < 0)).sum() / loss.sum())
    rel = np.zeros((N, K + Lc)); rel[:, :K] = 1
    rel[np.arange(N)[has], o_star[has]] = 0; rel[np.arange(N)[has], i_star[has]] = 1
    s = rel + rng.normal(0, tau, rel.shape); o = s[:, :K].argmin(1); i = s[:, K:].argmax(1)
    act = (s[np.arange(N), K + i] - s[np.arange(N), o]) > 0.5; U = np.where(act, D[np.arange(N), o * Lc + i], 0.0)
    return dict(theta=theta, sigma=sigma, err=float(en.mean()), H=float(H.mean()), rho_placebo=float(Hp.mean() / H.mean()),
                rho_signflip=float(Hs.mean() / H.mean()), U_select=float(U.mean()), U_over_H=float(U.mean() / H.mean()),
                act_rate=float(act.mean()), bound_violations=viol, L=Lsign)
if __name__ == '__main__':
    for m in ('minADE6', 'Top1'): print(m, bound_forms(m))
    for r in [simulate(t, 0.25) for t in (0.0, 0.1, 0.3, 0.6, 1.0)] + [simulate(0.3, s) for s in (0.1, 0.5, 1.0)]: print(r)
