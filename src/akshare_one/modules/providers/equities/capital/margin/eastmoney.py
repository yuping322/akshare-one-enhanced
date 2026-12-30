"""
Eastmoney margin financing data provider.

This module implements the margin financing data provider using Eastmoney as the data source.
It wraps akshare functions and standardizes the output format.
"""

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import pandas as pd

from ......constants import SYMBOL_ZFILL_WIDTH
from .base import MarginFactory, MarginProvider

_DETAIL_COLUMNS = [
    "date",
    "symbol",
    "name",
    "margin_balance",
    "margin_buy",
    "short_balance",
    "short_sell_volume",
    "total_balance",
]


def _margin_details(frame: pd.DataFrame, day: str, symbol: str | None) -> pd.DataFrame:
    """Normalize exchange detail rows without turning missing amounts into zeros."""
    code = next((c for c in ("标的证券代码", "证券代码", "标的代码") if c in frame), None)
    name = next((c for c in ("标的证券简称", "证券简称", "标的简称", "股票简称") if c in frame), None)
    if name is None or "融资余额" not in frame:
        raise ValueError("Expected security-level margin details with a name and financing balance")
    result = pd.DataFrame(index=frame.index)
    if "信用交易日期" in frame:
        result["date"] = pd.to_datetime(frame["信用交易日期"].astype(str)).dt.strftime("%Y-%m-%d")
    else:
        result["date"] = day
    if code is not None:
        codes = frame[code].astype("string").str.strip().str.zfill(SYMBOL_ZFILL_WIDTH)
        if not codes.str.fullmatch(r"[0-9]{6}", na=False).all():
            raise ValueError("Invalid security code in margin details")
        result["symbol"] = codes.astype(str)
    elif symbol and name == "股票简称" and "信用交易日期" in frame:
        # Legacy symbol-specific time series did not repeat the code.
        result["symbol"] = symbol
    else:
        raise ValueError("Missing security code in margin details")
    result["name"] = frame[name]
    for column, field in (
        ("融资余额", "margin_balance"),
        ("融资买入额", "margin_buy"),
        ("融券余额", "short_balance"),
        ("融券卖出量", "short_sell_volume"),
    ):
        # SSE reports 融券余量 in shares, which is not a monetary balance.
        result[field] = pd.to_numeric(frame[column]).astype(float) if column in frame else float("nan")
    if "融资融券余额" in frame:
        result["total_balance"] = pd.to_numeric(frame["融资融券余额"]).astype(float)
    else:
        result["total_balance"] = result["margin_balance"] + result["short_balance"]
    return result.loc[result["symbol"] == symbol] if symbol else result


