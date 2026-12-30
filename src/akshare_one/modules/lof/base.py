"""Compatibility import for the canonical providers.funds.lof.base module."""

import sys

from akshare_one.modules.providers.funds.lof import base as _implementation

sys.modules[__name__] = _implementation
