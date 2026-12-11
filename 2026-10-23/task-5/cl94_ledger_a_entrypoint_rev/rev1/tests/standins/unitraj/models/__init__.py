"""STAND-IN model: not AutoBot.  A tiny network with dropout, Adam and MultiStepLR, so RNG, optimizer and scheduler state are real."""
import os

import pytorch_lightning as pl
import torch
from torch.optim.lr_scheduler import MultiStepLR


class StandInModel(pl.LightningModule):
    def __init__(self, config):
        super().__init__()
        self.config = config
        self.net = torch.nn.Sequential(torch.nn.Linear(4, 8), torch.nn.ReLU(), torch.nn.Dropout(0.1), torch.nn.Linear(8, 2))

    def forward(self, batch):
        inputs = batch['input_dict']
        prediction = self.net(inputs['x'].float())
        return prediction, torch.nn.functional.mse_loss(prediction, inputs['y'].float())

    def training_step(self, batch, batch_idx):
        at = os.environ.get('CL89_STANDIN_NONDET_AT_BATCH')
        if at is not None and batch_idx == int(at):
            raise RuntimeError('stand-in: operation does not have a deterministic implementation')
        _prediction, loss = self.forward(batch)
        return loss

    def configure_optimizers(self):
        optimizer = torch.optim.Adam(self.parameters(), lr=self.config['learning_rate'], eps=0.0001)
        return [optimizer], [MultiStepLR(optimizer, milestones=self.config['learning_rate_sched'], gamma=0.5)]


def build_model(config):
    return StandInModel(config=config)
