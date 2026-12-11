"""S2 graph-node attribution at the formal microbatch, using exact tensor digests."""

import hashlib
import json
import random
from copy import deepcopy

import numpy as np
import torch


ATTENTION_NODES = ('AttentionWeightComputationBackward', 'AttentionValueComputationBackward')


def digest_tensors(values):
    result = []
    for value in values:
        if value is None:
            result.append(None)
        elif isinstance(value, torch.Tensor):
            raw = value.detach().contiguous().reshape(-1).view(torch.uint8).cpu().numpy().tobytes()
            result.append({'dtype': str(value.dtype), 'shape': tuple(value.shape),
                           'sha256': hashlib.sha256(raw).hexdigest()})
        else:
            raise TypeError(f'Unexpected gradient-node input {type(value).__name__}')
    return result


def native_saved_inputs(node):
    if type(node).__name__ not in ATTENTION_NODES:
        return None
    # The original v2 autograd context stores its dimensions followed by the six forward inputs.
    return digest_tensors(node.for_backwards[6:])


def attach_graph(loss, stream):
    visited = set()
    nodes = []
    pending = [loss.grad_fn]
    while pending:
        node = pending.pop()
        if node is None or node in visited:
            continue
        visited.add(node)
        nodes.append(node)
        pending.extend(reversed([child for child, _ in node.next_functions]))
    handles = []
    for index, node in enumerate(nodes):
        name = type(node).__name__
        forward = native_saved_inputs(node)

        def completed(inputs, outputs, index=index, name=name, forward=forward):
            stream.append({'node': index, 'type': name, 'incoming': digest_tensors(outputs),
                           'outgoing': digest_tensors(inputs), 'native_forward_inputs': forward})

        handles.append(node.register_hook(completed))
    return handles


def repeat_backward(model, batch, repetitions=5):
    if batch['batch_size'] != 64 or repetitions < 5:
        raise ValueError('S2 uses a formal microbatch of 64 and at least five native backwards')
    if not torch.are_deterministic_algorithms_enabled() or torch.backends.cudnn.benchmark:
        raise ValueError('S2 needs the formal strict deterministic configuration')
    model_state = {key: value.detach().clone() for key, value in model.state_dict().items()}
    batch_template = deepcopy(batch)
    generator = {'python': random.getstate(), 'numpy': np.random.get_state(),
                 'torch': torch.get_rng_state(), 'cuda': torch.cuda.get_rng_state_all()}
    baseline = None
    observations = []
    try:
        for attempt in range(repetitions):
            model.load_state_dict(model_state, strict=True)
            random.setstate(generator['python'])
            np.random.set_state(generator['numpy'])
            torch.set_rng_state(generator['torch'])
            torch.cuda.set_rng_state_all(generator['cuda'])
            model.zero_grad(set_to_none=True)
            _, loss = model(deepcopy(batch_template))
            stream = []
            handles = attach_graph(loss, stream)
            try:
                (loss / 4).backward()
            finally:
                for handle in handles:
                    handle.remove()
            if baseline is None:
                baseline = stream
                observations.append({'attempt': attempt, 'nodes': len(stream), 'first_different': None})
                continue
            if len(stream) != len(baseline):
                raise ValueError('Autograd graph execution count differs between identical starts')
            first = next(((left, right) for left, right in zip(baseline, stream) if left != right), None)
            if first is None:
                observations.append({'attempt': attempt, 'nodes': len(stream), 'first_different': None})
                continue
            left, right = first
            if (left['node'] != right['node'] or left['type'] != right['type']
                    or left['type'] not in ATTENTION_NODES or left['incoming'] != right['incoming']
                    or left['native_forward_inputs'] != right['native_forward_inputs']):
                raise ValueError('First observed differing backward node is outside native attention or its inputs differ')
            observations.append({'attempt': attempt, 'nodes': len(stream), 'first_different':
                                 {'node': left['node'], 'type': left['type'], 'incoming': left['incoming'],
                                  'forward_inputs': left['native_forward_inputs'],
                                  'baseline_outgoing': left['outgoing'], 'observed_outgoing': right['outgoing']}})
    finally:
        model.load_state_dict(model_state, strict=True)
        model.zero_grad(set_to_none=True)
        random.setstate(generator['python'])
        np.random.set_state(generator['numpy'])
        torch.set_rng_state(generator['torch'])
        torch.cuda.set_rng_state_all(generator['cuda'])
    report = {'microbatch': 64, 'repetitions': repetitions, 'observations': observations,
              'observed_difference': any(row['first_different'] is not None for row in observations)}
    if not report['observed_difference']:
        raise ValueError('S2 did not observe a divergence to attribute')
    print(json.dumps(report, sort_keys=True), flush=True)
    return report
