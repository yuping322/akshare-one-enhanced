"""Compatibility import for the canonical providers.equities.fundamentals.financial.lixinger module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.financial import lixinger as _implementation

sys.modules[__name__] = _implementation
