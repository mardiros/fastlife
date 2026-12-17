"""Handle Enum type."""

from collections.abc import Mapping
from enum import Enum
from typing import Any, cast

from pydantic.fields import FieldInfo

from fastlife.adapters.xcomponent.pydantic_form.widget_factory.base import (
    BaseWidgetBuilder,
)
from fastlife.adapters.xcomponent.pydantic_form.widgets.base import Widget
from fastlife.adapters.xcomponent.pydantic_form.widgets.dropdown import DropDownWidget


class EnumBuilder(BaseWidgetBuilder[Enum]):
    """Builder for Enum."""

    def accept(self, typ: type[Any], origin: type[Any] | None) -> bool:
        """True for Enum."""
        return issubclass(typ, Enum)

    def build(
        self,
        *,
        field_name: str,
        field_type: type[Any],  # an enum subclass
        field: FieldInfo | None,
        value: Enum | None,  # str | int | float,
        form_errors: Mapping[str, Any],
        removable: bool,
    ) -> Widget[Enum]:
        """Build the widget."""
        aria_label = None
        if field and field.json_schema_extra and not callable(field.json_schema_extra):
            aria_label = str(field.json_schema_extra.get("aria_label"))
        options = [(str(item.value), str(item.value)) for item in field_type]
        if isinstance(value, str):
            # if the form was invalid, we rebuild the enum with a model
            # that has not been validate, so we rebuild the type here.
            try:
                value = field_type(value)
            except ValueError:
                # we are neither supposed to failed nor responsible to report the error
                value = None
        return cast(
            Widget[Enum],
            DropDownWidget(
                name=field_name,
                options=options,
                removable=removable,
                title=field.title or "" if field else "",
                hint=field.description if field else None,
                aria_label=aria_label,
                token=self.factory.token,
                value=str(value.value) if value else "",
                error=form_errors.get(field_name),
            ),
        )
