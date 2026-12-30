"""Compatibility import for the canonical providers.equities.capital.margin.base module."""

import sys

from akshare_one.modules.providers.equities.capital.margin import base as _implementation

sys.modules[__name__] = _implementation
