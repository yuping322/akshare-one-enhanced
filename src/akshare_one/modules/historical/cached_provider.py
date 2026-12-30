"""Compatibility import for the canonical providers.equities.quotes.historical.cached_provider module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import cached_provider as _implementation

sys.modules[__name__] = _implementation
