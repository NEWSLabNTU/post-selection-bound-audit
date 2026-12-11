"""CL602 local test: a stand-in Trainer.  fit() trains a few steps in a way that consumes every random source the real run has (the loader
generator for sample order, the global torch state for a dropout-like mask, numpy and python random for a data-side draw), writes one row
per step with the loss as raw bytes, and at the end a checkpoint with the weights and every random state."""
import hashlib
import json
import random

import numpy as np
import torch


class Trainer:
    def __init__(self, steps, step_path, checkpoint_path):
        self.steps, self.step_path, self.checkpoint_path = steps, step_path, checkpoint_path

    def fit(self, model=None, train_dataloaders=None, ckpt_path=None):
        loader = train_dataloaders
        w = model.weight.numpy().astype(np.float64)
        with open(self.step_path, 'x', encoding='utf-8') as out:
            for step in range(self.steps):
                index = loader.generator.randint(len(loader.data))
                x = loader.data[index]
                mask = torch.rand_like_mask(w.size, 0.1)
                jitter = np.random.random() * 1e-3 + random.random() * 1e-3
                loss = float(np.sum((w * mask - x) ** 2)) + jitter
                w = w - 0.01 * 2 * (w * mask - x) * mask
                out.write(json.dumps({'epoch': 1, 'batch_idx': step, 'loss_hex': np.float32(loss).tobytes().hex(), 'index': index}) + '\n')
        model.weight = torch.Tensor(w.astype(np.float32))
        state = {'weights': model.weight.numpy().tobytes().hex(),
                 'torch': hashlib.sha256(torch.get_rng_state().numpy().tobytes()).hexdigest(),
                 'numpy': hashlib.sha256(repr(np.random.get_state()[2:]).encode() + np.random.get_state()[1].tobytes()).hexdigest(),
                 'python': hashlib.sha256(repr(random.getstate()).encode()).hexdigest(),
                 'loader': hashlib.sha256(loader.generator.get_state().numpy().tobytes()).hexdigest()}
        with open(self.checkpoint_path, 'x', encoding='utf-8') as out:
            json.dump(state, out, sort_keys=True)
