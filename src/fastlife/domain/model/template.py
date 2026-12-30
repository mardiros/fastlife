"""Inline templates."""

from collections.abc import Mapping, MutableMapping
from typing import Any, ClassVar

from pydantic import BaseModel, Field
from pydantic.config import ConfigDict

from fastlife.adapters.xcomponent.registry import BUILTINS_CATALOG_NS


class InlineTemplate(BaseModel):
    """
    Inline templates are used to encourage the location of behavior and the view typing.

    Pages produce templates that are not reusable and don't need to be reusable
    in there essence, they don't need to be in a component library.
    They use a component lirary to stay small but contains a view logic
    tighly coupled with the view and its code can stay in the same module of that view.
    """

    model_config = ConfigDict(arbitrary_types_allowed=True)

    template: ClassVar[str]
    """The template string to render."""

    http_status_code: int = Field(default=200)
    """Inject http status code in the response."""

    http_headers: Mapping[str, str] = Field(default_factory=dict)
    """Inject http headers in the response"""

    properties: MutableMapping[str, Any] = Field(default_factory=dict)
    """Inject properties values for the xcomponent template engine."""


class XTemplate(InlineTemplate):
    """Template that render XComponents."""

    namespace: ClassVar[str] = BUILTINS_CATALOG_NS
