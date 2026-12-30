"""Compatibility import for the canonical providers.equities.corporate_events.pledge.base module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.pledge import base as _implementation

sys.modules[__name__] = _implementation
