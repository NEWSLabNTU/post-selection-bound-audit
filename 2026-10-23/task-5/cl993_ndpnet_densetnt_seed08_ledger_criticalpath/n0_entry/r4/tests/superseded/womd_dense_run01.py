"""Stand-in for the DenseTNT module (local test only): a small torch model whose output depends on every input value."""
import torch


class Args:
    pass


def model_args(output):
    a = Args(); a.output = str(output)
    return a


class VectorNet(torch.nn.Module):
    def __init__(self, args):
        super().__init__()
        self.w = torch.nn.Parameter(torch.zeros(7, 16, dtype=torch.float64))

    def forward(self, items, device):
        assert len(items) == 1 and not self.training
        m = torch.from_numpy(items[0]['matrix']).double()
        n = m.shape[0]
        f = torch.sin(m @ self.w) * torch.linspace(0.5, 1.5, n, dtype=torch.float64)[:, None]
        s = f.sum(0)
        grid = torch.arange(6 * 60 * 2, dtype=torch.float64).reshape(6, 60, 2)
        xy = s[:12].repeat(60).reshape(60, 6, 2).permute(1, 0, 2) + 1e-3 * grid * torch.cos(s[12])
        scores = torch.sin(s[:6] + s[13])
        return [xy[None].numpy()], [scores[None].numpy()]
