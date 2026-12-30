"""
Views for pydantic form.

Pydantic form generate form that may contains fields that requires some ajax query.
"""

from typing import Any

from fastapi import Query
from pydantic.fields import FieldInfo

from fastlife import Configurator, Request, XTemplate, configure
from fastlife.adapters.xcomponent.registry import PYDANTICFORM_CATALOG_NS
from fastlife.shared_utils.resolver import resolve_extended


class FormField(XTemplate):
    namespace = PYDANTICFORM_CATALOG_NS
    template = """
    from fastlife.pydantic_form import form;

    <>
    {
        form.render_field(
            model, name=name, token=token, removable=removable, field=field
        )
    }
    </>
    """
    model: type[Any]
    name: str | None
    token: str | None
    removable: bool
    field: FieldInfo | None


async def show_widget(
    typ: str,
    request: Request,
    name: str | None = Query(None),
    token: str | None = Query(None),
    removable: bool = Query(False),
) -> FormField:
    """
    This views is used by pydantic_form to generate a nested field asynchronously.
    """
    model_cls = resolve_extended(typ)
    return FormField(
        model=model_cls,  # type: ignore
        name=name,
        token=token,
        removable=removable,
        field=None,
    )


@configure
def includeme(config: Configurator) -> None:
    route_prefix = config.registry.settings.fastlife_route_prefix
    config.add_route(
        "fl-pydantic-form-widget",
        f"{route_prefix}/pydantic-form/widgets/{{typ}}",
        show_widget,
        methods=["GET"],
    )
