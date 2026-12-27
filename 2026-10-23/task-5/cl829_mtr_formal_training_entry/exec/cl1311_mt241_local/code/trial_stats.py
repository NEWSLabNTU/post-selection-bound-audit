"""Phase B measurements and checks shared by the CL722 trial entry points."""
import math
import statistics
import time


NATIVE_STEP = ('training_step', 'forward', 'decoder_loss', 'training_log_info',
               'backward', 'gradient_clip', 'optimizer_step')


def elapsed_seconds(operation, synchronize, clock=time.perf_counter):
    synchronize()
    start = clock()
    value = operation()
    synchronize()
    elapsed = clock() - start
    return value, elapsed


def rate(samples, elapsed):
    if not isinstance(samples, int) or samples <= 0 or not math.isfinite(elapsed) or elapsed <= 0:
        raise ValueError(f'invalid measured numerator or duration: samples={samples} elapsed={elapsed}')
    return samples / elapsed


def summary(values):
    ordered = sorted(values)
    if not ordered or any(not math.isfinite(value) or value < 0 for value in ordered):
        raise ValueError('invalid or empty duration vector')

    def percentile(proportion):
        position = (len(ordered) - 1) * proportion
        left = int(position)
        fraction = position - left
        return ordered[left] + fraction * (ordered[min(left + 1, len(ordered) - 1)] - ordered[left])

    return {'n': len(ordered), 'mean': statistics.mean(ordered), 'p50': percentile(0.5),
            'p90': percentile(0.9), 'p95': percentile(0.95)}


def check_native_step(observed):
    expected = set(NATIVE_STEP)
    actual = set(observed)
    if actual != expected:
        raise ValueError(f'native-step mismatch: missing={sorted(expected - actual)} extra={sorted(actual - expected)}')


def check_trial_dimensions(observed, batch, polylines):
    expected = (batch, polylines)
    if tuple(observed) != expected:
        raise ValueError(f'trial input dimensions expected={expected} observed={tuple(observed)}')


def check_mig(observed, required):
    if observed != required:
        raise ValueError(f'GPU 0 MIG UUID expected={required} observed={observed}')
