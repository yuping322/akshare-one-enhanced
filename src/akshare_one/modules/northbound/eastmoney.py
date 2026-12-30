"""Compatibility import for the canonical providers.equities.capital.northbound.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.capital.northbound import eastmoney as _implementation

sys.modules[__name__] = _implementation
