"""Compatibility import for the canonical providers.equities.capital.margin.sina module."""

import sys

from akshare_one.modules.providers.equities.capital.margin import sina as _implementation

sys.modules[__name__] = _implementation
