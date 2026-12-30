"""Compatibility import for the canonical providers.sectors.boards.eastmoney module."""

import sys

from akshare_one.modules.providers.sectors.boards import eastmoney as _implementation

sys.modules[__name__] = _implementation
