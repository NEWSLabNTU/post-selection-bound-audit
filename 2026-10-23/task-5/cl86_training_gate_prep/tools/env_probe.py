"""CL v0.86 P2 environment probe: package metadata only.

Reads distribution metadata with importlib.metadata; never imports torch,
lightning or h5py (no CUDA initialisation, no GPU access, nothing installed).
"""
import json
import sys
import importlib.metadata as md

NAMES = ['torch', 'lightning', 'pytorch-lightning', 'pytorch_lightning', 'lightning-fabric',
         'h5py', 'numpy', 'hydra-core', 'omegaconf', 'wandb', 'PyYAML', 'scipy']


def probe():
    found = {}
    for name in NAMES:
        try:
            dist = md.distribution(name)
            found[name] = {'version': dist.version,
                           'location': str(dist.locate_file(''))}
        except md.PackageNotFoundError:
            found[name] = None
    return {
        'executable': sys.executable,
        'version': sys.version,
        'flags_dont_write_bytecode': sys.flags.dont_write_bytecode,
        'imported_heavy_modules': sorted(m for m in ('torch', 'lightning', 'pytorch_lightning', 'h5py')
                                         if m in sys.modules),
        'packages': found,
    }


if __name__ == '__main__':
    print(json.dumps(probe(), ensure_ascii=True, indent=1))
