"""Compatibility import for the canonical providers.equities.trading_events.limit_up.sina module."""

import sys

from akshare_one.modules.providers.equities.trading_events.limit_up import sina as _implementation

sys.modules[__name__] = _implementation
