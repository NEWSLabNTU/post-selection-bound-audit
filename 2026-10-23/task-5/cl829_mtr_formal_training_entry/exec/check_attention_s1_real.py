"""One real WOMD microbatch under the preregistered minimal S1 criterion."""

import json
import sys
import time
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'archive_entry_r2'))
import train_entry as entry
import attention_reference as reference
import numpy as np
import torch


def cpu(tensor):
    return tensor.detach().cpu().numpy()


def independent_baseline(kind, inputs, upstream):
    """Enumerate native local slots independently and sum FP64 products on CPU."""
    _, key_counts, query_batch, pairs, first, second = inputs
    counts, batch, slots = (cpu(item).astype(np.int64) for item in (key_counts, query_batch, pairs))
    left, right, gradient = (cpu(item) for item in (first, second, upstream))
    for value in (left, right, gradient):
        if value.dtype != np.float32 or not np.isfinite(value).all():
            raise ValueError('S1 requires finite captured FP32 inputs and upstream gradients')
    offsets = np.concatenate(([0], np.cumsum(counts[:-1])))
    first_sum = np.zeros(left.shape, dtype=np.float64)
    first_abs = np.zeros_like(first_sum)
    second_sum = np.zeros(right.shape, dtype=np.float64)
    second_abs = np.zeros_like(second_sum)
    incoming = np.zeros(right.shape[0], dtype=np.int64)
    # Keep temporary products near one million elements. No reference grouping is used.
    width = right.shape[1] * right.shape[2]
    query_chunk = max(1, (1 << 20) // (slots.shape[1] * width))
    for begin in range(0, slots.shape[0], query_chunk):
        local_queries, positions = np.nonzero(slots[begin:begin + query_chunk] >= 0)
        queries = local_queries + begin
        keys = offsets[batch[queries]] + slots[queries, positions]
        np.add.at(incoming, keys, 1)
        if kind == 'weight':
            coefficient = gradient[queries, positions].astype(np.float64)[..., None]
            products = coefficient * right[keys].astype(np.float64)
            np.add.at(first_sum, queries, products)
            np.add.at(first_abs, queries, np.abs(products))
            products = coefficient * left[queries].astype(np.float64)
            np.add.at(second_sum, keys, products)
            np.add.at(second_abs, keys, np.abs(products))
        else:
            coefficient = gradient[queries].astype(np.float64)
            products = coefficient * right[keys].astype(np.float64)
            first_sum[queries, positions] = products.sum(axis=-1, dtype=np.float64)
            first_abs[queries, positions] = np.abs(products).sum(axis=-1, dtype=np.float64)
            products = coefficient * left[queries, positions].astype(np.float64)[..., None]
            np.add.at(second_sum, keys, products)
            np.add.at(second_abs, keys, np.abs(products))
    first_count = ((slots >= 0).sum(axis=1)[:, None, None] if kind == 'weight'
                   else ((slots >= 0) * right.shape[-1])[..., None])
    return ((first_sum, first_abs, first_count),
            (second_sum, second_abs, incoming[:, None, None]))


def compare_gradient(observed, baseline):
    y, absolute_sum, counts = baseline
    actual = cpu(observed).astype(np.float64)
    n = np.broadcast_to(counts, y.shape)
    gamma = (n * 2.0**-24) / (1 - n * 2.0**-24)
    budget = 2 * gamma * absolute_sum + 8 * n * 2.0**-126
    error = np.abs(actual - y)
    zero = (n == 0) | (absolute_sum == 0)
    finite = np.isfinite(actual) & np.isfinite(y) & np.isfinite(absolute_sum)
    passed = finite & np.where(zero, actual == 0, error <= budget)
    utilization = np.divide(error, budget, out=np.zeros_like(error), where=budget > 0)
    utilization[zero & (actual != 0)] = np.inf
    utilization[~finite] = np.inf
    location = np.unravel_index(int(np.argmax(utilization)), y.shape)
    index = tuple(int(value) for value in location)
    return {'passed': bool(passed.all()), 'elements': int(y.size),
            'failed_elements': int((~passed).sum()), 'max_budget_utilization': float(utilization[location]),
            'location': index, 'n': int(n[location]), 'max_n': int(n.max()),
            'S64': float(absolute_sum[location]), 'Y': float(y[location]),
            'output': float(actual[location]), 'absolute_error': float(error[location]),
            'budget': float(budget[location])}


class Comparison:
    def __init__(self, output):
        self.output = output
        self.phase = None
        self.forwards = []
        self.backwards = []
        self.started = time.monotonic()

    def write(self, row):
        with (self.output / 'comparisons.jsonl').open('a', encoding='utf-8') as stream:
            stream.write(json.dumps(row, sort_keys=True) + '\n')
        print('CL829_S1_CALL', json.dumps(row, sort_keys=True), flush=True)

    @contextmanager
    def forward_checks(self, model, v2):
        original_weight = v2.AttentionWeightComputation.forward
        original_value = v2.AttentionValueComputation.forward

        class ReferenceWeight(torch.autograd.Function):
            forward = staticmethod(original_weight)
            backward = staticmethod(reference._weight_backward)

        class ReferenceValue(torch.autograd.Function):
            forward = staticmethod(original_value)
            backward = staticmethod(reference._value_backward)

        def checked(kind, original, replacement):
            def forward(ctx, *inputs):
                native = original(ctx, *inputs)
                alternative = replacement.apply(*inputs)
                equal = torch.equal(native.contiguous().view(torch.uint8), alternative.contiguous().view(torch.uint8))
                info = {'call': len(self.forwards), 'kind': kind, 'phase': self.phase,
                        'first_shape': list(inputs[4].shape), 'second_shape': list(inputs[5].shape),
                        'pair_shape': list(inputs[3].shape), 'forward_bitwise_equal': bool(equal)}
                ctx.s1_info = info
                self.forwards.append(info)
                if not equal:
                    torch.save({'inputs': [item.detach().cpu() for item in inputs],
                                'native': native.detach().cpu(), 'reference': alternative.detach().cpu()},
                               self.output / 'forward_failure.pt')
                    raise ValueError('S1 paired forward output differs')
                return native
            return forward

        def enter(phase):
            def before(_module, _args):
                self.phase = phase
            return before

        def leave(_module, _args, _result):
            self.phase = None

        handles = []
        for phase, name in (('encoder', 'context_encoder'), ('decoder', 'motion_decoder')):
            module = getattr(model, name)
            handles.extend((module.register_forward_pre_hook(enter(phase)), module.register_forward_hook(leave)))
        try:
            with patch.object(v2.AttentionWeightComputation, 'forward', staticmethod(checked('weight', original_weight, ReferenceWeight))), \
                    patch.object(v2.AttentionValueComputation, 'forward', staticmethod(checked('value', original_value, ReferenceValue))):
                yield
        finally:
            for handle in handles:
                handle.remove()

    def attach(self, loss):
        seen, nodes, pending = set(), [], [loss.grad_fn]
        while pending:
            node = pending.pop()
            if node is None or node in seen:
                continue
            seen.add(node)
            if type(node).__name__ in ('AttentionWeightComputationBackward', 'AttentionValueComputationBackward'):
                nodes.append(node)
            pending.extend(child for child, _ in node.next_functions)
        handles = []
        for node in nodes:
            inputs = tuple(node.for_backwards[6:])
            info = dict(node.s1_info)

            def compare(native_gradients, upstreams, inputs=inputs, info=info):
                start = time.monotonic()
                upstream, = upstreams
                kind = info['kind']
                _, counts, batch, pairs, first, second = inputs
                with torch.no_grad():
                    gradients = (reference.weight_backward(counts, batch, pairs, first, second, upstream)
                                 if kind == 'weight' else reference.value_backward(counts, batch, pairs, first, second, upstream))
                    baselines = independent_baseline(kind, inputs, upstream)
                    names = ('query', 'key') if kind == 'weight' else ('weight', 'value')
                    results = {}
                    for name, native, alternative, baseline in zip(names, native_gradients[4:], gradients, baselines):
                        results[name] = {'native': compare_gradient(native, baseline),
                                         'reference': compare_gradient(alternative, baseline)}
                    passed = all(item['passed'] for pair in results.values() for item in pair.values())
                    row = dict(info, gradients=results, passed=passed, seconds=time.monotonic() - start)
                    self.backwards.append(row)
                    self.write(row)
                    if not passed:
                        torch.save({'info': info, 'inputs': [item.detach().cpu() for item in inputs],
                                    'upstream': upstream.detach().cpu(),
                                    'native': [item.detach().cpu() for item in native_gradients[4:]],
                                    'reference': [item.detach().cpu() for item in gradients], 'comparison': row},
                                   self.output / ('numerical_failure_%03d.pt' % info['call']))
                        raise ValueError('S1 numerical criterion failed')
            handles.append(node.register_hook(compare))
        return handles


def main():
    output = ROOT / 's1_minimal'
    output.mkdir()
    config = ROOT / 's2_bound.json'
    expected, = sys.argv[1:]
    if entry.sha256_file(config) != expected:
        raise ValueError('The original native microbatch configuration changed')
    document = json.loads(config.read_bytes())
    options = document.pop('mtr')
    values = entry.entry_config.resolve(document, 'segment')
    entry.entry_config.check_flow(values, 'segment', 'segment')
    values['mtr'] = entry.mtr_runtime.check_options(values, options, 'segment', entry.STARTUP)
    entry.entry_determinism.check_required_env(values['required_process_env'])
    rt = entry.load_runtime(values)
    imports = entry.entry_env.import_report(sys.modules, values['bound_import_sha256'],
        values['site_pth_bindings']['purelib'], values['unitraj_root'], rt.torch, True,
        entry.STARTUP['heavy_modules_at_first_line'], options['extra_purelib'])
    unmatched = entry.entry_env.evaluate_environment(imports['issues'], values['approved_environment_exceptions'])['unmatched']
    if imports['sha_problems'] or unmatched:
        raise ValueError({'sha': imports['sha_problems'], 'unmatched': unmatched})
    events = entry.EventBuffer()
    entry.entry_determinism.apply_mode(rt.torch, values['deterministic'], values['benchmark'])
    rt.torch.set_float32_matmul_precision(values['float32_matmul_precision'])
    entry.entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
    entry.check_gpu_bus(rt, values, events)
    cfg = entry.resolve_model_config(rt, values)
    model = rt.build_model(cfg)
    initial = entry.mtr_runtime.component_digests({'state_dict': model.state_dict(), 'optimizer_states': [],
        'lr_schedulers': [], 'cl89_rng': {}, 'epoch': 0, 'global_step': 0}, torch, np)
    (output / 'initial_model_digests.json').write_bytes(entry.mtr_runtime.canonical(initial))
    dataset, _ = entry.build_data(rt, values, cfg, events)
    samples = dataset.identity_rows[:64]
    (output / 'sample_manifest.jsonl').write_bytes(b''.join(entry.mtr_runtime.canonical(row) for row in samples))
    generator = torch.Generator().manual_seed(values['seed'])
    tracking = entry.entry_samples.IdentityTrackingDataset(dataset)
    loader = entry.build_loader(rt, values, tracking, list(range(64)), generator)
    batch, = loader
    assert batch.pop('cl89_sample_indices') == list(range(64)) and batch['batch_size'] == 64
    model = model.train().to(torch.device('cuda:0'))
    batch = model.transfer_batch_to_device(batch, torch.device('cuda:0'), 0)
    from unitraj.models.mtr.ops.attention import attention_utils_v2 as v2
    observer = Comparison(output)
    print('CL829_S1_BEGIN', json.dumps({'config_sha256': expected, 'microbatch': 64, 'seed': values['seed'],
          'reference_sha256': entry.sha256_file(Path(reference.__file__)),
          'script_sha256': entry.sha256_file(Path(__file__)), 'training': model.training,
          'samples_sha256': entry.sha256_file(output / 'sample_manifest.jsonl'), 'events': events.pending}, sort_keys=True), flush=True)
    with observer.forward_checks(model, v2):
        _, loss = model(batch)
        handles = observer.attach(loss)
        try:
            (loss / 4).backward()
        finally:
            for handle in handles:
                handle.remove()
    assert len(observer.forwards) == len(observer.backwards) and observer.forwards
    assert {row['phase'] for row in observer.forwards} == {'encoder', 'decoder'}
    assert {row['kind'] for row in observer.forwards} == {'weight', 'value'}
    summary = {'result': 'PASS', 'forward_calls': len(observer.forwards), 'backward_calls': len(observer.backwards),
               'seconds': time.monotonic() - observer.started, 'microbatches': 1, 'optimizer_steps': 0,
               'forward_bitwise_equal': all(row['forward_bitwise_equal'] for row in observer.forwards),
               'peak_allocated_bytes': torch.cuda.max_memory_allocated(),
               'peak_reserved_bytes': torch.cuda.max_memory_reserved()}
    (output / 'summary.json').write_bytes(entry.mtr_runtime.canonical(summary))
    print('CL829_S1_SUMMARY', json.dumps(summary, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
