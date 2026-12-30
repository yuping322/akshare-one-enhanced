"""Compatibility import for the canonical providers.equities.quotes.historical.tencent module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import tencent as _implementation

sys.modules[__name__] = _implementation
