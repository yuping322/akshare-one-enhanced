"""Compatibility import for the canonical providers.equities.corporate_events.shareholder.sse module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.shareholder import sse as _implementation

sys.modules[__name__] = _implementation
