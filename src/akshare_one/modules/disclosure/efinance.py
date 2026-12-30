"""Compatibility import for the canonical providers.equities.fundamentals.disclosure.efinance module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.disclosure import efinance as _implementation

sys.modules[__name__] = _implementation
