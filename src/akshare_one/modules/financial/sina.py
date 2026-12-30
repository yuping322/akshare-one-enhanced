"""Compatibility import for the canonical providers.equities.fundamentals.financial.sina module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.financial import sina as _implementation

sys.modules[__name__] = _implementation
