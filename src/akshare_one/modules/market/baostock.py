"""Compatibility import for the canonical providers.equities.market_infra.baostock module."""

import sys

from akshare_one.modules.providers.equities.market_infra import baostock as _implementation

sys.modules[__name__] = _implementation
