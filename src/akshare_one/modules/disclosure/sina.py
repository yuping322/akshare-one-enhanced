"""Compatibility import for the canonical providers.equities.fundamentals.disclosure.sina module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.disclosure import sina as _implementation

sys.modules[__name__] = _implementation
