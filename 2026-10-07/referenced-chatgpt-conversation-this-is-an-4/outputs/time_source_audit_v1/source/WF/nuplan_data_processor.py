import ssl
import certifi

# 修复Windows SSL证书问题 - 强制使用certifi证书
_original_ssl_create = ssl.create_default_context
def _patched_ssl_create(purpose=ssl.Purpose.SERVER_AUTH, *, cafile=None, capath=None, cadata=None):
    if cafile is None and capath is None and cadata is None:
        cafile = certifi.where()
    return _original_ssl_create(purpose, cafile=cafile, capath=capath, cadata=cadata)
ssl.create_default_context = _patched_ssl_create

import os
import certifi
os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()
os.environ["PYTHONHTTPSVERIFY"] = "0"

from Wayformer.wf_dataset import NuplanDataset
from Wayformer.utils import config

if __name__ == "__main__":
    args = config('wayformer.1')
    args.save_config('config')
    dataset = NuplanDataset(
        config=args,
        mode='train',
        to_screen=True,
        num_workers=4,
        reuse_cache=False,
        shuffle=True,
        val_ratio=0.2
    )
    val_dataset = NuplanDataset(
        config=args,
        mode='val',
        to_screen=True,
        num_workers=6,
        reuse_cache=False,
        shuffle=False,
        val_ratio=0.2
    )
    #initialize config file
    
for i in range(3):
    sample = dataset[i]
    print("future label shape:",sample['labels'].shape,"road matrix shape:",sample['matrix'].shape)