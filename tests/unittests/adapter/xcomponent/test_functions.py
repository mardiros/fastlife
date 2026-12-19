from datetime import UTC, date, datetime
from typing import Any

import pytest

from fastlife.adapters.xcomponent.functions.functions import is_bool, is_str, isoformat


@pytest.mark.parametrize(
    "v,expected",
    [
        pytest.param(True, True),
        pytest.param(False, True),
        pytest.param(None, False),
        pytest.param(0, False),
        pytest.param(1, False),
        pytest.param("", False),
        pytest.param({}, False),
        pytest.param([], False),
        pytest.param(object(), False),
    ],
)
def test_is_bool(v: Any, expected: bool):
    assert is_bool(v) == expected


@pytest.mark.parametrize(
    "v,expected",
    [
        pytest.param("", True),
        pytest.param(True, False),
        pytest.param(False, False),
        pytest.param(None, False),
        pytest.param(0, False),
        pytest.param(1, False),
        pytest.param({}, False),
        pytest.param([], False),
        pytest.param(object(), False),
    ],
)
def test_is_str(v: Any, expected: bool):
    assert is_str(v) == expected


@pytest.mark.parametrize(
    "v,expected",
    [
        pytest.param("", ""),
        pytest.param(None, None),
        pytest.param(date(2000, 1, 1), "2000-01-01"),
        pytest.param(datetime(2000, 1, 1, 10, 0, 0), "2000-01-01T10:00:00"),
        pytest.param(datetime(2000, 1, 1, 10, 0, 0, tzinfo=UTC), "2000-01-01T10:00:00"),
    ],
)
def test_isoformat(v: Any, expected: bool):
    assert isoformat(v) == expected
