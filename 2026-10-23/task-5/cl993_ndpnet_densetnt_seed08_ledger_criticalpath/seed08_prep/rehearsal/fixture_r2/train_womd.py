"""NDPNet WOMD single-center supervision and fixed-final-epoch training entry."""
import argparse
import hashlib
import json
import os
import time
from pathlib import Path

from womd_data import FUTURE, HISTORY, OrderedTrainingDataset
import pytorch_lightning as pl
import torch
from pytorch_lightning.callbacks import ModelCheckpoint
from torch_geometric.loader import DataLoader

from losses.motion_consistency_loss import compute_head_dynamic_loss, compute_pose_dynamic_loss
from predictors import NDPNet


def matches_at_score_horizons(pred, target, heading, velocity):
    """Keep the published 3s/5s matching tolerances and speed adjustment."""
    inds = [29, 49]
    delta = pred[:, :, inds] - target[:, None, inds]
    h = heading[:, inds]
    rotation = torch.stack((h.cos(), -h.sin(), h.sin(), h.cos()), dim=-1).reshape(h.shape + (2, 2))
    local = torch.matmul(delta.transpose(1, 2), rotation)
    speed = torch.linalg.vector_norm(velocity, dim=-1)
    scale = ((speed - 1.4) * 0.5 / (11.0 - 1.4) + 0.5).clamp(0.5, 1.0)
    tolerances = target.new_tensor([[2.0, 1.0], [3.6, 1.8]])
    return (local.abs() < tolerances[None, :, None, :] * scale[:, None, None, None]).all(-1).any(1)


class CenterNDPNet(NDPNet):
    def center_losses(self, data, pred):
        a = data["agent"]
        center = a.target_mask
        labels = a.target[center]
        mask = a.loss_valid[center]
        pi = pred["pi"][center]
        proposed = torch.cat((pred["loc_propose_pos_all"][center], pred["scale_propose_pos_all"][center]), -1)
        refined = torch.cat((pred["loc_refine_pos"][center], pred["scale_refine_pos"][center]), -1)
        truth = labels[..., :2]
        distance = torch.linalg.vector_norm(refined[..., :2] - truth[:, None], dim=-1)
        best = (distance * mask[:, None]).sum(-1).argmin(-1)
        index = torch.arange(len(best), device=best.device)
        refined_best = refined[index, best]

        def regression(traj):
            terms = self.reg_loss(traj, truth).sum(-1) * mask
            return (terms.sum(0) / mask.sum(0).clamp_min(1)).mean()

        transition_mask = mask & torch.cat((torch.ones_like(mask[:, :1]), mask[:, :-1]), 1)
        dynamics = dict(traj_refine_best=refined_best, gt_target=labels, reg_mask=transition_mask,
                        loss_steps=FUTURE, num_agents=len(best), device=best.device, output_dim=2,
                        agent_type=a.type[center])
        pose = compute_pose_dynamic_loss(**dynamics, abs_vel=a.abs_vel[center],
                                         num_historical_steps=HISTORY, dt=self.dt, pose_lr=self.pose_lr)
        head = compute_head_dynamic_loss(**dynamics, output_head=False, head_lr=self.head_lr)
        heading = a.heading[center, HISTORY:] - a.heading[center, HISTORY - 1:HISTORY]
        ignore = matches_at_score_horizons(refined[..., :2], truth, heading, a.velocity[center, HISTORY - 1, :2])
        ignore[index, best] = False
        cls_mask = mask[:, [29, 49]].all(1, keepdim=True) & ~ignore
        label = torch.zeros_like(pi)
        label[index, best] = 1
        classification = 10 * (self.cls_loss(pi, label) * cls_mask).sum() / cls_mask.sum().clamp_min(1)
        return dict(propose=regression(proposed[index, best]), refine=regression(refined_best),
                    classification=classification, pose=pose, heading=head)

    def training_step(self, data, batch_idx):
        parts = self.center_losses(data, self(data))
        loss = sum(parts.values())
        self.log("train_loss", loss, on_step=False, on_epoch=True, batch_size=int(data.num_graphs))
        return loss


def build_model():
    parser = argparse.ArgumentParser()
    NDPNet.add_model_specific_args(parser)
    args = parser.parse_args(("--num_historical_steps 21 --num_future_steps 60 --loss_steps 60 "
                              "--num_recurrent_steps_lat 2 --num_recurrent_steps_prox 2 --num_proximal_steps 30 "
                              "--pl2pl_radius 200 --pl2a_radius 25 --a2a_radius 25 --pl2m_radius 200 --a2m_radius 200 "
                              "--pose_ac --head_ac --pose_lr 0.5 --head_lr 0.1").split())
    return CenterNDPNet(**vars(args))


