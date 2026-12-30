"""Compatibility import for the canonical providers.equities.trading_events.block_deal.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.trading_events.block_deal import eastmoney as _implementation

sys.modules[__name__] = _implementation
