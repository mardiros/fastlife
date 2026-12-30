"""Pydantic models"""

from collections.abc import Sequence
from typing import TYPE_CHECKING

from pydantic import Field
from xcomponent import Markup

from fastlife.domain.model.template import XTemplate

if TYPE_CHECKING:
    from fastlife.service.templates import AbstractTemplateRenderer

from .base import TWidget, Widget


class ModelWidget(Widget[Sequence[TWidget]]):
    template = """
    from fastlife import i18n, theme;

    <Widget widget_id={id} removable={removable}>
    <div id={id}>
        {
          if (nested) <>
            <Details>
              <Summary id={id + '-summary'}>
                <H3 class={theme.H3_SUMMARY_CLASS}>{ i18n.gettext(title) }</H3>
                <OptionalErrorText text={error} />
              </Summary>
              <div>
                {
                  for (child in children_widgets) {
                    child
                  }
                }
              </div>
            </Details>
          </>
          else {
            for (child in children_widgets) {
              child
            }
          }
        }
    </div>
    </Widget>
    """

    nested: bool = Field(default=False)
    children_widgets: list[Markup] | None = Field(default=None)

    def to_html(self, renderer: "AbstractTemplateRenderer[XTemplate]") -> Markup:
        """Return the html version."""
        self.children_widgets = [child.to_html(renderer) for child in self.value or []]
        return Markup(renderer.render_template(self))
