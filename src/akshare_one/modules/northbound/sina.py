"""Compatibility import for the canonical providers.equities.capital.northbound.sina module."""

import sys

from akshare_one.modules.providers.equities.capital.northbound import sina as _implementation

sys.modules[__name__] = _implementation
