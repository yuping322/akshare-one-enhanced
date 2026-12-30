"""Exercise compatibility paths with no live credentials or market services."""

import importlib
import re
from pathlib import Path
from unittest.mock import Mock, patch

import pytest

from akshare_one import modules
from akshare_one.modules.providers.derivatives import options
from akshare_one.tushare_client import TushareClient


def provider_aliases():
    # Each compatibility import must resolve to the same module as the new path.
    # Otherwise providers can register against different factories on the two paths.
    root = Path(modules.__file__).parent
    for file in sorted(root.glob("*/*.py")):
        match = re.search(
            r"from akshare_one.modules.(\S+) import (\w+) as _implementation",
            file.read_text(encoding="utf8"),
        )
        if match:
            yield f"{file.parent.name}.{file.stem}", f"{match[1]}.{match[2]}"


@pytest.mark.parametrize(("legacy", "canonical"), list(provider_aliases()))
def test_legacy_module_is_canonical_implementation(legacy, canonical):
    assert importlib.import_module(f"akshare_one.modules.{legacy}") is importlib.import_module(
        f"akshare_one.modules.{canonical}"
    )


def test_option_calculator_is_not_a_quotes_provider():
    assert "calculator" not in options.OptionsDataFactory.list_sources()
    assert options.OptionGreeksFactory.list_sources() == ["calculator"]
    provider = options.OptionGreeksFactory.get_provider("calculator")
    call = provider.get_option_greeks("TEST", 100, 100, 30, 4)
    assert 0 < call["delta"] < 1
    assert call["gamma"] > 0


def test_tushare_authentication_does_not_write_global_credentials(monkeypatch):
    monkeypatch.setattr(TushareClient, "_instance", None)
    fake = Mock()
    with (
        patch("akshare_one.tushare_client.has_tushare_api_key", return_value=True),
        patch("akshare_one.tushare_client.get_tushare_config") as config,
        patch("tushare.set_token") as set_token,
        patch("tushare.pro_api", return_value=fake) as pro_api,
    ):
        config.return_value.get_api_key.return_value = "test-only"
        client = TushareClient()
        assert client._pro is fake
        pro_api.assert_called_once_with(token="test-only")
        set_token.assert_not_called()


def test_mcp_fundflow_exports():
    import akshare_one
    from akshare_one.modules.providers.equities.capital import fundflow

    assert akshare_one.get_sector_fund_flow is fundflow.get_sector_fund_flow
    assert akshare_one.get_main_fund_flow_rank is fundflow.get_main_fund_flow_rank


def test_daily_provider_ranges(monkeypatch):
    import pandas as pd

    from akshare_one.modules.disclosure import get_disclosure_news
    from akshare_one.modules.limitup import get_limit_up_stats

    expected = pd.date_range("2024-01-01", "2024-01-31").strftime("%Y%m%d").tolist()
    up = Mock(return_value=pd.DataFrame({"打开次数": [1, 0]}))
    down = Mock(return_value=pd.DataFrame({"代码": ["600000"]}))
    notices = Mock(return_value=pd.DataFrame())
    monkeypatch.setattr("akshare.stock_zt_pool_em", up)
    monkeypatch.setattr("akshare.stock_zt_pool_dtgc_em", down)
    monkeypatch.setattr("akshare.stock_notice_report", notices)

    stats = get_limit_up_stats(start_date="2024-01-01", end_date="2024-01-31")
    assert len(stats) == 31
    assert stats["limit_up_count"].eq(2).all()
    assert stats["limit_down_count"].eq(1).all()
    assert stats["broken_rate"].eq(50).all()
    result = get_disclosure_news(symbol="600000", start_date="2024-01-01", end_date="2024-01-31")
    assert result.empty and "title" in result
    for endpoint in (up, down, notices):
        assert [call.kwargs["date"] for call in endpoint.call_args_list] == expected


def test_mapping_precedence_is_independent_of_filesystem_order(monkeypatch):
    from akshare_one.modules.core.field_mapping.field_mapper import FieldMapper

    glob = Path.glob
    monkeypatch.setattr(Path, "glob", lambda folder, pattern: reversed(sorted(glob(folder, pattern))))
    mapping = FieldMapper().get_mapping("eastmoney", "fundflow", "主力净流入-净额")
    assert mapping.standard_field == "main_net_inflow"


def test_st_snapshot_contract_through_provider_and_mcp(monkeypatch):
    import json

    import pandas as pd

    from akshare_one.modules.disclosure import get_st_delist_data
    from akshare_one_mcp.server import get_st_delist_data as mcp_get_st_delist_data

    sh = pd.DataFrame({"公司代码": ["600001"], "公司简称": ["*ST示例"], "暂停上市日期": ["2024-01-15"]})
    sz = pd.DataFrame({"证券代码": ["000001"], "证券简称": ["ST示例"], "终止上市日期": ["2024-03-10"]})
    monkeypatch.setattr("akshare.stock_info_sh_delist", lambda: sh.copy())
    monkeypatch.setattr("akshare.stock_info_sz_delist", lambda: sz.copy())

    snapshot = get_st_delist_data(symbol=None)
    assert set(snapshot["symbol"]) == {"600001", "000001"}
    payload = json.loads(mcp_get_st_delist_data.fn(symbol=None))
    assert payload == json.loads(snapshot.to_json(orient="records"))
    filtered = json.loads(mcp_get_st_delist_data.fn(symbol="000001"))
    assert filtered == [record for record in payload if record["symbol"] == "000001"]


def test_sector_calls_apply_filters_after_provider_lookup(monkeypatch):
    import pandas as pd

    from akshare_one.modules.concept import get_concept_list, get_concept_stocks
    from akshare_one.modules.industry import get_industry_list, get_industry_stocks

    names = pd.DataFrame({"板块名称": ["人工智能", "银行"], "板块代码": ["BK1111", "BK2222"]})
    stocks = pd.DataFrame({"代码": ["600000", "600001"], "名称": ["示例一", "示例二"]})
    concept = Mock(return_value=stocks.copy())
    industry = Mock(return_value=stocks.copy())
    monkeypatch.setattr("akshare.stock_board_concept_name_em", lambda: names.copy())
    monkeypatch.setattr("akshare.stock_board_industry_name_em", lambda: names.copy())
    monkeypatch.setattr("akshare.stock_board_concept_cons_em", concept)
    monkeypatch.setattr("akshare.stock_board_industry_cons_em", industry)

    for catalog in (get_concept_list, get_industry_list):
        assert len(catalog(row_filter={"top_n": 1})) == 1
    concept_df = get_concept_stocks(concept_id="人工智能", columns=["symbol"])
    industry_df = get_industry_stocks(industry="银行", columns=["symbol"])
    concept.assert_called_once_with(symbol="人工智能")
    industry.assert_called_once_with(symbol="银行")
    for result in (concept_df, industry_df):
        assert list(result.columns) == ["symbol"]
        assert result["symbol"].tolist() == ["600000", "600001"]
