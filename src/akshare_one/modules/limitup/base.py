"""Compatibility import for the canonical providers.equities.trading_events.limit_up.base module."""

import sys

from akshare_one.modules.providers.equities.trading_events.limit_up import base as _implementation

sys.modules[__name__] = _implementation
