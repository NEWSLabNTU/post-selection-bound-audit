"""Read the frozen MTR group order and keep each physical sample identity checkable."""

import json
from pathlib import Path

import mtr_runtime


CORE_FIELDS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
PHYSICAL_FIELDS = ('scenario_id', 'center_objects_id')


def training_root(path, options):
    if options['purpose'] == 'smoke':
        allowed = Path('/home/thsxw/labdrive_home/cl820_sample1024')
    elif options['dataset'] == 'womd':
        allowed = Path('/mnt/evo/thsxw/mtr_formal_241_evo_20261202/products')
    elif options['dataset'] == 'nuplan':
        allowed = Path('/tmp3/thsxw_cl722_supp06_20261129')
    else:
        raise ValueError('Unknown MTR dataset')
    root = Path(path)
    if not root.is_relative_to(allowed) or root.resolve(strict=True) != root:
        raise ValueError(f'Training path leaves its authorized dataset root: {path}')
    return root


def physical_value(value):
    if getattr(value, 'shape', None) in ((), (1,)):
        value = value.item()
    return value.decode('utf-8') if isinstance(value, bytes) else str(value)


def check_prefix(actual, accepted):
    observed = [(row['scenario_id'], row['center_objects_id']) for row in actual]
    expected = [(row['scenario_id'], row['center_objects_id']) for row in accepted]
    if observed != expected:
        raise ValueError('Physical sample order disagrees with the registered ordered manifest')


def load_order(binding, roots, options):
    path = mtr_runtime.bound(binding)
    root_by_id = {root['root_id']: root for root in roots}
    ordered = []
    physical, groups = set(), set()
    with path.open(encoding='utf-8') as handle:
        for line in handle:
            row = json.loads(line)
            group = row['root_id'], row['record_key']
            identity = tuple(row[key] for key in PHYSICAL_FIELDS)
            if group in groups or identity in physical:
                raise ValueError('Repeated record group or physical sample in frozen order')
            root = root_by_id[row['root_id']]
            if row['artifact_sha256'] != root['artifact_sha256'] or row['h5_name'] != '0.h5':
                raise ValueError('Frozen row points to the wrong input artifact')
            groups.add(group)
            physical.add(identity)
            ordered.append(row)
    if len(ordered) != sum(root['h_count'] for root in roots):
        raise ValueError('Frozen order count differs from bound root totals')
    return ordered


def make_dataset(native_dataset, np, values):
    options = values['mtr']
    roots = values['train_roots']
    paths = {root['root_id']: training_root(root['h5_dir'], options) / '0.h5' for root in roots}
    rows = load_order(options['order'], roots, options)

    class OrderedMTRDataset(native_dataset):
        def __init__(self):
            self.file_cache = {}
            self.data_loaded_keys = [(row['root_id'], row['record_key']) for row in rows]
            self.data_loaded = {group: {'h5_path': str(paths[group[0]])} for group in self.data_loaded_keys}
            self.identity_rows = rows
            self.mount_id = mtr_runtime.mount_identity(options['mount'])

        def check_mount(self):
            if mtr_runtime.mount_identity(options['mount']) != self.mount_id:
                raise mtr_runtime.MountLost('lab drive mount changed while consuming the frozen order')

        def __getitem__(self, index):
            self.check_mount()
            root, key = self.data_loaded_keys[index]
            file_path = str(paths[root])
            try:
                if file_path not in self.file_cache:
                    for opened in self.file_cache.values():
                        opened.close()
                    self.file_cache.clear()
                    self.file_cache[file_path] = self._get_file(file_path)
                group = self.file_cache[file_path][key]
                record = {name: group[name][()] for name in group}
            except OSError as exc:
                if options['mount'] is not None:
                    raise mtr_runtime.MountLost(f'lab drive I/O error at ordered sample {index}') from exc
                raise
            record = {name: value.decode('utf-8') if isinstance(value, np.bytes_) else value
                      for name, value in record.items()}
            actual = {name: physical_value(record[name]) for name in PHYSICAL_FIELDS}
            check_prefix([actual], [self.identity_rows[index]])
            if record['map_polylines'].shape[0] != 768 or record['obj_trajs'].shape[0] != 32:
                raise ValueError(f'Unexpected native MTR tensor caps at ordered sample {index}')
            return record

    return OrderedMTRDataset()


def project_rows(rows):
    return [{key: row[key] for key in CORE_FIELDS} for row in rows]


def report_mount_error(values, error):
    options = values['mtr']
    path = Path(options['mount_status_path'])
    root = Path(values['write_domain'])
    if not path.is_relative_to(root) or not path.parent.is_dir() or path.parent.resolve() != path.parent:
        raise ValueError('Mount status path leaves the admitted task write domain') from error
    with path.open('xb') as handle:
        handle.write(mtr_runtime.canonical({'status': 'lab drive 掛載斷了', 'identity': options['registered_identity'],
                                           'attempt': values['run_identity'], 'diagnostic': str(error)}))
