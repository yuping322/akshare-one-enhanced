"""Compatibility import for the canonical providers.indices.eastmoney module."""

import sys

from akshare_one.modules.providers.indices import eastmoney as _implementation

sys.modules[__name__] = _implementation
