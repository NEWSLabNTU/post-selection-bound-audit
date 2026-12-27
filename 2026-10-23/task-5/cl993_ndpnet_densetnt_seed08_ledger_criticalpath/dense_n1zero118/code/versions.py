import sys, numpy, torch, google.protobuf
print('python', sys.version.split()[0], sys.executable, 'numpy', numpy.__version__, 'torch', torch.__version__, 'cuda', torch.version.cuda,
      'cudnn', torch.backends.cudnn.version(), 'protobuf', google.protobuf.__version__)
