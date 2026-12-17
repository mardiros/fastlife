"""Handle Pydantic BaseModel type."""

from collections.abc import Mapping
from typing import Any

from pydantic import BaseModel
from pydantic.fields import FieldInfo

from fastlife.adapters.xcomponent.pydantic_form.widget_factory.base import (
    BaseWidgetBuilder,
)
from fastlife.adapters.xcomponent.pydantic_form.widgets.base import Widget
from fastlife.adapters.xcomponent.pydantic_form.widgets.model import ModelWidget


class ModelBuilder(BaseWidgetBuilder[Mapping[str, Any]]):
    """Builder for Pydantic BaseModel values."""

    def accept(self, typ: type[Any], origin: type[Any] | None) -> bool:
        """True for Pydantic BaseModel."""
        return issubclass(typ, BaseModel)

    def build(
        self,
        *,
        field_name: str,
        field_type: type[BaseModel],
        field: FieldInfo | None,
        value: Mapping[str, Any] | None,
        form_errors: Mapping[str, Any],
        removable: bool,
    ) -> Widget[Any]:
        """Build the widget."""
        value = value or {}
        ret: dict[str, Any] = {}
        for key, child_field in field_type.model_fields.items():
            child_key = f"{field_name}.{key}" if field_name else key
            if child_field.exclude:
                continue
            if child_field.annotation is None:
                raise ValueError(  # coverage: ignore
                    f"Missing annotation for {child_field} in {child_key}"
                )
            ret[key] = self.factory.build(
                # TypeForm from python 3.15 here
                child_field.annotation,  # type: ignore
                name=child_key,
                field=child_field,
                value=value.get(key),
                form_errors=form_errors,
                removable=False,
            )
        aria_label = None
        if field and field.json_schema_extra and not callable(field.json_schema_extra):
            aria_label = str(field.json_schema_extra.get("aria_label"))
        return ModelWidget[Any](
            name=field_name,
            value=list(ret.values()),
            removable=removable,
            title=field.title or "" if field and field.title else "",
            hint=field.description if field else None,
            aria_label=aria_label,
            token=self.factory.token,
            error=form_errors.get(field_name),
            nested=field is not None,
        )
