"""Compatibility import for the canonical providers.equities.corporate_events.analyst.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.analyst import eastmoney as _implementation

sys.modules[__name__] = _implementation
