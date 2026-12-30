"""Compatibility import for the canonical providers.equities.quotes.historical.base module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import base as _implementation

sys.modules[__name__] = _implementation
