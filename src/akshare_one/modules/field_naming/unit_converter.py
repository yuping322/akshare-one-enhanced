"""Compatibility import for the canonical core.field_mapping.unit_converter module."""

import sys

from akshare_one.modules.core.field_mapping import unit_converter as _implementation

sys.modules[__name__] = _implementation
