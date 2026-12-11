# NDPNet: Perceiving the Near, Reasoning the Distant

### Coherent Long-Horizon Trajectory Prediction for Autonomous Driving

<div align="center">

[![Paper](https://img.shields.io/badge/Paper-CVPR_2026-red)](https://openaccess.thecvf.com/content/CVPR2026/papers/Hu_Perceiving_the_Near_Reasoning_the_Distant_Coherent_Long-Horizon_Trajectory_Prediction_CVPR_2026_paper.pdf)
[![License](https://img.shields.io/badge/License-Apache_2.0-green)](LICENSE)

</div>

This repository is the official implementation of the **CVPR 2026** paper:

> **Perceiving the Near, Reasoning the Distant: Coherent Long-Horizon Trajectory Prediction for Autonomous Driving**

[Hua Hu](https://github.com/HuaHu-yizhou)<sup>1</sup>, [Zikang Zhou](https://github.com/ZikangZhou)<sup>1</sup>, Qian Zhou<sup>1</sup>, [Zihao Wen](https://github.com/MosquitoStar)<sup>1</sup>, Junjie Hu<sup>2</sup>, Xinhong Chen<sup>1</sup>, Zhengmin Jiang<sup>1</sup>, Yung-Hui Li<sup>3</sup>, [Jianping Wang](https://www.cs.cityu.edu.hk/~jianwang/index.html)<sup>1</sup>

<sup>1</sup>City University of Hong Kong &nbsp;|&nbsp; <sup>2</sup>Information Technology R&D Innovation Center of Peking University &nbsp;|&nbsp; <sup>3</sup>Hon Hai Research Institute

---

## 🚀 News

- **[2026/03]** Our paper has been accepted by **CVPR 2026**! 🏆

- **[2026/07]** We release the code, training scripts, and pretrained checkpoints! 🎉

---

## ✨ Key Features

- **Dual-stage architecture** that decouples near- and distant-horizon modeling into specialized pathways
- **Dedicated transition module** ensuring smooth temporal bridging between near and distant futures
- **Motion-aware coherence loss** that explicitly embeds kinematic priors to enforce trajectory consistency
- **State-of-the-art performance** — ranks 1st in both minFDE₆ and minADE₆ on WOMD across all standard horizons (3s, 5s, 8s), without ensemble or NMS
---

## 📊 Results

### Waymo Open Motion Dataset (WOMD)
- During the rebuttal, the reviewer kindly helped resolve the issue where the non-holonomic system could not utilize the Motion-Aware Coherence Loss. The results below present the fixed WOMD outcomes at epoch 31, demonstrating a significant improvement in softmAP.

| Horizon | minADE (K=6) | minFDE (K=6) | MR (K=6) | soft-mAP |
| :---: | :---: | :---: | :---: | :---: |
| 3s | 0.2405 | 0.4398 | 0.1009 | 0.5528 |
| 5s | 0.4682 | 0.9053 | 0.1226 | 0.4320 |
| 8s | 0.8404 | 1.7513 | 0.1480 | 0.3665 |
| Avg | 0.5164 | 1.0321 | 0.1238 | 0.4504 |
---

### Argoverse 2

| minFDE (K=6) | minFDE (K=1) | minADE (K=6) | minADE (K=1) | MR (K=6) | MR (K=1) | brier-minFDE (K=6) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1.17 | 4.08 | 0.61 | 1.62 | 0.14 | 0.56 | 1.83 |

---

## 📦 Pretrained Checkpoints

We provide pretrained checkpoints on Hugging Face 🤗:

| Dataset | Checkpoint |
| :---: | :--- |
| WOMD | [NDPNet](https://huggingface.co/Pahok/NDPNet) |

---

## 🛠 Installation


### Setup

```bash
# Clone the repository
git clone <repo>
cd NDPNet

# Create conda environment from environment.yml
conda env create -f environment.yml
conda activate NDPNet
```

---

## 🚂 Training on Waymo

### Data Preparation

Download the [Waymo Open Motion Dataset (v1.3.0)](https://waymo.com/open/) and organize as follows:

```
/path/to/waymo_data/
└── scenario/
    ├── training/
    ├── validation/
    └── testing/
```

### Launch Training

```bash
python train.py \
    --root /path/to/waymo_open_dataset_v_1_3_0/scenario/ \
    --train_batch_size 8 \
    --val_batch_size 8 \
    --test_batch_size 8 \
    --devices 4 \
    --num_historical_steps 11 \
    --num_future_steps 80 \
    --num_recurrent_steps_lat 2 \
    --num_recurrent_steps_prox 2 \
    --num_proximal_steps 30 \
    --pl2pl_radius 200 \
    --pl2a_radius 25 \
    --a2a_radius 25 \
    --pl2m_radius 200 \
    --a2m_radius 200 \
    --pose_lr 0.5 \
    --head_lr 0.1 \
    --pose_ac \
    --head_ac
```

</details>

---

## 🧪 Testing

```bash
python test.py \
    --root /path/to/waymo_data \
    --ckpt_path /path/to/checkpoint.ckpt
```


---

## 📚 Citation

If you find this work useful, please cite our paper:

```bibtex
@inproceedings{hu2026perceiving,
  title={Perceiving the Near, Reasoning the Distant: Coherent Long-Horizon Trajectory Prediction for Autonomous Driving},
  author={Hu, Hua and Zhou, Zikang and Zhou, Qian and Wen, Zihao and Hu, Junjie and Chen, Xinhong and Jiang, Zhengmin and Li, Yung-Hui and Wang, Jianping},
  booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition},
  pages={24875--24884},
  year={2026}
}
```

You may also cite the QCNet baseline:

```bibtex
@inproceedings{zhou2023query,
  title={Query-centric trajectory prediction},
  author={Zhou, Zikang and Wang, Jianping and Li, Yung-Hui and Huang, Yu-Kai},
  booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition},
  pages={17863--17873},
  year={2023}
}
```

---

## 📄 License

This project is licensed under the **Apache License, Version 2.0**. See [LICENSE](LICENSE) for details.

This codebase is built upon [QCNet](https://github.com/ZikangZhou/QCNet) (CVPR 2023).
