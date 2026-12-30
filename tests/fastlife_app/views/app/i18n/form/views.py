from typing import Annotated, Any

from fastapi import Path, Response
from pydantic import BaseModel

from fastlife import view_config
from fastlife.adapters.fastapi.form_data import MappingFormData
from fastlife.adapters.fastapi.request import Request
from fastlife.adapters.xcomponent.registry import x_component
from fastlife.domain.model.form import FormModel
from fastlife.domain.model.template import XTemplate
from fastlife.shared_utils.resolver import resolve


@x_component(namespace="i18nform")
def TestForm(model: BaseModel) -> str:
    return """
    from fastlife.pydantic_form import form;
    from layout import Layout;
    <Layout>
      <div class="max-w-(--breakpoint-lg) mx-auto px-5 bg-white min-h-sceen">
        <Form method="post">
          { form.render_fieldset(model) }
          <Button>Submit</Button>
        </Form>
      </div>
    </Layout>
    """


class TestFormPage(XTemplate):
    namespace = "i18nform"
    template = "<TestForm model={model} />"
    model: FormModel[Any]


@view_config("i18nform", "/{locale}/forms/{type}", methods=["GET", "POST"])
async def i18nform(
    request: Request,
    type: Annotated[str, Path],
    data: MappingFormData,
) -> TestFormPage | Response:
    cls = resolve(f"tests.fastlife_app.views.app.i18n.form.{type}:Form")
    if request.method == "POST":
        model = FormModel[BaseModel].from_payload(
            request.registry.settings.form_data_model_prefix, cls, data
        )
        if model.is_valid:
            return Response(
                model.model.model_dump_json(),
                headers={"Content-Type": "application/json"},
            )
    else:
        model = FormModel[Any].default(
            request.registry.settings.form_data_model_prefix, cls
        )
    return TestFormPage(model=model)
