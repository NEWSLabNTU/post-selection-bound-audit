"""Exercise the S2 attribution checker on float64 CPU autograd fixtures only."""

import json

import torch

import attribute_native_backward as attribution


def operation(name, vary):
    counter = [0]
    def forward(ctx, value):
        ctx.for_backwards = (0,) * 6 + (value,) * 6
        return value.clone()
    def backward(ctx, gradient):
        counter[0] += 1
        return gradient * (counter[0] if vary else 1)
    return type(name, (torch.autograd.Function,), {'forward': staticmethod(forward), 'backward': staticmethod(backward)})


class Model(torch.nn.Module):
    def __init__(self, function):
        super().__init__()
        self.scale = torch.nn.Parameter(torch.ones((), dtype=torch.float64))
        self.function = function
    def forward(self, batch):
        value = self.scale * torch.ones(batch['batch_size'], dtype=torch.float64)
        return None, self.function.apply(value).sum()


def main():
    torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.benchmark = False
    for name in ('AttentionWeightComputation', 'AttentionValueComputation'):
        result = attribution.repeat_backward(Model(operation(name, True)), {'batch_size': 64})
        observed = result['observed_difference'] and all(item['first_different']['type'] == name + 'Backward'
                      for item in result['observations'][1:])
        print('ATTRIBUTION_FIXTURE', json.dumps({'case': name, 'observed': observed, 'expected': True}))
        if not observed:
            raise ValueError('The synthetic attention-node attribution fixture failed')
    for name, vary, expected_message in [('OutsideComputation', True, 'outside native attention'),
                                         ('AttentionWeightComputation', False, 'did not observe a divergence')]:
        observed = None
        try:
            attribution.repeat_backward(Model(operation(name, vary)), {'batch_size': 64})
        except ValueError as error:
            observed = str(error)
        print('ATTRIBUTION_NEGATIVE_FIXTURE', json.dumps({'case': name, 'vary': vary,
               'observed_refusal': observed, 'expected_contains': expected_message}))
        if observed is None or expected_message not in observed:
            raise ValueError('The synthetic negative attribution fixture was not rejected as specified')
    print('ATTRIBUTION_FIXTURES_RESULT PASS float64_cpu_only')


if __name__ == '__main__':
    main()
