"""Compatibility import for the canonical providers.equities.capital.margin.lixinger module."""

import sys

from akshare_one.modules.providers.equities.capital.margin import lixinger as _implementation

sys.modules[__name__] = _implementation
