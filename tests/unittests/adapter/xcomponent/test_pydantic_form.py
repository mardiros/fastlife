from collections.abc import Callable

import bs4
from pydantic import BaseModel, Field
from xcomponent import Markup

from fastlife.adapters.xcomponent.renderer import (
    PydanticFormRenderer,
    XTemplateRenderer,
)


class Foo(BaseModel):
    name: str = Field(default="foo")


def test_pydantic_form_field(
    renderer: XTemplateRenderer,
    soup: Callable[[Markup], bs4.BeautifulSoup],
):
    res = PydanticFormRenderer("x", renderer).render_field(
        Foo, name="f", token="x", removable=False, field=None
    )
    assert soup(res).find(
        "input",
        attrs={
            "id": "f-name-x",
            "name": "f.name",
            "type": "text",
            "value": "foo",
        },
    )
