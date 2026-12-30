"""Compatibility import for the canonical providers.equities.corporate_events.ipo.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.ipo import eastmoney as _implementation

sys.modules[__name__] = _implementation
