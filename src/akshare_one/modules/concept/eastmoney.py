"""Compatibility import for the canonical providers.sectors.concept.eastmoney module."""

import sys

from akshare_one.modules.providers.sectors.concept import eastmoney as _implementation

sys.modules[__name__] = _implementation
