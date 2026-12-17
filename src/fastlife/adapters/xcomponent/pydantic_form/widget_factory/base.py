"""Abstract class for builder."""

import abc
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Generic, TypeVar

from pydantic.fields import FieldInfo

from fastlife.adapters.xcomponent.pydantic_form.widgets.base import Widget

if TYPE_CHECKING:
    from .factory import (  # coverage: ignore
        WidgetFactory,
    )

T = TypeVar("T")


def get_aria_label(field: FieldInfo | None) -> str | None:
    aria_label = None
    if field and field.json_schema_extra and not callable(field.json_schema_extra):
        aria_label = str(field.json_schema_extra.get("aria_label"))
    return aria_label


class BaseWidgetBuilder(abc.ABC, Generic[T]):
    """Base class for the builder of widget."""

    def __init__(self, factory: "WidgetFactory") -> None:
        self.factory = factory

    def get_aria_label(self, field: FieldInfo | None) -> str | None:
        return get_aria_label(field)

    @abc.abstractmethod
    def accept(self, typ: type[Any], origin: type[Any] | None) -> bool:
        """Return true if the builder accept to build a widget for this type."""

    @abc.abstractmethod
    def build(
        self,
        *,
        field_name: str,
        field_type: type[Any],
        field: FieldInfo | None,
        value: T | None,
        form_errors: Mapping[str, Any],
        removable: bool,
    ) -> Widget[T]:
        """Build the widget"""
