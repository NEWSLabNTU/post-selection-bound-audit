"""CPU-only verification of the released MTR scheduler compatibility adapter."""

import ast
import hashlib
import inspect
import sys
from pathlib import Path

import torch


root = Path.cwd()
sys.path.insert(0, str(root))
from trial_train_r5 import accept_legacy_scheduler_verbosity


def scheduler_factory():
    source = root / 'src/unitraj/models/mtr/MTR.py'
    raw = source.read_bytes()
    print('NATIVE_MTR_SOURCE', hashlib.sha256(raw).hexdigest())
    parsed = ast.parse(raw, filename=str(source))
    model = next(node for node in parsed.body if isinstance(node, ast.ClassDef) and node.name == 'MotionTransformer')
    method = next(node for node in model.body if isinstance(node, ast.FunctionDef) and node.name == 'configure_optimizers')
    print('NATIVE_SETUP_LINES', method.lineno, method.end_lineno)
    compiled = compile(ast.Module(body=[method], type_ignores=[]), str(source), 'exec')
    symbols = {'torch': torch}
    exec(compiled, symbols)
    return symbols[method.name]


class Fixture(torch.nn.Linear):
    config = {'learning_rate_sched': [2, 4], 'lr_decay': 0.5, 'lr_clip': 0.0003,
              'learning_rate': 0.001, 'weight_decay': 0.01}


def rates(optimizer, scheduler):
    values = [scheduler.get_last_lr()[0]]
    for _ in range(5):
        optimizer.step()
        scheduler.step()
        values.append(scheduler.get_last_lr()[0])
    return values


def main():
    assert torch.cuda.is_available() is False
    native_configure = scheduler_factory()
    scheduler_cls = torch.optim.lr_scheduler.LambdaLR
    original = scheduler_cls.__init__
    signature = inspect.signature(original)
    print('TORCH', torch.__version__, 'LAMBDA_LR_SIGNATURE', signature)
    assert 'verbose' not in signature.parameters
    try:
        native_configure(Fixture(1, 1))
    except TypeError as exc:
        assert str(exc) == "LambdaLR.__init__() got an unexpected keyword argument 'verbose'"
        print('NATIVE_FAILURE_REPRODUCED', str(exc))
    else:
        raise AssertionError('Native call did not reproduce the observed API error')
    with accept_legacy_scheduler_verbosity():
        optimizers, schedulers = native_configure(Fixture(1, 1))
        optimizer, scheduler = optimizers[0], schedulers[0]
        assert type(optimizer) is torch.optim.AdamW
        assert type(scheduler) is scheduler_cls
        assert optimizer.param_groups[0]['weight_decay'] == 0.01
        observed = rates(optimizer, scheduler)
    assert scheduler_cls.__init__ is original
    expected = [0.001, 0.001, 0.0005, 0.0005, 0.0003, 0.0003]
    print('LEARNING_RATE', 'observed=', observed, 'expected=', expected)
    assert observed == expected
    with accept_legacy_scheduler_verbosity():
        try:
            scheduler_cls(optimizer, lambda epoch: 1, verbose=False)
        except TypeError as exc:
            print('UNEXPECTED_VERBOSE_REJECTED', str(exc))
        else:
            raise AssertionError('Unexpected verbose input was accepted')
    assert scheduler_cls.__init__ is original
    print('CL722_R5_CPU_COMPATIBILITY_PASS')


if __name__ == '__main__':
    main()
