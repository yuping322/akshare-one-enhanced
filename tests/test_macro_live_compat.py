"""Offline checks for the macro report layouts exposed by the locked AKShare release."""

from datetime import date

import pandas as pd
import pytest

from akshare_one.modules.macro import get_pmi_index, get_social_financing
from akshare_one.modules.providers.macro.official import OfficialMacroProvider


def test_caixin_reads_released_manufacturing_value(monkeypatch):
    reports = pd.DataFrame(
        {
            "商品": ["中国财新制造业PMI终值报告"] * 2,
            "日期": [date(2025, 8, 1), date(2025, 9, 1)],
            "今值": [49.5, 50.5],
            "预测值": [50.2, 49.7],
            "前值": [50.4, 49.5],
        }
    )
    monkeypatch.setattr("akshare.macro_china_cx_pmi_yearly", lambda: reports)

    result = get_pmi_index(start_date="2025-09-01", end_date="2025-09-30", pmi_type="caixin")
    assert result.to_dict("records") == [{"date": "2025-09-01", "pmi_value": 50.5, "yoy": None, "mom": None}]


def test_caixin_missing_actual_is_not_replaced_with_forecast(monkeypatch):
    reports = pd.DataFrame({"日期": [date(2025, 9, 1)], "预测值": [49.7], "前值": [49.5]})
    monkeypatch.setattr("akshare.macro_china_cx_pmi_yearly", lambda: reports)

    with pytest.raises(RuntimeError, match="今值"):
        OfficialMacroProvider().get_pmi_index("2025-09-01", "2025-09-30", "caixin")


@pytest.mark.parametrize("month", ["201501", 201501])
def test_social_financing_preserves_mofcom_values_and_months(monkeypatch, month):
    reports = pd.DataFrame(
        {
            "月份": [month, "202604"],
            "社会融资规模增量": [20516, 6245],
            "其中-人民币贷款": [14708, -4006],
            "其中-委托贷款外币贷款": [212, 184],
        }
    )
    monkeypatch.setattr("akshare.macro_china_shrzgm", lambda: reports)

    result = get_social_financing(start_date="2015-01-01", end_date="2026-04-01")
    assert result["date"].tolist() == ["2015-01-01", "2026-04-01"]
    assert result["total_scale"].tolist() == [20516.0, 6245.0]
    assert result["new_rmb_loans"].tolist() == [14708, -4006]
    assert result[["yoy", "mom"]].isna().all().all()
    april = get_social_financing(start_date="2026-04-01", end_date="2026-04-30")
    assert april["date"].tolist() == ["2026-04-01"]


def test_social_financing_rejects_invalid_month(monkeypatch):
    reports = pd.DataFrame({"月份": ["201513"], "社会融资规模增量": [100], "其中-人民币贷款": [10]})
    monkeypatch.setattr("akshare.macro_china_shrzgm", lambda: reports)

    with pytest.raises(RuntimeError, match="Failed to fetch social financing data"):
        OfficialMacroProvider().get_social_financing("2015-01-01", "2015-12-31")
