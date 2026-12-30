"""Compatibility import for the canonical providers.equities.corporate_events.restricted.base module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.restricted import base as _implementation

sys.modules[__name__] = _implementation
