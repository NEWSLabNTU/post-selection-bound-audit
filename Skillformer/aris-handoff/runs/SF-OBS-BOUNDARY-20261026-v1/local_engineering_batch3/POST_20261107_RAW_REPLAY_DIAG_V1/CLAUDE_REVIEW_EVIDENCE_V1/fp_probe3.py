"""Claude local probe 3: isolate nn.MultiheadAttention with a float 0/1 attn_mask, fp32 vs fp64 (CPU)."""
import torch, math
from torch import nn
torch.manual_seed(0); torch.set_num_threads(1)
B, L, E, H = 162, 20, 256, 2
attn32 = nn.MultiheadAttention(E, H, dropout=0.1, batch_first=True).eval()
attn64 = nn.MultiheadAttention(E, H, dropout=0.1, batch_first=True).double().eval(); attn64.load_state_dict(attn32.state_dict())
x = torch.randn(B // H, L, E)
mask = (torch.rand(B, L, L) > 0.5).float()
def run(m, xx, mk):
    return m(xx, xx, xx, attn_mask=mk, need_weights=False)[0].double()
rel = lambda a, b: float((a - b).norm() / b.norm())
for name, mk32, mk64 in [("float01 mask", mask, mask), ("float01 mask cast64", mask, mask.double()),
                         ("no mask", None, None), ("bool mask", mask.bool(), mask.bool())]:
    print(name, rel(run(attn32, x, mk32), run(attn64, x.double(), mk64)))
# manual reference: additive semantics in fp64
o_ref = run(attn64, x.double(), mask.double())
print("grad-enabled vs no_grad fp32 (float01):", end=" ")
with torch.no_grad():
    try: print(rel(run(attn32, x, mask), o_ref))
    except Exception as e: print("err", type(e).__name__)
zero = torch.zeros(B, L, L)
pad = torch.zeros(B, L, L); pad[:, :, 15:] = -1e5
for name, mk in [("zeros float32 mask", zero), ("-1e5 float32 mask", pad)]:
    a = run(attn64, x.double(), mk); b = run(attn64, x.double(), mk.double()); c = run(attn32, x, mk)
    print(name, "| fp64+mask32 vs fp64+mask64:", rel(a, b), "| fp32 vs fp64+mask64:", rel(c, b))
print(torch.__version__)
