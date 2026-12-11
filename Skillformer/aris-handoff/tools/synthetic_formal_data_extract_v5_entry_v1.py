"""Named shim for the synthetic driver that invokes formal_data_extract_v5.main."""
import multiprocessing

from synthetic_formal_extract_v5_entry_v1 import main


if __name__ == "__main__":
    multiprocessing.freeze_support()
    raise SystemExit(main())
