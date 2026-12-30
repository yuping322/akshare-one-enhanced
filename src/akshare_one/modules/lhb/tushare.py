"""Compatibility import for the canonical providers.equities.trading_events.dragon_tiger.tushare module."""

import sys

from akshare_one.modules.providers.equities.trading_events.dragon_tiger import tushare as _implementation

sys.modules[__name__] = _implementation
