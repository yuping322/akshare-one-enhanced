"""Compatibility import for the canonical providers.sectors.industry.lixinger module."""

import sys

from akshare_one.modules.providers.sectors.industry import lixinger as _implementation

sys.modules[__name__] = _implementation
