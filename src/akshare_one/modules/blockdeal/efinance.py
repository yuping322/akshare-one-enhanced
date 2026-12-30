"""Compatibility import for the canonical providers.equities.trading_events.block_deal.efinance module."""

import sys

from akshare_one.modules.providers.equities.trading_events.block_deal import efinance as _implementation

sys.modules[__name__] = _implementation
