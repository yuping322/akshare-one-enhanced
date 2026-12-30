"""Compatibility import for the canonical providers.equities.fundamentals.financial.base module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.financial import base as _implementation

sys.modules[__name__] = _implementation
