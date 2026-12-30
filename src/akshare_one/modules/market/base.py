"""Compatibility import for the canonical providers.equities.market_infra.base module."""

import sys

from akshare_one.modules.providers.equities.market_infra import base as _implementation

sys.modules[__name__] = _implementation
