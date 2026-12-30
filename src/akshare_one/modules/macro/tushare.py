"""Compatibility import for the canonical providers.macro.tushare module."""

import sys

from akshare_one.modules.providers.macro import tushare as _implementation

sys.modules[__name__] = _implementation
