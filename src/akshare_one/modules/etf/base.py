"""Compatibility import for the canonical providers.funds.etf.base module."""

import sys

from akshare_one.modules.providers.funds.etf import base as _implementation

sys.modules[__name__] = _implementation
