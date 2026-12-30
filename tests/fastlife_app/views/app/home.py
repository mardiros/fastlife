from typing import Annotated

from fastlife import (
    FormModel,
    XTemplate,
    form_model,
    view_config,
)
from fastlife.adapters.xcomponent.registry import x_property
from tests.fastlife_app.models import Account, Group, Person


@x_property(namespace="tests.fastlife_app")
def all_groups():
    return []


class HelloWorld(XTemplate):
    namespace = "tests.fastlife_app.components.helloworld"
    template = """<HelloWorld person={person} />"""
    person: Person


@view_config("home", "/", methods=["GET", "POST"])
async def hello_world(
    person: Annotated[FormModel[Person], form_model(Person, "person")],
) -> HelloWorld:
    return HelloWorld(person=person.model)


class AutoForm(XTemplate):
    template = """
    from fastlife.pydantic_form import form;
    from layout import Layout;

    <Layout>
      <div class="max-w-screen-lg mx-auto px-5 bg-white min-h-sceen">
        <Form hx-post="">
          { form.render_fieldset(model=model) }
          <Button>Submit</Button>
        </Form>
      </div>
    </Layout>
    """
    model: FormModel[Account]


@view_config("autoform", "/autoform", methods=["GET", "POST"])
async def autoform(
    account: Annotated[FormModel[Account], form_model(Account)],
) -> AutoForm:
    return AutoForm(
        model=account,
        properties={
            "tests.fastlife_app.all_groups": [
                Group(name="admin"),
                Group(name="editor"),
                Group(name="moderator"),
            ]
        },
    )
