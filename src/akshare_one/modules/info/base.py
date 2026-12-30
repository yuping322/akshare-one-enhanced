"""Compatibility import for the canonical providers.equities.fundamentals.info.base module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.info import base as _implementation

sys.modules[__name__] = _implementation
