"""Compatibility import for the canonical providers.equities.fundamentals.esg.sina module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.esg import sina as _implementation

sys.modules[__name__] = _implementation
