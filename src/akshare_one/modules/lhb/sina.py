"""Compatibility import for the canonical providers.equities.trading_events.dragon_tiger.sina module."""

import sys

from akshare_one.modules.providers.equities.trading_events.dragon_tiger import sina as _implementation

sys.modules[__name__] = _implementation
