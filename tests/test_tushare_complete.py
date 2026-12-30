"""Check registration offline and call live endpoints only with credentials."""

import importlib
import os

import pytest

from akshare_one.tushare_config import get_tushare_config

modules = {
    "Financial": ("akshare_one.modules.financial", "FinancialDataFactory"),
    "Historical": ("akshare_one.modules.historical", "HistoricalDataFactory"),
    "Info": ("akshare_one.modules.info", "InfoDataFactory"),
    "Disclosure": ("akshare_one.modules.disclosure", "DisclosureFactory"),
    "Northbound": ("akshare_one.modules.northbound", "NorthboundFactory"),
    "Shareholder": ("akshare_one.modules.shareholder", "ShareholderFactory"),
    "Margin": ("akshare_one.modules.margin", "MarginFactory"),
    "LHB": ("akshare_one.modules.lhb", "DragonTigerFactory"),
    "Index": ("akshare_one.modules.index", "IndexFactory"),
    "Macro": ("akshare_one.modules.macro", "MacroFactory"),
    "Pledge": ("akshare_one.modules.pledge", "EquityPledgeFactory"),
    "Restricted": ("akshare_one.modules.restricted", "RestrictedReleaseFactory"),
    "BlockDeal": ("akshare_one.modules.blockdeal", "BlockDealFactory"),
}


@pytest.mark.parametrize("module_path,factory_name", modules.values(), ids=modules)
def test_tushare_registered(module_path, factory_name):
    factory = getattr(importlib.import_module(module_path), factory_name)
    assert "tushare" in factory.list_sources()


test_cases = [
    (
        "Financial - 资产负债表",
        lambda: __import__("akshare_one.modules.financial", fromlist=["get_balance_sheet"]).get_balance_sheet(
            symbol="600000", source="tushare"
        ),
    ),
    (
        "Historical - 历史行情",
        lambda: __import__("akshare_one.modules.historical", fromlist=["get_hist_data"]).get_hist_data(
            symbol="600000", start_date="2024-01-01", end_date="2024-01-31", source="tushare"
        ),
    ),
    (
        "Info - 每日指标",
        lambda: __import__("akshare_one.modules.info", fromlist=["get_daily_basic"]).get_daily_basic(
            symbol="600000", start_date="2024-01-01", end_date="2024-01-31", source="tushare"
        ),
    ),
    (
        "Disclosure - 分红送股",
        lambda: __import__("akshare_one.modules.disclosure", fromlist=["get_dividend_data"]).get_dividend_data(
            symbol="600000", source="tushare"
        ),
    ),
    (
        "Northbound - 资金流向",
        lambda: __import__("akshare_one.modules.northbound", fromlist=["get_northbound_flow"]).get_northbound_flow(
            start_date="2024-01-01", end_date="2024-01-31", source="tushare"
        ),
    ),
    (
        "Shareholder - 前十大股东",
        lambda: __import__(
            "akshare_one.modules.shareholder", fromlist=["get_top10_shareholders"]
        ).get_top10_shareholders(symbol="600000", source="tushare"),
    ),
    (
        "Margin - 融资融券",
        lambda: __import__("akshare_one.modules.margin", fromlist=["get_margin_data"]).get_margin_data(
            symbol="600000", source="tushare"
        ),
    ),
    (
        "Index - 指数列表",
        lambda: __import__("akshare_one.modules.index", fromlist=["get_index_list"]).get_index_list(source="tushare"),
    ),
]


@pytest.mark.integration
@pytest.mark.parametrize("name,fetch", test_cases, ids=[name for name, _ in test_cases])
def test_tushare_endpoint(name, fetch, monkeypatch):
    key = os.getenv("TUSHARE_API_KEY")
    if not key:
        pytest.skip("live Tushare test requires TUSHARE_API_KEY")
    monkeypatch.setattr(get_tushare_config(), "_api_key", key)
    try:
        result = fetch()
    except Exception as exc:
        if "权限" in str(exc) or "permission" in str(exc).lower():
            pytest.skip("account lacks access to this endpoint")
        raise
    assert result is not None, name


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "--run-integration"]))
