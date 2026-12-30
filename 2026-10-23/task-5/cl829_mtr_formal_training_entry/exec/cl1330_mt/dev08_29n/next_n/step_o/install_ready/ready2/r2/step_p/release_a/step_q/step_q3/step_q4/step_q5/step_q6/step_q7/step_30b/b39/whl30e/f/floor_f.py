"""Input to the offline assembler. No network or installed-software probe."""
# Each edge is a top-level import or the mandatory try-import on the entry path.
# h5py/_hl/dataset.py:22 and h5py/_hl/base.py:26-27 need no additional names.
EDGES = {
 'h5py/__init__.py': {25:'_errors',45:'_conv',50:'h5z',
    56:'h5a h5d h5ds h5f h5fd h5g h5r h5s h5t h5p h5z h5pl',72:'_selector',73:'h5'},
 'h5py/_hl/files.py': {23:'h5 h5f h5p h5i h5fd _objects'},
 'h5py/_hl/group.py': {20:'h5 h5f h5g h5i h5o h5r h5t h5l h5p'},
 'h5py/_hl/dataset.py': {22:'h5 h5s h5t h5r h5d h5p h5fd h5ds _selector'},
 'h5py/_hl/base.py': {26:'_objects',27:'h5d h5i h5r h5p h5f h5t h5s'}}
API = {'File':'h5py._hl.files.File','HardLink':'h5py._hl.group.HardLink',
       'Dataset':'h5py._hl.dataset.Dataset'}
REQUIRED = sorted({'h5py.'+m for d in EDGES.values() for line in d.values() for m in line.split()})
OPTIONAL = ['h5py._npystrings','h5py._proxy','h5py.defs','h5py.h5ac','h5py.utils']
