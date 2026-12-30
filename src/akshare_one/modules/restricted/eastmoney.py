"""Compatibility import for the canonical providers.equities.corporate_events.restricted.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.restricted import eastmoney as _implementation

sys.modules[__name__] = _implementation
