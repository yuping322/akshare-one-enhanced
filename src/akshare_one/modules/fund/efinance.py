"""Compatibility import for the canonical providers.funds.mutual.efinance module."""

import sys

from akshare_one.modules.providers.funds.mutual import efinance as _implementation

sys.modules[__name__] = _implementation
