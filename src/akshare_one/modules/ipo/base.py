"""Compatibility import for the canonical providers.equities.corporate_events.ipo.base module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.ipo import base as _implementation

sys.modules[__name__] = _implementation
