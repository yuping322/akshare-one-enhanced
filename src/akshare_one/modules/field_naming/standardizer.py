"""Compatibility import for the canonical core.field_mapping.standardizer module."""

import sys

from akshare_one.modules.core.field_mapping import standardizer as _implementation

sys.modules[__name__] = _implementation
