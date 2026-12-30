"""Compatibility import for the canonical providers.funds.mutual.base module."""

import sys

from akshare_one.modules.providers.funds.mutual import base as _implementation

sys.modules[__name__] = _implementation
