"""Render template using templates containing python f-string like format."""

from fastlife import Configurator, Request, configure
from fastlife.domain.model.template import InlineTemplate
from fastlife.service.templates import (
    AbstractTemplateRenderer,
    AbstractTemplateRendererFactory,
)


class FString(InlineTemplate):
    """Render Fstring"""


class FStringTemplateRenderer(AbstractTemplateRenderer[FString]):
    def render_template(self, template: InlineTemplate) -> str:
        return template.template.format(**template.model_dump())


class FStringTemplateRendererFactory(AbstractTemplateRendererFactory[FString]):
    def __call__(self, request: Request) -> AbstractTemplateRenderer[FString]:
        return FStringTemplateRenderer(request)


@configure
def includeme(conf: Configurator) -> None:
    conf.add_renderer(FStringTemplateRendererFactory())
