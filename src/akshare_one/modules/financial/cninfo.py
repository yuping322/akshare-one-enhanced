"""Compatibility import for the canonical providers.equities.fundamentals.financial.cninfo module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.financial import cninfo as _implementation

sys.modules[__name__] = _implementation
