from fastlife import XTemplate
from fastlife.adapters.xcomponent.renderer import XTemplateRenderer


class MyTemplate(XTemplate):
    template = """
    <H1>hello world</H1>
    """


def test_renderer_http_headers(renderer: XTemplateRenderer):
    response = renderer.render(
        "unused", params=MyTemplate(http_headers={"hx-push-url": "https://example.net"})
    )
    assert response.headers["content-type"] == "text/html"
    assert response.headers["hx-push-url"] == "https://example.net"
