"""Compatibility import for the canonical providers.hk_equities.lixinger module."""

import sys

from akshare_one.modules.providers.hk_equities import lixinger as _implementation

sys.modules[__name__] = _implementation
