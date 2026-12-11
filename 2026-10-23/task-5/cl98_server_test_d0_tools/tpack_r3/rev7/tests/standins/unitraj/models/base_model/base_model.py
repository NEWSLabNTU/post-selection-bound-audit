"""STAND-IN of the real base_model.py: the same two project imports and the same base class name.  test_autobot_route.py runs the real file."""
import pytorch_lightning as pl

import unitraj.datasets.common_utils as common_utils  # noqa: F401
import unitraj.utils.visualization as visualization  # noqa: F401


class BaseModel(pl.LightningModule):
    pass
