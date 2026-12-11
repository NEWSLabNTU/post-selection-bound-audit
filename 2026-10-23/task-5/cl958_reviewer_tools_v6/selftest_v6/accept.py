"""Run once in a fresh delivery working directory. Stop at the first unexpected result."""
from common import *
from legacy import run as legacy
from properties import a5, entries, a7
from corpus import a2, a3, a4, a6

def main():
    print("A1 v5 baseline then v6", flush=True)
    eq("A1 legacy suite",legacy(),0)
    for fn in (a2, a6, a5, entries, a7, a3, a4):
        print("Start",fn.__name__,flush=True)
        fn()
    print("A1 through A7 complete", flush=True)

if __name__=="__main__":
    main()

