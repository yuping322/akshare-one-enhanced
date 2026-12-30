"""Compatibility import for the canonical providers.equities.corporate_events.pledge.sina module."""

import sys

from akshare_one.modules.providers.equities.corporate_events.pledge import sina as _implementation

sys.modules[__name__] = _implementation
