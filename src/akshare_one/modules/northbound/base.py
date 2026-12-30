"""Compatibility import for the canonical providers.equities.capital.northbound.base module."""

import sys

from akshare_one.modules.providers.equities.capital.northbound import base as _implementation

sys.modules[__name__] = _implementation
