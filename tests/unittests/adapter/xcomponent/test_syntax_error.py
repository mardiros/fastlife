import textwrap

import pytest

from fastlife import XTemplate
from fastlife.adapters.xcomponent.renderer import XTemplateRenderer


class MyTemplate(XTemplate):
    template = "</>"


def test_render_template(renderer: XTemplateRenderer):
    template = MyTemplate()
    with pytest.raises(SyntaxError) as ctx:
        renderer.render_template(template)

    assert str(ctx.value) == textwrap.dedent("""\
        tests.unittests.adapter.xcomponent.test_syntax_error.MyTemplate:
        Invalid Markup:  --> 1:2
          |
        1 | </>
          |  ^---
          |
          = expected tag_name""")
