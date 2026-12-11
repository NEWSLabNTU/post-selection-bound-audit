import argparse,sys
def native_function(): pass
print('BEFORE',__name__,globals().get('__file__'),flush=True)
argparse.ArgumentParser().parse_args()
