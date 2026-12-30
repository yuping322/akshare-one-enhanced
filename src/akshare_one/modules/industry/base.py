"""Compatibility import for the canonical providers.sectors.industry.base module."""

import sys

from akshare_one.modules.providers.sectors.industry import base as _implementation

sys.modules[__name__] = _implementation
