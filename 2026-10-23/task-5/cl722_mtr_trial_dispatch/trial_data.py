"""Open the existing training caches through the deployed dataset reader."""
import hashlib
import pickle
from pathlib import Path

from unitraj.datasets.MTR_dataset import MTRDataset


MAP_FIELDS = ('map_polylines', 'map_polylines_mask', 'map_polylines_center')


def digest(path):
    sha = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            sha.update(block)
    return sha.hexdigest()


class ExistingTrainingCache(MTRDataset):
    def __init__(self, root, file_list_digest, h5_name, capacity, slice_to=None):
        root = Path(root)
        if root.resolve(strict=True) != root:
            raise ValueError(f'noncanonical cache root: {root}')
        manifest = root / 'file_list.pkl'
        actual = digest(manifest)
        if actual != file_list_digest:
            raise ValueError(f'training manifest SHA-256 expected={file_list_digest} observed={actual}')
        with manifest.open('rb') as supplied:
            self.data_loaded = pickle.load(supplied)
        self.data_loaded_keys = list(self.data_loaded)
        h5 = root / h5_name
        if h5.resolve(strict=True) != h5 or not h5.is_file():
            raise ValueError(f'noncanonical HDF5 input: {h5}')
        for record in self.data_loaded.values():
            if Path(record['h5_path']).name != h5_name:
                raise ValueError('manifest row has an unexpected HDF5 basename')
            record['h5_path'] = str(h5)
        self.file_cache = {}
        self.capacity = capacity
        self.slice_to = slice_to

    def __getitem__(self, index):
        record = super().__getitem__(index)
        for field in MAP_FIELDS:
            value = record[field]
            if value.shape[0] != self.capacity:
                raise ValueError(f'{field} polyline count expected={self.capacity} observed={value.shape[0]}')
            if self.slice_to is not None:
                record[field] = value[:self.slice_to]
        return record
