"""STAND-IN for h5py: the fixture "0.h5" is a pickle of {group: {name: numpy value}}.  This is not an HDF5 read."""
import pickle

import numpy as np


class _Dataset:
    def __init__(self, value):
        self.value = value
        self.dtype = np.asarray(value).dtype

    def __getitem__(self, key):
        return self.value


class _Group:
    def __init__(self, fields):
        self.fields = fields

    def keys(self):
        return self.fields.keys()

    def __getitem__(self, name):
        return _Dataset(self.fields[name])


class File:
    def __init__(self, path, mode='r'):
        if mode != 'r':
            raise ValueError('the stand-in is read-only')
        with open(path, 'rb') as handle:
            self.groups = pickle.load(handle)

    def __getitem__(self, name):
        return _Group(self.groups[name])

    def close(self):
        pass
