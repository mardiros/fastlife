import pytest

from fastlife.adapters.xcomponent.renderer import (
    authenticated_user,
    i18n,
    pydantic_form,
    request,
)


def test_pydantic_form():
    with pytest.raises(NotImplementedError):
        pydantic_form()


def test_i18n():
    with pytest.raises(NotImplementedError):
        i18n()


def test_request():
    with pytest.raises(NotImplementedError):
        request()


def test_authenticated_user():
    assert authenticated_user() is None
