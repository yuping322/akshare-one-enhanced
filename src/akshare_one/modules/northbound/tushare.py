"""Compatibility import for the canonical providers.equities.capital.northbound.tushare module."""

import sys

from akshare_one.modules.providers.equities.capital.northbound import tushare as _implementation

sys.modules[__name__] = _implementation
