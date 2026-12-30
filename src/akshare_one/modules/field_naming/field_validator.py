"""Compatibility import for the canonical core.field_mapping.field_validator module."""

import sys

from akshare_one.modules.core.field_mapping import field_validator as _implementation

sys.modules[__name__] = _implementation
