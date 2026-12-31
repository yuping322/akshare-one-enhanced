"""Regression checks for the units, source identity and timestamps of the live adapters."""

from datetime import date

import pandas as pd
import pytest

from akshare_one.eastmoney.utils import parse_realtime_data
from akshare_one.modules.providers.equities.capital.fundflow.eastmoney import EastmoneyFundFlowProvider
from akshare_one.modules.providers.equities.fundamentals.esg.huazheng import normalize_report


def test_eastmoney_daily_history_keeps_each_order_bucket():
    values = ["2024-01-02", *map(str, range(1, 15))]
    row = EastmoneyFundFlowProvider._parse_daily_fund_flow([",".join(values)]).iloc[0]
    assert row["日期"] == date(2024, 1, 2)
    assert row["收盘价"] == 11
    assert row["涨跌幅"] == 12
    for number, size in enumerate(("主力", "小单", "中单", "大单", "超大单"), 1):
        assert row[f"{size}净流入-净额"] == number
        assert row[f"{size}净流入-净占比"] == number + 5
    with pytest.raises(ValueError, match="history format"):
        EastmoneyFundFlowProvider._parse_daily_fund_flow([",".join(values[:-1])])


@pytest.mark.parametrize("field,value", [("f43", 0), ("f47", -1), ("f48", float("nan")), ("f86", None)])
def test_quote_rejects_invalid_data_instead_of_using_current_time(field, value):
    quote = {"f57": "600000", "f43": 10, "f47": 100, "f48": 100000, "f86": 1735700400}
    quote[field] = value
    with pytest.raises(ValueError, match="Eastmoney quote"):
        parse_realtime_data({"rc": 0, "data": quote}, expected_symbol="600000")


def test_huazheng_report_keeps_only_a_shares_and_separates_release_from_rating():
    raw = pd.DataFrame(
        {
            "symbol": ["000001.SZ", "00001.HK"],
            "market": ["cn", "hk"],
            "name": ["A", "B"],
            "esg_score": ["77.5", "78.5"],
            "e_score": ["72", "73"],
            "s_score": ["75", "76"],
            "g_score": ["80", "81"],
            "date": ["2024-06-30"] * 2,
            "created_time": ["2024-08-01 08:00:00"] * 2,
        }
    )
    result = normalize_report(raw)
    assert result["股票代码"].tolist() == ["000001"]
    assert result.loc[0, ["ESG评分", "E评分", "S评分", "G评分"]].tolist() == [77.5, 72, 75, 80]
    assert result.loc[0, ["评级日期", "发布日期", "评级机构"]].tolist() == ["2024-06-30", "2024-08-01", "华证指数"]
    raw.loc[0, "esg_score"] = "AAA"
    with pytest.raises(ValueError):
        normalize_report(raw)


@pytest.mark.parametrize("cache_key", ["realtime_cache", "options_chain_cache"])
def test_snapshot_memory_keeps_source_symbol_and_filters_separate(cache_key, monkeypatch):
    from importlib import import_module

    from akshare_one.modules.core.cache import cache

    monkeypatch.setenv("AKSHARE_ONE_CACHE_ENABLED", "true")
    now = 9.5
    monkeypatch.setattr(import_module("akshare_one.modules.core.cache"), "monotonic", lambda: now)

    class Quotes:
        def __init__(self, source, code):
            self.source = source
            self.symbol = code
            self.calls = 0

        @cache(cache_key, key=lambda self: f"{self.source}_{self.symbol}")
        def fetch(self, columns=None):
            self.calls += 1
            frame = pd.DataFrame({"symbol": [self.symbol], "provider": [self.source]})
            return frame if columns is None else frame[columns]

    a = Quotes("primary", "600000")
    b = Quotes("secondary", "600000")
    other = Quotes("primary", "000001")
    first = a.fetch()
    first.loc[0, "provider"] = "changed"
    now += 1  # A wall-clock bucket boundary must not invalidate a one-second-old response.
    assert a.fetch().loc[0, "provider"] == "primary"
    assert a.calls == 1
    assert b.fetch().loc[0, "provider"] == "secondary"
    assert other.fetch().loc[0, "symbol"] == "000001"
    assert list(a.fetch(columns=["symbol"])) == ["symbol"]
    assert a.calls == 2
    now += 9
    a.fetch()
    assert a.calls == 3
