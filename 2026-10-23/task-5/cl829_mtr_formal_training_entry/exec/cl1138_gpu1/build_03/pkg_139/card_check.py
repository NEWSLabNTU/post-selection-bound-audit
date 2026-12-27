"""CL1133 H-3, one host: which card does a process of this environment see?   usage: CUDA_VISIBLE_DEVICES=<uuid> runtime/bin/python -B card_check.py
Asks the card for its UUID the way the ledger programs do and compares with the name given and with nvidia-smi. No tensor, no forward pass."""
import host_check
import noise_share as w
print("CARD_CHECK", host_check.card_in_use(w.b), "listed", host_check.card_in_use(w.b) in host_check.gpu_uuids(), "cuda", w.b.torch.cuda.is_available(), flush=True)
