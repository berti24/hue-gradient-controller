"""Verify the development environment uses the patched JSON backend."""

from importlib.metadata import PackageNotFoundError, version

import meteorjson
import orjson
import pytest


def test_orjson_import_uses_meteorjson() -> None:
    """Home Assistant's legacy imports must resolve to the patched library."""
    assert orjson is meteorjson
    assert orjson.loads(orjson.dumps({"gradient": ["#112233", "#445566"]})) == {
        "gradient": ["#112233", "#445566"],
    }
    with pytest.raises(PackageNotFoundError):
        version("orjson")
