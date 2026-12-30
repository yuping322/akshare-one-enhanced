"""Compatibility import for the canonical providers.equities.market_infra.tickflow module."""

import sys

from akshare_one.modules.providers.equities.market_infra import tickflow as _implementation

sys.modules[__name__] = _implementation
