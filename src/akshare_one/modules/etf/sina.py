"""Compatibility import for the canonical providers.funds.etf.sina module."""

import sys

from akshare_one.modules.providers.funds.etf import sina as _implementation

sys.modules[__name__] = _implementation
