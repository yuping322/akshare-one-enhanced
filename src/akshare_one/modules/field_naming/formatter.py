"""Compatibility import for the canonical core.field_mapping.formatter module."""

import sys

from akshare_one.modules.core.field_mapping import formatter as _implementation

sys.modules[__name__] = _implementation
