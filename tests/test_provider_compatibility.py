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
