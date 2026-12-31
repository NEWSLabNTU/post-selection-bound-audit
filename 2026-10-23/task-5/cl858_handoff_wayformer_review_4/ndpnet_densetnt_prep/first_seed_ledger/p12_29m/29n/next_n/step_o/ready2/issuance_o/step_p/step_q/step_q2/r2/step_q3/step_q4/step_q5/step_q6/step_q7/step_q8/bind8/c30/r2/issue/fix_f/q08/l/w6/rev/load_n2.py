"""Fresh NDPNet interpreter only. Never clear a cached module or substitute another R9."""
from pathlib import Path
from hashlib import sha256
import sys,importlib
D=Path(__file__).resolve().parent
N=D.parent/'29n'
T=D.parents[4]
R=T/'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
J=T/'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m'
SOURCES={
 'primitives':(R,'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb'),
 'r9_input':(R,'421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb'),
 'ndp_m':(D.parent,'16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3'),
 'reference_n':(N,'a17fc007a8871ec9b896c715abce386b74396f8e6d984fee74f545ffdd6fafa0'),
 'preflight_n':(N,'7f3c7cf34e13693d77ea02b1e5a8dbbf8a4890d40d754df883221fa505fe514b'),
 'reader_n':(N,'79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc'),
 'pair_n2':(D,'5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0'),
 'landing_pin':(D,'57dbcf4a6dc09b42f7492371865e40396555106f24d7838f941c826e64fcd76c'),
 'f029':(J,'63a77152179f9d4bf608b3fa11107cf2ea577d2308e4182fb31c7d2971377462'),
 'job29r2':(J/'r2','d67501685068249a226ed933147744bcc1b662ad565d40ade9e5daa8cbf22b45')}
def require(ok,k):
    if not ok: raise ValueError(k)
def empty(cache):
    require(not set(SOURCES).intersection(cache),'interpreter-not-empty')
def origin():
    for name,(base,h) in SOURCES.items():
        path=base/(name+'.py')
        require(sha256(path.read_bytes()).hexdigest()==h,'software')
        mod=sys.modules.get(name)
        require(mod is not None and Path(mod.__file__).resolve()==path,'module-origin')
    require(sys.modules['ndp_m'].r9 is sys.modules['r9_input'] and
            sys.modules['r9_input'].r is sys.modules['primitives'] and
            sys.modules['job29r2'].f.ndp is sys.modules['reader_n'].old,'module-object')
def load():
    require(sys.flags.isolated and sys.dont_write_bytecode,'isolation')
    empty(sys.modules)
    for name,(base,h) in SOURCES.items():
        require(sha256((base/(name+'.py')).read_bytes()).hexdigest()==h,'software')
    sys.path[:0]=list(map(str,(R,D,N,J,J/'r2')))
    # Bind the two potentially ambiguous names before the common stack extends sys.path.
    for name in ('primitives','r9_input','job29r2','reader_n','pair_n2','landing_pin'):
        importlib.import_module(name)
    origin()
