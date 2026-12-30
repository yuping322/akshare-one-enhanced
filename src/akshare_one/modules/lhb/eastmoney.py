"""Compatibility import for the canonical providers.equities.trading_events.dragon_tiger.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.trading_events.dragon_tiger import eastmoney as _implementation

sys.modules[__name__] = _implementation
