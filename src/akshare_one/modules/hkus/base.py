"""Compatibility import for the canonical providers.hk_equities.base module."""

import sys

from akshare_one.modules.providers.hk_equities import base as _implementation

sys.modules[__name__] = _implementation
