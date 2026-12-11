"""Measure the full deployed forward and the pre-loss prediction boundary."""
import time

import torch

from trial_stats import elapsed_seconds, rate


def to_gpu(value):
    if isinstance(value, torch.Tensor):
        return value.to(device='cuda:0')
    if isinstance(value, dict):
        return {key: to_gpu(item) for key, item in value.items()}
    return value


def mtr_predictions(model, batch):
    encoded = model.context_encoder(batch)
    output = model.motion_decoder(encoded)
    return {'predicted_probability': output['pred_scores'], 'predicted_trajectory': output['pred_trajs']}


def wayformer_predictions(model, batch):
    inputs = batch['input_dict']
    agents, mask, maps = inputs['obj_trajs'], inputs['obj_trajs_mask'], inputs['map_polylines']
    index = inputs['track_index_to_predict']
    ego = torch.gather(agents, 1, index.view(-1, 1, 1, 1).repeat(1, 1, *agents.shape[-2:])).squeeze(1)
    ego_mask = torch.gather(mask, 1, index.view(-1, 1, 1).repeat(1, 1, mask.shape[-1])).squeeze(1)
    model_input = {
        'ego_in': torch.cat([ego, ego_mask.unsqueeze(-1)], dim=-1),
        'agents_in': torch.cat([agents, mask.unsqueeze(-1)], dim=-1).transpose(1, 2),
        'roads': torch.cat([maps, inputs['map_polylines_mask'].unsqueeze(-1)], dim=-1),
    }
    output = model._forward(model_input)
    output['dataset_name'] = inputs['dataset_name']
    output['predicted_probability'] = torch.nn.functional.softmax(output['predicted_probability'], dim=-1)
    return output


def partitions(rows, size):
    return [rows[index:index + size] for index in range(0, len(rows), size)]


def preload(dataset, count):
    if len(dataset) < count or count < 128 or count % 128:
        raise ValueError(f'evaluation training-record count must be a batch-128 multiple, observed={count}')
    rows = [dataset[index] for index in range(count)]
    dataset.close_files()
    return rows


def test_cuda_synchronization():
    torch.cuda.synchronize()
    clock = time.perf_counter
    begin = clock()
    torch.cuda._sleep(100_000_000)
    unsynchronized = clock() - begin
    torch.cuda.synchronize()
    synchronized = clock() - begin
    if not synchronized > unsynchronized:
        raise RuntimeError('synthetic CUDA delay was not observable at the synchronization boundary')
    return {'queue_seconds': unsynchronized, 'elapsed_seconds': synchronized}


def evaluate(model, dataset, rows, model_name, seed):
    model = model.cuda().eval()
    no_loss = mtr_predictions if model_name == 'MTR' else wayformer_predictions
    readings = []
    with torch.no_grad():
        for batch_size, warmup, iterations in ((1, 8, 128), (128, 3, 12)):
            pieces = partitions(rows, batch_size)
            for representation in ('gpu_resident', 'ram_collate_transfer'):
                # In the GPU-resident case a single collated batch is reused. Neither
                # collation nor device transfer enters its timed interval.
                resident = to_gpu(dataset.collate_fn(pieces[0])) if representation == 'gpu_resident' else None
                for boundary in ('native_forward_with_loss', 'final_predictions_without_loss'):
                    samples = 0
                    elapsed = 0.0
                    for index in range(warmup + iterations):
                        def forward():
                            batch = resident
                            if batch is None:
                                batch = to_gpu(dataset.collate_fn(pieces[index % len(pieces)]))
                            if boundary == 'native_forward_with_loss':
                                return model(batch)
                            return no_loss(model, batch)
                        output, duration = elapsed_seconds(forward, torch.cuda.synchronize)
                        del output
                        if index >= warmup:
                            elapsed += duration
                            samples += batch_size
                    readings.append({'input_boundary': representation, 'forward_boundary': boundary,
                                     'batch_size': batch_size, 'warmup_batches': warmup, 'timed_batches': iterations,
                                     'elapsed_seconds': elapsed, 'samples': samples,
                                     'samples_per_second': rate(samples, elapsed)})
                del resident
    return {'model': model_name, 'random_initialization_seed': seed, 'distinct_training_rows_preloaded': len(rows),
            'disk_during_timed_loops': False, 'cuda_delay_check': test_cuda_synchronization(), 'throughput': readings}
