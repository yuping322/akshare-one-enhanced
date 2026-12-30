"""
Deprecated: This module has been moved.
"""

import warnings

warnings.warn(
    "Import from 'akshare_one.modules.futures' is deprecated. Use 'akshare_one.modules.providers.derivatives.futures' instead.",
    DeprecationWarning,
    stacklevel=2,
)
from typing import Any, Literal

import pandas as pd

from akshare_one.modules.providers.derivatives.futures import *
from akshare_one.modules.providers.derivatives.futures import (
    FuturesDataFactory,
    FuturesHistoricalFactory,
    FuturesRealtimeFactory,
)
from akshare_one.modules.providers.derivatives.futures import __all__ as _provider_exports

from ..base import ColumnsType, FilterType, SourceType
from ..factory_base import api_endpoint


@api_endpoint(FuturesHistoricalFactory, method_name="get_hist_data")
def get_futures_hist_data(
    symbol: str,
    contract: str = "main",
    interval: Literal["minute", "hour", "day", "week", "month"] = "day",
    interval_multiplier: int = 1,
    start_date: str = "1970-01-01",
    end_date: str = "2030-12-31",
    source: SourceType = None,
    columns: ColumnsType = None,
    row_filter: FilterType = None,
) -> pd.DataFrame:
    """
    Get futures historical data.

    Args:
        symbol: Futures symbol (e.g., 'CU', 'AG')
        contract: Contract code or 'main'
        interval: Data interval
        interval_multiplier: Interval multiplier
        start_date: Start date in YYYY-MM-DD format
        end_date: End date in YYYY-MM-DD format
    """
    pass


@api_endpoint(FuturesHistoricalFactory, method_name="get_main_contracts")
def get_futures_main_contracts(
    source: SourceType = None,
    columns: ColumnsType = None,
    row_filter: FilterType = None,
) -> pd.DataFrame:
    """
    Get main futures contracts list.
    """
    pass


@api_endpoint(FuturesRealtimeFactory, method_name="get_current_data")
def get_futures_realtime_data(
    symbol: str | None = None,
    source: SourceType = None,
    columns: ColumnsType = None,
    row_filter: FilterType = None,
) -> pd.DataFrame:
    """
    Get futures realtime quotes.

    Args:
        symbol: Futures symbol (optional)
    """
    pass


@api_endpoint(FuturesRealtimeFactory, method_name="get_all_quotes")
def get_futures_all_quotes(
    source: SourceType = None,
    columns: ColumnsType = None,
    row_filter: FilterType = None,
) -> pd.DataFrame:
    """
    Get all futures quotes.
    """
    pass


__all__ = [
    *_provider_exports,
    "get_futures_hist_data",
    "get_futures_main_contracts",
    "get_futures_realtime_data",
    "get_futures_all_quotes",
    "FuturesHistoricalFactory",
    "FuturesRealtimeFactory",
    "FuturesDataFactory",
]
