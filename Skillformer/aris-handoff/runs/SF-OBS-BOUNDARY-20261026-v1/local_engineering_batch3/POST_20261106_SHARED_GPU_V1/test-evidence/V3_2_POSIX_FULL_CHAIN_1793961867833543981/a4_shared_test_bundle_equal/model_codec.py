"""Minimal verified synthetic model. The codec training loop is the real one."""


class TrajectoryVAE:
    def __init__(self, latent_dim, traj_len, feature_dim):
        assert (latent_dim, traj_len, feature_dim) == (8, 30, 2)

    def to(self, device):
        torch.allocation(device)
        return self

    def train(self):
        pass

    def eval(self):
        pass

    def __call__(self, target):
        mean = target[:, 0, :]
        return target, mean, Tensor(np.zeros_like(mean.data)), mean

    def encode(self, batch):
        return batch, None

    def decode(self, mean):
        return mean

    def parameters(self):
        return []

    def state_dict(self):
        return {"synthetic": Tensor([1.0])}


def extract_physical_features(target, stats):
    assert stats
    return target[:, 0, :]


def compute_jacobian_loss(model, latent, num_samples):
    assert num_samples == 10
    return Tensor(0.0)
