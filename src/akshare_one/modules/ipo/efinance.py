"""Compatibility import for the canonical providers.equities.corporate_events.ipo.efinance module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.ipo import efinance as _implementation

sys.modules[__name__] = _implementation
