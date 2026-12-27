import sys, importlib.util as u
print(sys.version)
for m in ('numpy','scipy','torch','h5py','google.protobuf','tensorflow','metadrive','scenarionet','omegaconf','tqdm'):
    try:
        s = u.find_spec(m)
    except Exception as e:
        s = None
    print(m, 'present' if s else 'absent')
import numpy; print(numpy.__version__)
