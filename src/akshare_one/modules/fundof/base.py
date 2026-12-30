"""Compatibility import for the canonical providers.funds.fund_of.base module."""

import sys

from akshare_one.modules.providers.funds.fund_of import base as _implementation

sys.modules[__name__] = _implementation
