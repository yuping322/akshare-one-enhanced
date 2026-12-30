"""Compatibility import for the canonical providers.equities.fundamentals.info.sina module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.info import sina as _implementation

sys.modules[__name__] = _implementation
