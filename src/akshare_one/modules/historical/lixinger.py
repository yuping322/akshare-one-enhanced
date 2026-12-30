"""Compatibility import for the canonical providers.equities.quotes.historical.lixinger module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import lixinger as _implementation

sys.modules[__name__] = _implementation
