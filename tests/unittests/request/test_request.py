import pytest

from fastlife import Request


@pytest.mark.parametrize("params", [{"request": {"method": "GET"}}])
async def test_render_globals(dummy_request_param: Request):

    dummy_request_param.add_renderer_globals(foo="bar")
    assert dummy_request_param.renderer_globals == {"foo": "bar"}
