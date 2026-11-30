from pydantic import Field

from fastlife import XTemplate
from fastlife.adapters.xcomponent.renderer import XTemplateRenderer


class MyTemplate(XTemplate):
    template = """
    <H1>hello world</H1>
    """


class My404Response(XTemplate):
    template = """
    <H1>Resource Not Found</H1>
    """
    http_status_code: int = Field(default=404)


def test_renderer_http_headers(renderer: XTemplateRenderer):
    response = renderer.render(
        "unused", params=MyTemplate(http_headers={"hx-push-url": "https://example.net"})
    )
    assert response.headers["content-type"] == "text/html"
    assert response.headers["hx-push-url"] == "https://example.net"


def test_renderer_http_status_code(renderer: XTemplateRenderer):
    response = renderer.render("unused", params=My404Response())
    assert response.status_code == 404
