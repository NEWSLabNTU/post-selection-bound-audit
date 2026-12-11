"""Use the formal entry's selected-module route on the prepared task copy."""
import importlib
import importlib.machinery
import importlib.util
import sys
from pathlib import Path


def install_route_packages(root):
    root = Path(root)
    package_root = root / 'unitraj'
    initializer = package_root / '__init__.py'
    if package_root.resolve(strict=True) != package_root or not package_root.is_dir():
        raise ValueError('noncanonical UniTraj source root')
    if initializer.exists() or initializer.is_symlink():
        raise ValueError('unexpected UniTraj root initializer')
    path = str(root)
    if path not in sys.path:
        sys.path.insert(0, path)
    unitraj = importlib.import_module('unitraj')
    if unitraj.__spec__.origin is not None or list(unitraj.__path__) != [str(package_root)]:
        raise ValueError(f'unexpected UniTraj namespace sources: {list(unitraj.__path__)}')

    for short in ('datasets', 'models'):
        directory = package_root / short
        if directory.resolve(strict=True) != directory or not directory.is_dir():
            raise ValueError(f'noncanonical UniTraj routed package: {directory}')
        name = 'unitraj.' + short
        module = sys.modules.get(name)
        if module is None:
            spec = importlib.machinery.ModuleSpec(name, None, is_package=True)
            spec.submodule_search_locations = [str(directory)]
            module = importlib.util.module_from_spec(spec)
            sys.modules[name] = module
            setattr(unitraj, short, module)
        if module.__spec__.origin is not None or list(module.__path__) != [str(directory)]:
            raise ValueError(f'unexpected {name} route: {list(module.__path__)}')
