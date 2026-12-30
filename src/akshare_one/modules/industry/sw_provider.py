"""Compatibility import for the canonical providers.sectors.industry.sw_provider module."""

import sys

from akshare_one.modules.providers.sectors.industry import sw_provider as _implementation

sys.modules[__name__] = _implementation
