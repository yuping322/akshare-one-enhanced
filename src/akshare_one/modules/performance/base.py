"""Compatibility import for the canonical providers.equities.fundamentals.performance.base module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.performance import base as _implementation

sys.modules[__name__] = _implementation
