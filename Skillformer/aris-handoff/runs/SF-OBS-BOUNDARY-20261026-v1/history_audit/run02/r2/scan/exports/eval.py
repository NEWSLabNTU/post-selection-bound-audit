import torch
import argparse
from pathlib import Path
from tqdm import tqdm
import matplotlib.pyplot as plt
import numpy as np
from utils.data_utils import create_map_raster, draw_trajectory
import os

from Wayformer.wayformer_config import config as wayformer_config
from Wayformer.wayformer import WayformerPL
from Wayformer.utils import config, batch_list_to_batch_tensors
from Wayformer.wf_dataset import NuplanDataset
from torch.utils.data import DataLoader

if __name__ == "__main__":
    import time
    import random

    eval_seed = int(time.time()) % 1000
    torch.manual_seed(eval_seed)
    random.seed(eval_seed)
    print(f"Evaluation using seed: {eval_seed}")

    parser = argparse.ArgumentParser()
    parser.add_argument('--ckpt', type=str)
    parser.add_argument('--use_sampling', action='store_true', default=True,
                        help='Use sampling for trajectory generation')
    # 1. 新增 --visualize 开关以及保存数量限制
    parser.add_argument('--visualize', action='store_true', help='Visualize predicted trajectories')
    parser.add_argument('--max_vis_num', type=int, default=10, help='Max number of images to save')
    user_args = parser.parse_args()

    res_path = Path(user_args.ckpt).parent.parent / 'eval.txt'
    print(res_path)

    # 如果开启了可视化，创建 plots 存放目录
    vis_dir = Path(user_args.ckpt).parent.parent / 'plots'
    if user_args.visualize:
        vis_dir.mkdir(exist_ok=True, parents=True)
        print(f"Visualization enabled. Figures will be saved to: {vis_dir}")

    model: WayformerPL = WayformerPL.load_from_checkpoint(
        checkpoint_path=user_args.ckpt,
        weights_only=False
    )
    model.to('cuda:0')
    model.eval()

    args = model.config
    val_data = NuplanDataset(args, 'val', reuse_cache=True, val_ratio=0.1)
    val_loader = DataLoader(
        val_data,
        batch_size=args.batch_size,
        shuffle=True,
        num_workers=args.data_workers // 2,
        collate_fn=batch_list_to_batch_tensors
    )
    num_samples = 0
    ADEs = []
    FDEs = []
    missed = 0
    saved_img_count = 0

    for i, batch in enumerate(tqdm(val_loader)):
        # 计算评估指标
        metrics = model.evaluate_model(batch, k=6)
        ADEs.append(metrics.minADE)
        FDEs.append(metrics.minFDE)
        missed += metrics.missed
        num_samples += len(batch)

        # 可视化绘图逻辑
        if user_args.visualize and saved_img_count < user_args.max_vis_num:
            with torch.no_grad():
                # 直接通过 evaluate_model 提取或通过内部 API 获取轨迹，避免直接对 0 维 Tensor 索引
                preds = model(batch)

                # 安全判空与解包
                if isinstance(preds, (tuple, list)):
                    for elem in preds:
                        if isinstance(elem, torch.Tensor) and elem.ndim >= 2:
                            pred_trajs_all = elem
                            break
                    else:
                        pred_trajs_all = preds[0]
                elif isinstance(preds, dict):
                    pred_trajs_all = preds.get('out', preds.get('pred', next(iter(preds.values()))))
                else:
                    pred_trajs_all = preds

                for b_idx, item in enumerate(batch):
                    if saved_img_count >= user_args.max_vis_num:
                        break

                    # 校验 pred_trajs_all 的维度，确保不是 0 维标量
                    if not isinstance(pred_trajs_all, torch.Tensor) or pred_trajs_all.ndim == 0:
                        continue

                    fig, ax = plt.subplots(figsize=(10, 10))

                    # ----------------- 1. 矢量地图 (Vector Map) 渲染 -----------------
                    rendered_map = False

                    if isinstance(item, dict):
                        # 情况 A: item 中存有未拼接的 vector_map 字典 ('lanes', 'crosswalks', 'route_lanes')
                        if 'vector_map' in item:
                            v_map = item['vector_map']
                            for key, label_name, color, style in [
                                ('lanes', 'Lanes', 'gray', '-'),
                                ('crosswalks', 'Crosswalks', 'orange', ':'),
                                ('route_lanes', 'Route Lanes', 'limegreen', '--')
                            ]:
                                if key in v_map:
                                    lines = v_map[key]
                                    for line in lines:
                                        if len(line) > 0:
                                            ax.plot(line[:, 0], line[:, 1], color=color, linestyle=style, alpha=0.5,
                                                    linewidth=1.2)
                            rendered_map = True

                        # 情况 B: item 中存有 VectorNet 拼接后的 POLYLINE_FEATURES (N, 8)
                        # 格式为 [start_x, start_y, end_x, end_y, ..., subgraph_ID]
                        elif 'POLYLINE_FEATURES' in item or 'polyline_features' in item:
                            poly_feat = item.get('POLYLINE_FEATURES', item.get('polyline_features'))
                            poly_np = poly_feat.cpu().numpy() if isinstance(poly_feat, torch.Tensor) else np.array(
                                poly_feat)

                            if poly_np.ndim == 2 and poly_np.shape[1] >= 4:
                                # 逐段绘制矢量线段
                                for segment in poly_np:
                                    x_start, y_start, x_end, y_end = segment[:4]
                                    # 过滤全 0 的 padding 线段
                                    if not (x_start == 0 and y_start == 0 and x_end == 0 and y_end == 0):
                                        ax.plot([x_start, x_end], [y_start, y_end], color='lightgray', alpha=0.6,
                                                linewidth=1.0)
                                rendered_map = True

                    # 情况 C: 如果是普通张量降级 (如果确实有栅格特征，做平滑背景)
                    if not rendered_map and isinstance(item, dict) and 'map_raster' in item:
                        map_data = item['map_raster']
                        map_np = map_data.cpu().numpy() if isinstance(map_data, torch.Tensor) else np.array(map_data)
                        if map_np.ndim >= 2:
                            m_min, m_max = map_np.min(), map_np.max()
                            if m_max > m_min:
                                map_np = (map_np - m_min) / (m_max - m_min)
                            if map_np.ndim == 3:
                                map_np = map_np.mean(axis=0 if map_np.shape[0] < map_np.shape[2] else -1)
                            ax.imshow(map_np, cmap='bone', extent=[-50, 50, -50, 50], origin='lower', zorder=0,
                                      alpha=0.3)

                    # ----------------- 2. 绘制 Ground Truth (真实轨迹 - 红色实线) -----------------
                    if isinstance(item, dict) and 'labels' in item:
                        gt_data = item['labels']
                    elif isinstance(item, (list, tuple)):
                        gt_data = item[-1]
                    else:
                        gt_data = item

                    gt_traj = gt_data.cpu().numpy() if isinstance(gt_data, torch.Tensor) else np.array(gt_data)

                    if gt_traj.ndim >= 2:
                        ax.plot(gt_traj[:, 0], gt_traj[:, 1], color='red', linewidth=3.0, label='Ground Truth',
                                zorder=5)
                        ax.scatter(gt_traj[0, 0], gt_traj[0, 1], color='red', s=70, edgecolors='black',
                                   label='Start (Ego)', zorder=6)

                    # ----------------- 3. 绘制 Top-K 预测轨迹 (预测轨迹 - 蓝色虚线) -----------------
                    if pred_trajs_all.ndim > b_idx:
                        pred_data = pred_trajs_all[b_idx]
                        pred_trajs = pred_data.cpu().numpy() if isinstance(pred_data, torch.Tensor) else np.array(
                            pred_data)

                        if pred_trajs.ndim == 2:
                            pred_trajs = np.expand_dims(pred_trajs, axis=0)

                        if pred_trajs.ndim == 3:
                            for k in range(pred_trajs.shape[0]):
                                ax.plot(
                                    pred_trajs[k, :, 0], pred_trajs[k, :, 1],
                                    color='dodgerblue', linestyle='--', alpha=0.85, linewidth=2.0,
                                    label='Prediction' if k == 0 else "", zorder=4
                                )

                    # ----------------- 4. 坐标轴与美化 -----------------
                    ax.set_xlim([-40, 40])
                    ax.set_ylim([-40, 40])

                    ax.set_title(f"Scenario {saved_img_count + 1} Vector Map & Trajectory", fontsize=14,
                                 fontweight='bold')
                    ax.set_xlabel("X (m)", fontsize=11)
                    ax.set_ylabel("Y (m)", fontsize=11)
                    ax.legend(loc='upper right', frameon=True, facecolor='white', framealpha=0.9)
                    ax.axis('equal')
                    ax.grid(True, linestyle=':', alpha=0.5, color='gray')

                    plt.savefig(vis_dir / f"sample_{saved_img_count + 1}.png", bbox_inches='tight', dpi=200)
                    plt.close(fig)

                    saved_img_count += 1

    missRate = missed / num_samples
    ADE = sum(ADEs) / len(ADEs)
    FDE = sum(FDEs) / len(FDEs)

    with open(res_path, 'w') as f:
        f.write(f'minADE: {ADE}\nminFDE: {FDE}\nmissRate: {missRate}\n')

    print(f"\nEvaluation finished!")
    print(f"minADE: {ADE:.4f}, minFDE: {FDE:.4f}, missRate: {missRate:.4f}")
    if user_args.visualize:
        print(f"Saved {saved_img_count} plot images in: {vis_dir}")