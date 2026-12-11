from torch import Tensor


def mse_loss(left, right):
    return Tensor(((left.data - right.data) ** 2).mean())
