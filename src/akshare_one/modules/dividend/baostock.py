"""Compatibility import for the canonical providers.equities.fundamentals.dividend.baostock module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.dividend import baostock as _implementation

sys.modules[__name__] = _implementation
