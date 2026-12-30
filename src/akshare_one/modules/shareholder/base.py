"""Compatibility import for the canonical providers.equities.corporate_events.shareholder.base module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.shareholder import base as _implementation

sys.modules[__name__] = _implementation
