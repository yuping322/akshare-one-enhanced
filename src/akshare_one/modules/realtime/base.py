"""Compatibility import for the canonical providers.equities.quotes.realtime.base module."""

import sys

from akshare_one.modules.providers.equities.quotes.realtime import base as _implementation

sys.modules[__name__] = _implementation