def center_prediction(model, graph):
    out = model(graph)
    center = graph["agent"].target_mask
    modes = out["loc_refine_pos"][center]
    scores = out["pi"][center].sigmoid()
    top1 = modes[torch.arange(len(scores), device=scores.device), scores.argmax(-1), :30]
    return modes, scores, top1


class MemoryPeaks(pl.Callback):
    """Record PyTorch allocator peaks for the full training process and resumed epochs."""
    def __init__(self, output, seed, measurement):
        self.output = output
        self.seed = seed
        self.measurement = measurement
        self.allocated = self.reserved = 0
        self.batch_number = self.rows = 0
        self.identities = hashlib.sha256()
        self.first_update_at = None
        self.cuda_device = None
        self.optimizer_state_parameters = 0

    def state_dict(self):
        return {"allocated": self.allocated, "reserved": self.reserved}

    def load_state_dict(self, state):
        self.allocated = max(self.allocated, state["allocated"])
        self.reserved = max(self.reserved, state["reserved"])

    def on_fit_start(self, trainer, model):
        device = trainer.strategy.root_device
        if device.type == "cuda":
            self.cuda_device = device
            previous = self.output / "gpu_memory.jsonl"
            if previous.exists():
                for line in previous.read_text().splitlines():
                    sample = json.loads(line)
                    self.allocated = max(self.allocated, sample["peak_allocated_bytes"])
                    self.reserved = max(self.reserved, sample["peak_reserved_bytes"])
            # Include live model tensors when starting a fresh process. Older
            # process peaks were restored with the checkpoint callback state.
            torch.cuda.reset_peak_memory_stats(device)

    def on_train_start(self, trainer, model):
        if self.measurement:
            torch.cuda.synchronize(model.device)
            self.started_at = time.perf_counter()

    def on_train_batch_start(self, trainer, model, batch, batch_idx):
        self.batch_number = batch_idx + 1
        if self.measurement:
            agent = batch["agent"]
            ids = agent.id[agent.target_mask].tolist()
            for scene, center in zip(batch.scenario_id, ids):
                self.identities.update(f"{scene}/{center}\n".encode())
            self.rows += len(ids)

    def on_train_batch_end(self, trainer, model, outputs, batch, batch_idx):
        if self.measurement and trainer.global_step == 1 and self.first_update_at is None:
            torch.cuda.synchronize(model.device)
            self.first_update_at = time.perf_counter()
            self.first_update_rows = self.rows

    def record(self, trainer, model, event):
        # Lightning moves the module back to the CPU before its fit-end hooks.
        device = self.cuda_device
        if device is None:
            return
        self.allocated = max(self.allocated, torch.cuda.max_memory_allocated(device))
        self.reserved = max(self.reserved, torch.cuda.max_memory_reserved(device))
        device_info = torch.cuda.get_device_properties(device)
        visible = os.environ.get("CUDA_VISIBLE_DEVICES", "")
        uuid = visible if visible.startswith("GPU-") else str(getattr(device_info, "uuid", "unknown"))
        record = dict(event=event, seed=self.seed, scope="four_updates" if self.measurement else "formal",
                      formal_epochs_completed=0 if self.measurement else trainer.current_epoch + int(event == "epoch_end"),
                      optimizer_updates=trainer.global_step, microbatch_in_epoch=self.batch_number,
                      gpu_uuid=uuid, device=device_info.name,
                      peak_allocated_bytes=self.allocated, peak_reserved_bytes=self.reserved,
                      peak_allocated_GiB=self.allocated / 2**30, peak_reserved_GiB=self.reserved / 2**30)
        if self.measurement:
            if trainer.optimizers:
                self.optimizer_state_parameters = max(self.optimizer_state_parameters, len(trainer.optimizers[0].state))
            record.update(rows=self.rows, ordered_physical_digest=self.identities.hexdigest(),
                          optimizer_state_parameters=self.optimizer_state_parameters)
            if self.first_update_at is not None and event != "oom":
                torch.cuda.synchronize(device)
                end = time.perf_counter()
                record.update(training_seconds=end-self.started_at,
                              after_first_update_rows_per_second=(self.rows-self.first_update_rows)/(end-self.first_update_at))
        with (self.output / "gpu_memory.jsonl").open("a", encoding="utf-8") as sink:
            sink.write(json.dumps(record, sort_keys=True) + "\n")
        print("GPU_MEMORY", json.dumps(record), flush=True)

    def on_train_epoch_end(self, trainer, model):
        self.record(trainer, model, "epoch_end")

    def on_fit_end(self, trainer, model):
        self.record(trainer, model, "fit_end")

    def on_exception(self, trainer, model, exception):
        if isinstance(exception, torch.cuda.OutOfMemoryError):
            self.record(trainer, model, "oom")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stores", type=Path)
    parser.add_argument("cohort", type=Path)
    parser.add_argument("seed", type=int, choices=(20261006, 20261007, 20261008))
    parser.add_argument("output", type=Path)
    parser.add_argument("--batch-size", type=int, required=True)
    parser.add_argument("--accumulate", type=int, default=1)
    parser.add_argument("--workers", type=int, default=0)
    parser.add_argument("--accelerator", choices=("gpu", "cpu"), default="gpu")
    parser.add_argument("--resume-last", action="store_true")
    parser.add_argument("--measure-four-updates", action="store_true",
                        help="Measure GPU memory over the global order prefix in a separate short run")
    parser.add_argument("--measure-start-row", type=int, default=0,
                        help="First global order row for a four-update window, aligned to an optimizer update")
    args = parser.parse_args()
    if args.measure_four_updates and (args.resume_last or args.accelerator != "gpu"):
        parser.error("The four-update measurement uses a fresh GPU process")
    if args.measure_start_row and (not args.measure_four_updates or args.measure_start_row < 0 or
                                   args.measure_start_row % (args.batch_size * args.accumulate)):
        parser.error("A measurement offset must align to a positive global optimizer-update boundary")
    pl.seed_everything(args.seed, workers=True)
    order = args.cohort / f"order_{args.seed}.jsonl"
    dataset = OrderedTrainingDataset(args.stores, order)
    model = build_model()
    source = dataset
    if args.measure_four_updates:
        stop = min(len(dataset), args.measure_start_row + args.batch_size * args.accumulate * 4)
        source = torch.utils.data.Subset(dataset, range(args.measure_start_row, stop))
    loader = DataLoader(source, batch_size=args.batch_size, shuffle=False, num_workers=args.workers,
                        persistent_workers=args.workers > 0)
    binding = dict(seed=args.seed, epochs=32, history=HISTORY, future=FUTURE,
                   order_sha256=hashlib.sha256(order.read_bytes()).hexdigest(), members=len(dataset),
                   batch_size=args.batch_size, accumulate=args.accumulate,
                   scope="four_updates" if args.measure_four_updates else "formal")
    if args.measure_four_updates:
        binding["first_order_row"] = args.measure_start_row
    args.output.mkdir(parents=True, exist_ok=args.resume_last)
    identity = args.output / "training_config.json"
    if args.resume_last:
        if json.loads(identity.read_text()) != binding:
            raise ValueError("Training membership, order or optimizer batch configuration changed on resume")
    else:
        identity.write_text(json.dumps(binding, sort_keys=True) + "\n", encoding="utf-8")
    callbacks = [MemoryPeaks(args.output, args.seed, args.measure_four_updates)]
    if not args.measure_four_updates:
        callbacks.append(ModelCheckpoint(dirpath=str(args.output), save_top_k=0, save_last=True,
                                         every_n_epochs=1, save_on_train_epoch_end=True, enable_version_counter=False))
    trainer = pl.Trainer(accelerator=args.accelerator, devices=1, logger=False, callbacks=callbacks,
                         enable_checkpointing=not args.measure_four_updates, enable_progress_bar=False,
                         num_sanity_val_steps=0, limit_val_batches=0, max_epochs=1 if args.measure_four_updates else 32,
                         limit_train_batches=4 * args.accumulate if args.measure_four_updates else 1.0,
                         accumulate_grad_batches=args.accumulate, default_root_dir=str(args.output))
    trainer.fit(model, train_dataloaders=loader, ckpt_path=str(args.output / "last.ckpt") if args.resume_last else None)
    if args.measure_four_updates:
        if trainer.global_step != 4:
            raise ValueError(f"Expected four complete optimizer updates, got {trainer.global_step}")
        return
    final = args.output / "epoch32.ckpt"
    trainer.save_checkpoint(str(final))
    print(json.dumps({"checkpoint": str(final), "completed_epochs": trainer.current_epoch, "members": len(dataset),
                      "seed": args.seed, "effective_batch": args.batch_size * args.accumulate}))


if __name__ == "__main__":
    main()

