"""Compatibility import for the canonical providers.equities.fundamentals.dividend.base module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.dividend import base as _implementation

sys.modules[__name__] = _implementation
