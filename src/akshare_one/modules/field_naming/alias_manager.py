"""Compatibility import for the canonical core.field_mapping.alias_manager module."""

import sys

from akshare_one.modules.core.field_mapping import alias_manager as _implementation

sys.modules[__name__] = _implementation
