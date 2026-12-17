"""Handle simple types (str, int, float, ...)."""

from collections.abc import Mapping
from decimal import Decimal
from typing import Any
from uuid import UUID

from pydantic import EmailStr
from pydantic.fields import FieldInfo

from fastlife.adapters.xcomponent.pydantic_form.widget_factory.base import (
    BaseWidgetBuilder,
)
from fastlife.adapters.xcomponent.pydantic_form.widgets.base import Widget
from fastlife.adapters.xcomponent.pydantic_form.widgets.text import TextWidget
from fastlife.domain.model.types import Builtins


class SimpleTypeBuilder(BaseWidgetBuilder[Builtins]):
    """Builder for simple types."""

    def accept(self, typ: type[Any], origin: type[Any] | None) -> bool:
        """True for simple types: int, str, float, Decimal."""
        return issubclass(
            typ,
            (  # type: ignore
                str,
                int,
                str,
                float,
                Decimal,
                UUID,
                EmailStr,  # emailstr is a special type depending of TYPE_CHECKING
            ),
        )

    def build(
        self,
        *,
        field_name: str,
        field_type: type[Any],
        field: FieldInfo | None,
        value: Builtins | None,
        form_errors: Mapping[str, Any],
        removable: bool,
    ) -> Widget[Builtins]:
        """Build the widget."""
        aria_label = None
        if field and field.json_schema_extra and not callable(field.json_schema_extra):
            aria_label = str(field.json_schema_extra.get("aria_label"))
        return TextWidget(
            name=field_name,
            placeholder=str(field.examples[0]) if field and field.examples else None,
            title=field.title or "" if field else "",
            hint=field.description if field else None,
            aria_label=aria_label,
            removable=removable,
            token=self.factory.token,
            value=str(value) if value else "",
            error=form_errors.get(field_name),
        )
