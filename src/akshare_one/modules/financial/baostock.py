"""Compatibility import for the canonical providers.equities.fundamentals.financial.baostock module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.financial import baostock as _implementation

sys.modules[__name__] = _implementation
