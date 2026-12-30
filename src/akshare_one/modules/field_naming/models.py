"""Compatibility import for the canonical core.field_mapping.models module."""

import sys

from akshare_one.modules.core.field_mapping import models as _implementation

sys.modules[__name__] = _implementation
