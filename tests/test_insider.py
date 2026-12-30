from unittest.mock import patch

import pandas as pd
import pytest

from akshare_one import get_inner_trade_data

# Use symbols that are more likely to have insider trade data
# 601318 (中国平安) is known to have regular insider trades
INSIDER_TEST_SYMBOL = "601318"


@pytest.fixture(params=["sample", pytest.param("live", marks=pytest.mark.integration)])
def insider_data(request, monkeypatch):
    if request.param == "sample":
        raw = pd.DataFrame(
            [
                {
                    "股票代码": "SH601318",
                    "股票名称": "示例",
                    "变动人": "示例",
                    "董监高职务": "董事",
                    "变动日期": "2024-01-02",
                    "变动股数": 500,
                    "成交均价": 42.25,
                    "变动后持股数": 1000,
                    "与董监高关系": "本人",
                }
            ]
        )
        monkeypatch.setattr("akshare.stock_inner_trade_xq", lambda: raw.copy())
    result = get_inner_trade_data(symbol=INSIDER_TEST_SYMBOL)
    if request.param == "sample":
        assert len(result) == 1
        assert result.iloc[0]["symbol"] == INSIDER_TEST_SYMBOL
    return result


class TestInnerTradeData:
    def test_basic_inner_trade(self, insider_data):
        """测试基本内部交易数据获取功能"""
        df = insider_data
        # Check that columns are correct even if data is empty
        required_columns = {
            "symbol",
            "issuer",
            "name",
            "title",
            "transaction_date",
            "transaction_shares",
            "transaction_price_per_share",
            "shares_owned_after_transaction",
            "relationship",
            "is_board_director",
            "transaction_value",
        }
        assert required_columns.issubset(df.columns)
        # Note: Data may be empty if no recent insider trades for this symbol
        if df.empty:
            pytest.skip(f"No insider trade data available for symbol {INSIDER_TEST_SYMBOL}")

    def test_transaction_date_range(self, insider_data):
        """测试交易日期范围"""
        df = insider_data
        if df.empty:
            pytest.skip(f"No insider trade data available for symbol {INSIDER_TEST_SYMBOL}")
        
        now = pd.Timestamp.now(tz="UTC")
        earliest_reasonable = pd.Timestamp("1970-01-01", tz="UTC")

        # Convert transaction dates to UTC for comparison
        transaction_dates_utc = df["transaction_date"].dt.tz_convert("UTC")

        assert all(earliest_reasonable <= ts <= now for ts in transaction_dates_utc)

    def test_transaction_value_calculation(self, insider_data):
        """测试交易金额计算正确性"""
        df = insider_data
        if df.empty:
            pytest.skip(f"No insider trade data available for symbol {INSIDER_TEST_SYMBOL}")
        sample = df.iloc[0]
        calculated_value = sample["transaction_shares"] * sample["transaction_price_per_share"]
        assert abs(sample["transaction_value"] - calculated_value) < 0.01

    def test_invalid_source(self):
        """测试无效数据源"""
        with pytest.raises((ValueError, KeyError)):
            get_inner_trade_data("600405", source="invalid")  # type: ignore

    def test_api_error_handling(self):
        """测试API错误处理"""
        with patch(
            "akshare_one.modules.insider.xueqiu.XueQiuInsider.get_inner_trade_data"
        ) as mock_get:
            mock_get.side_effect = Exception("API error")
            with pytest.raises(Exception, match="API error"):
                get_inner_trade_data(symbol="600405")

    def test_factory_error_handling(self):
        """测试工厂错误处理"""
        with patch(
            "akshare_one.modules.insider.InsiderDataFactory.get_provider"
        ) as mock_factory:
            mock_factory.side_effect = ValueError("Unsupported source")
            with pytest.raises(ValueError, match="Unsupported source"):
                get_inner_trade_data(symbol="600405", source="invalid")  # type: ignore
