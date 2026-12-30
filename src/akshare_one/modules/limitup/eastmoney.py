"""Compatibility import for the canonical providers.equities.trading_events.limit_up.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.trading_events.limit_up import eastmoney as _implementation

sys.modules[__name__] = _implementation
