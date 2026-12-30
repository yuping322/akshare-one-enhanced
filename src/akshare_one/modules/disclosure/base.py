"""Compatibility import for the canonical providers.equities.fundamentals.disclosure.base module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.disclosure import base as _implementation

sys.modules[__name__] = _implementation
