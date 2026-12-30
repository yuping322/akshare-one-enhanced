"""Compatibility import for the canonical providers.derivatives.options.eastmoney module."""

import sys

from akshare_one.modules.providers.derivatives.options import eastmoney as _implementation

sys.modules[__name__] = _implementation
