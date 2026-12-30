"""Compatibility import for the canonical providers.equities.fundamentals.info.efinance module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.info import efinance as _implementation

sys.modules[__name__] = _implementation
