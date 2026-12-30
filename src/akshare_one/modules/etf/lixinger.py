"""Compatibility import for the canonical providers.funds.etf.lixinger module."""

import sys

from akshare_one.modules.providers.funds.etf import lixinger as _implementation

sys.modules[__name__] = _implementation
