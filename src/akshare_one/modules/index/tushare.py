"""Compatibility import for the canonical providers.indices.tushare module."""

import sys

from akshare_one.modules.providers.indices import tushare as _implementation

sys.modules[__name__] = _implementation
