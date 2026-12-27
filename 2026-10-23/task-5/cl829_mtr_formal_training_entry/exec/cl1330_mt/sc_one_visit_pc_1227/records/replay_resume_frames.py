"""Only a local stand-in. Never interpret the input request as code."""
import hashlib,sys
from pathlib import Path
def digest(b):return hashlib.sha256(b).hexdigest()
def replay():
    if digest(Path(__file__).read_bytes())!=sys.argv[1]:return 11
    if digest(sys.stdin.buffer.read())!='55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c':return 12
    stream=Path(__file__).resolve().parent/'resource_standins_bound/positive/custody/packet/stdout.txt'
    data=stream.read_bytes()
    if digest(data)!='c28b5940fd50c99124ccd04e36e52f6374f64665b1eb848d09fc8d2b718c669a':return 13
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    if digest(Path(__file__).read_bytes())!=sys.argv[1]:return 14
    return 0
if __name__=='__main__':sys.exit(replay())
