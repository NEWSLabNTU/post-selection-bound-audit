"""STAND-IN for pytorch_lightning.loggers."""


class CSVLogger:
    def __init__(self, save_dir, name=None):
        self.save_dir, self.name = save_dir, name
