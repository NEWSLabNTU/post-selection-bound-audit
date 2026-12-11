"""The digest-bound CL286 prefix selector shared by K and the later reader."""

import numpy as np

from cl807_frozen import ANALYSIS_SHA, exact_definitions


aligned_mask = exact_definitions('cl286_analysis.py', ANALYSIS_SHA, {'N_ALIGNED'}, {'aligned_mask'},
                                 {'np': np})['aligned_mask']
