"""CL v0.99: a picklable toy dataset for DataLoader worker processes on a spawn platform.  SYNTHETIC, tests only."""


class ToyDataset:
    def __init__(self, n):
        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, idx):
        return {'x': float(idx)}

    def collate_fn(self, records):
        return {'input_dict': {'x': [r['x'] for r in records]}}
