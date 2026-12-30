"""Compatibility import for the canonical providers.equities.fundamentals.valuation.legu module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.valuation import legu as _implementation

sys.modules[__name__] = _implementation
