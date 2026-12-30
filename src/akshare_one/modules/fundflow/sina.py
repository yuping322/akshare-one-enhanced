"""Compatibility import for the canonical providers.equities.capital.fundflow.sina module."""

import sys

from akshare_one.modules.providers.equities.capital.fundflow import sina as _implementation

sys.modules[__name__] = _implementation
