"""Namespace for the synthetic torch.nn.functional import."""


class Module:
    """Allow native class definitions to load without instantiating them."""

    def __init__(self):
        raise AssertionError("native training is outside this synthetic codec fixture")