@MarginFactory.register("eastmoney")
class EastmoneyMarginProvider(MarginProvider):
    """
    Margin financing data provider using Eastmoney as the data source.

    This provider wraps akshare functions to fetch margin financing data from Eastmoney
    and standardizes the output format for consistency.
    """

    def get_source_name(self) -> str:
        """Return the data source name."""
        return "eastmoney"

    def fetch_data(self) -> pd.DataFrame:
        """
        Fetch raw data from Eastmoney.

        This method is not directly used as each specific method
        fetches its own data. Implemented for BaseProvider compatibility.

        Returns:
            pd.DataFrame: Empty DataFrame
        """
        return pd.DataFrame()

    def get_margin_data(self, symbol: str | None, start_date: str, end_date: str) -> pd.DataFrame:
        """
        Get stock-level margin details for the last eligible weekday in the range.

        This method wraps akshare margin financing functions and standardizes
        the output format.

        Args:
            symbol: Stock symbol (e.g., '600000'). If None, returns all stocks.
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)

        Returns:
            pd.DataFrame: Standardized margin financing data with columns:
                - date: Date (YYYY-MM-DD)
                - symbol: Stock symbol
                - name: Stock name
                - margin_balance: Margin financing balance (元)
                - margin_buy: Margin financing buy amount (元)
                - short_balance: Short selling balance (元)
                - short_sell_volume: Short selling volume (股)
                - total_balance: Total margin balance (元)

        Raises:
            ValueError: If parameters are invalid

        Example:
            >>> provider = EastmoneyMarginProvider()
            >>> df = provider.get_margin_data('600000', '2024-01-01', '2024-01-31')
        """
        # Validate parameters
        self.validate_date_range(start_date, end_date)
        if symbol:
            self.validate_symbol(symbol)

        try:
            import akshare as ak

            # Both exchange detail APIs return one session, published on T+1.
            yesterday = datetime.now(ZoneInfo("Asia/Shanghai")).date() - timedelta(days=1)
            session = min(date.fromisoformat(end_date), yesterday)
            while session.weekday() >= 5:
                session -= timedelta(days=1)
            if session.isoformat() < start_date:
                return self.create_empty_dataframe(_DETAIL_COLUMNS)

            day = session.strftime("%Y%m%d")
            if symbol:
                fetch = ak.stock_margin_detail_sse if symbol.startswith("6") else ak.stock_margin_detail_szse
                frames = [fetch(date=day)]
            else:
                # Older adapters provided balances. Current SZSE eligibility
                # records contain only flags and cannot stand in for trades.
                info = ak.stock_margin_underlying_info_szse(date=day)
                if "融资余额" in info:
                    frames = [info]
                else:
                    frames = [ak.stock_margin_detail_sse(date=day), ak.stock_margin_detail_szse(date=day)]

            parts = [_margin_details(frame, session.isoformat(), symbol) for frame in frames if not frame.empty]
            if not parts:
                return self.create_empty_dataframe(_DETAIL_COLUMNS)
            result = pd.concat(parts, ignore_index=True)
            result = result.loc[result["date"].between(start_date, end_date)]
            return self.ensure_json_compatible(result.reset_index(drop=True))

        except Exception as e:
            raise RuntimeError(f"Failed to fetch margin financing data: {e}") from e

    def get_margin_summary(self, start_date: str, end_date: str, market: str) -> pd.DataFrame:
        """
        Get margin financing summary data from Eastmoney.

        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            market: Market ('sh', 'sz', or 'all')

        Returns:
            pd.DataFrame: Summary data with columns:
                - date: Date (YYYY-MM-DD)
                - market: Market ('sh', 'sz', or 'all')
                - margin_balance: Total margin financing balance (元)
                - short_balance: Total short selling balance (元)
                - total_balance: Total margin balance (元)

        Raises:
            ValueError: If parameters are invalid
        """
        # Validate parameters
        self.validate_date_range(start_date, end_date)
        if market not in ["sh", "sz", "all"]:
            raise ValueError(f"Invalid market: {market}. Must be 'sh', 'sz', or 'all'")

        try:
            import akshare as ak

            # Get margin summary data
            # akshare function: stock_margin_sse(date: str = "20240101") for Shanghai
            # akshare function: stock_margin_szse(date: str = "20240101") for Shenzhen

            results = []

            if market in ["sh", "all"]:
                # Get Shanghai market data
                # 使用最近的交易日期而不是start_date
                trade_date = datetime.now().strftime("%Y%m%d")
                try:
                    raw_df_sh = ak.stock_margin_sse(start_date=trade_date, end_date=trade_date)
                except ValueError as e:
                    if "Length mismatch" in str(e):
                        raw_df_sh = pd.DataFrame()
                    else:
                        raise

                if not raw_df_sh.empty:
                    # Standardize Shanghai data
                    for _, row in raw_df_sh.iterrows():
                        date_str = pd.to_datetime(row["信用交易日期"]).strftime("%Y-%m-%d")
                        if start_date <= date_str <= end_date:
                            results.append(
                                {
                                    "date": date_str,
                                    "market": "sh",
                                    "margin_balance": float(row["融资余额"]) if "融资余额" in row else 0.0,
                                    "short_balance": float(row["融券余额"]) if "融券余额" in row else 0.0,
                                    "total_balance": float(row["融资融券余额"]) if "融资融券余额" in row else 0.0,
                                }
                            )

            if market in ["sz", "all"]:
                # Get Shenzhen market data
                try:
                    raw_df_sz = ak.stock_margin_szse(date=end_date.replace("-", ""))
                except (ValueError, KeyError) as e:
                    if "Length mismatch" in str(e) or "信用交易日期" in str(e):
                        raw_df_sz = pd.DataFrame()
                    else:
                        raise

                if not raw_df_sz.empty:
                    # Standardize Shenzhen data
                    for _, row in raw_df_sz.iterrows():
                        date_str = pd.to_datetime(row["信用交易日期"]).strftime("%Y-%m-%d")
                        if start_date <= date_str <= end_date:
                            results.append(
                                {
                                    "date": date_str,
                                    "market": "sz",
                                    "margin_balance": float(row["融资余额"]) if "融资余额" in row else 0.0,
                                    "short_balance": float(row["融券余额"]) if "融券余额" in row else 0.0,
                                    "total_balance": float(row["融资融券余额"]) if "融资融券余额" in row else 0.0,
                                }
                            )

            if not results:
                return self.create_empty_dataframe(
                    ["date", "market", "margin_balance", "short_balance", "total_balance"]
                )

            result_df = pd.DataFrame(results)

            # If market is 'all', aggregate Shanghai and Shenzhen data
            if market == "all":
                # Group by date and sum the balances
                all_data = (
                    result_df.groupby("date")
                    .agg({"margin_balance": "sum", "short_balance": "sum", "total_balance": "sum"})
                    .reset_index()
                )
                all_data["market"] = "all"

                # Combine with individual market data
                result_df = pd.concat([result_df, all_data], ignore_index=True)

            # Sort by date and market
            result_df = result_df.sort_values(["date", "market"]).reset_index(drop=True)

            # Ensure JSON compatibility
            return self.ensure_json_compatible(result_df)

        except Exception as e:
            raise RuntimeError(f"Failed to fetch margin financing summary: {e}") from e
