import sys,os,socket,cryptography
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
print(sys.version.split()[0],cryptography.__version__,os.getuid(),socket.SO_PASSCRED,socket.SCM_CREDENTIALS)
