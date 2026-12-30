"""Compatibility import for the canonical providers.sectors.concept.base module."""

import sys

from akshare_one.modules.providers.sectors.concept import base as _implementation

sys.modules[__name__] = _implementation
