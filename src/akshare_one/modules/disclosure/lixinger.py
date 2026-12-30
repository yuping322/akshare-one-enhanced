"""Compatibility import for the canonical providers.equities.fundamentals.disclosure.lixinger module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.disclosure import lixinger as _implementation

sys.modules[__name__] = _implementation
