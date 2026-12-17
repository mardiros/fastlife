"""Handle Sequence type."""

from collections.abc import Mapping, MutableSequence, Sequence
from typing import Any

from pydantic.fields import FieldInfo

from fastlife.adapters.xcomponent.pydantic_form.widget_factory.base import (
    BaseWidgetBuilder,
)
from fastlife.adapters.xcomponent.pydantic_form.widgets.base import Widget
from fastlife.adapters.xcomponent.pydantic_form.widgets.sequence import SequenceWidget


class SequenceBuilder(BaseWidgetBuilder[Sequence[Any]]):
    """Builder for Sequence values."""

    def accept(self, typ: type[Any], origin: type[Any] | None) -> bool:
        """True for Sequence, MutableSequence or list"""
        return origin is Sequence or origin is MutableSequence or origin is list

    def build(
        self,
        *,
        field_name: str,
        field_type: type[Any],
        field: FieldInfo | None,
        value: Sequence[Any] | None,
        form_errors: Mapping[str, Any],
        removable: bool,
    ) -> Widget[Sequence[Any]]:
        """Build the widget."""
        typ = field_type.__args__[0]
        value = value or []
        items: Sequence[Any] = [
            self.factory.build(
                typ,
                name=f"{field_name}.{idx}",
                value=v,
                field=field,
                form_errors=form_errors,
                removable=True,
            )
            for idx, v in enumerate(value)
        ]
        aria_label = None
        if field and field.json_schema_extra and not callable(field.json_schema_extra):
            aria_label = str(field.json_schema_extra.get("aria_label"))
        return SequenceWidget[Any](
            name=field_name,
            title=field.title or "" if field else "",
            hint=field.description if field else None,
            aria_label=aria_label,
            value=items,
            item_type=typ,
            token=self.factory.token,
            removable=removable,
            error=form_errors.get(field_name),
        )
