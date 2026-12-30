"""Compatibility import for the canonical providers.equities.capital.fundflow.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.capital.fundflow import eastmoney as _implementation

sys.modules[__name__] = _implementation
