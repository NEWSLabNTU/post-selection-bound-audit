import sys, hashlib, numpy as np
src = sys.argv[1]
blob = open(src, 'rb').read()
assert hashlib.sha256(blob).hexdigest() == 'e4ce627ce7e2708ef7e045f7aee7c4bc8508bb14d252dab209d1ea3e6d9489c5'
ns = {'__name__': 'verified_S2_features'}; exec(compile(blob, src, 'exec'), ns)
c = np.arange(20, dtype=np.float64).std()
rng = np.random.default_rng(0); bad = 0; n = 0
for trial in range(20):
    for L in range(1, 61):
        m = (rng.standard_normal((L, 20, 32)) * 50).astype(np.float32)
        m[:, :, 26] = np.arange(1, 21, dtype=np.float32)          # processor: vector[-6] = step, 1..20
        agents = (rng.standard_normal((3, 20, 9))).astype(np.float32)
        view = ns['erase_channels'](agents, m, q='full', agent_valid_mask=np.ones((3, 20), bool),
                                    map_valid_mask=np.ones((L, 20), bool))
        v = ns['observation_features'](view)['M'][58]; n += 1
        bad += int(np.float64(v).view(np.uint64) != c.view(np.uint64))
view = ns['erase_channels'](agents, np.zeros((0, 20, 32), np.float32), q='full',
                            agent_valid_mask=np.ones((3, 20), bool), map_valid_mask=np.zeros((0, 20), bool))
print('numpy', np.__version__, 'cases', n, 'non-bitwise-c', bad, 'empty-map M58', ns['observation_features'](view)['M'][58])
f = 1 / 60830; print('min std if one D0 record had M58=0:', c * np.sqrt(f * (1 - f)))
