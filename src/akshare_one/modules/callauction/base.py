"""Compatibility import for the canonical providers.equities.trading_events.call_auction.base module."""

import sys

from akshare_one.modules.providers.equities.trading_events.call_auction import base as _implementation

sys.modules[__name__] = _implementation
