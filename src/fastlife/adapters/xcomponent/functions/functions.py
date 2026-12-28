from datetime import date, datetime
from typing import Any

from fastlife.adapters.xcomponent.registry import BUILTINS_CATALOG_NS, x_function


@x_function(namespace=BUILTINS_CATALOG_NS)
def is_bool(i: Any) -> bool:
    return isinstance(i, bool)


@x_function(namespace=BUILTINS_CATALOG_NS)
def is_str(value: Any) -> bool:
    return isinstance(value, str)


@x_function(namespace=BUILTINS_CATALOG_NS)
def isoformat(value: str | date | datetime | None) -> str | None:
    """
    Cast a date or a datetime to isoformat representation.

    In case its not a date or a datetime, the value is preserved.
    """
    if isinstance(value, datetime):
        return value.replace(tzinfo=None).isoformat()
    if isinstance(value, date):
        return value.isoformat()
    return value
