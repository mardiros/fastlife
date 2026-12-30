from fastlife import XTemplate
from fastlife.service.templates import AbstractTemplateRenderer


def test_globals(renderer: AbstractTemplateRenderer[XTemplate]):
    class Foobar(XTemplate):
        template = "<>{globals.foo}</>"

    assert (
        renderer.render(
            Foobar.template,
            globals={"foo": "bar"},
            params=Foobar(),
        ).body
        == b"bar"
    )
