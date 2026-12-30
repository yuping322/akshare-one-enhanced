"""Compatibility import for the canonical providers.equities.quotes.historical.sina module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import sina as _implementation

sys.modules[__name__] = _implementation
