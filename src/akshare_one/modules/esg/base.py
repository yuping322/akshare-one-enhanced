"""Compatibility import for the canonical providers.equities.fundamentals.esg.base module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.esg import base as _implementation

sys.modules[__name__] = _implementation
