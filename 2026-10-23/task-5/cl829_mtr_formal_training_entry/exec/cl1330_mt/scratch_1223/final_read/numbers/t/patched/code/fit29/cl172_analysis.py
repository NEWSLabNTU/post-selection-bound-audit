import numpy as np
def full_fit(D):
    """Balanced two-way fit on the full K x L table (draft section 1)."""
    Kr, Lc = D.shape
    mu = float(D.mean())
    rm, cm = D.mean(axis=1), D.mean(axis=0)
    alpha, beta = rm - mu, cm - mu
    Dhat = rm[:, None] + cm[None, :] - mu
    sst = float(((D - mu) ** 2).sum())
    ss_o = float(Lc * (alpha ** 2).sum())
    ss_i = float(Kr * (beta ** 2).sum())
    sse = float(((D - Dhat) ** 2).sum())
    out = {'mu': mu, 'rowmean': rm, 'colmean': cm, 'alpha': alpha, 'beta': beta, 'Dhat': Dhat,
           'SST': sst, 'SS_o': ss_o, 'SS_i': ss_i, 'SSE': sse,
           'ss_identity_resid': abs(sst - (ss_o + ss_i + sse))}
    if sst > 0:
        out.update(R2=1.0 - sse / sst, int_share=sse / sst, o_share=ss_o / sst, i_share=ss_i / sst,
                   df_int_share=(sse / ((Kr - 1) * (Lc - 1))) / (sst / (Kr * Lc - 1)))
    else:
        out.update(R2=None, int_share=None, o_share=None, i_share=None, df_int_share=None)
    return out


def design_sum_to_zero(K_, L_, cells):
    """Rows of the effect-coded design [1 | row effects (K-1) | column effects (L-1)] for the given linear cells."""
    cells = np.asarray(cells, dtype=np.int64)
    r, c = cells // L_, cells % L_
    X = np.zeros((len(cells), 1 + (K_ - 1) + (L_ - 1)))
    X[:, 0] = 1.0
    for k in range(K_ - 1):
        X[:, 1 + k] = (r == k).astype(np.float64) - (r == K_ - 1).astype(np.float64)
    for k in range(L_ - 1):
        X[:, K_ + k] = (c == k).astype(np.float64) - (c == L_ - 1).astype(np.float64)
    return X


def design_dummies(K_, L_, cells):
    cells = np.asarray(cells, dtype=np.int64)
    r, c = cells // L_, cells % L_
    X = np.zeros((len(cells), 1 + K_ + L_))
    X[:, 0] = 1.0
    X[np.arange(len(cells)), 1 + r] = 1.0
    X[np.arange(len(cells)), 1 + K_ + c] = 1.0
    return X


def sample_fit(Dflat, K_, L_, cells, solver='sum_to_zero'):
    """E-add fit on the sampled cells (draft section 3; AMB-26): equal-weight least squares, predictions on all cells."""
    y = Dflat[np.asarray(cells, dtype=np.int64)]
    allc = np.arange(K_ * L_)
    if solver == 'sum_to_zero':
        X, Xa = design_sum_to_zero(K_, L_, cells), design_sum_to_zero(K_, L_, allc)
    else:
        X, Xa = design_dummies(K_, L_, cells), design_dummies(K_, L_, allc)
    coef = np.linalg.lstsq(X, y, rcond=None)[0]
    return Xa @ coef
