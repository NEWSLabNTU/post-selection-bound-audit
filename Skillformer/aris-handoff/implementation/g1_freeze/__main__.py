"""Entry point: python -m g1_freeze --contract ... (prints a report, writes nothing)."""

import sys

from .freeze_validator import main

sys.exit(main())
