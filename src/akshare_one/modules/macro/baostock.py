"""Compatibility import for the canonical providers.macro.baostock module."""

import sys

from akshare_one.modules.providers.macro import baostock as _implementation

sys.modules[__name__] = _implementation
