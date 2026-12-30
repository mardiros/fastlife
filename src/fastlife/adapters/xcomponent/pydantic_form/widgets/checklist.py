"""
Widget for field of type Set.
"""

from collections.abc import Sequence
from typing import Any, Self

from pydantic import BaseModel, Field, model_validator

from fastlife.adapters.xcomponent.registry import PYDANTICFORM_CATALOG_NS, x_component

from .base import Widget


class Checkable(BaseModel):
    """A checkable field from a checklist."""

    label: str
    name: str
    value: str
    token: str
    checked: bool
    error: str | None = Field(default=None)

    id: str | None = Field(default=None)
    field_name: str | None = Field(default=None)

    @model_validator(mode="after")
    def fill_props(self) -> Self:
        self.id = f"{self.name}-{self.value}-{self.token}".replace(".", "-")
        self.field_name = f"{self.name}[]"
        return self


@x_component(namespace=PYDANTICFORM_CATALOG_NS)
def PydanticFormChecklistItem(value: Checkable, globals: Any) -> str:
    return """
    from fastlife import i18n;

    <div class="flex items-center mb-4">
        <Checkbox name={value.field_name} type="checkbox"
            id={value.id}
            value={value.value}
            checked={value.checked} />
        <Label for={value.id}
            class="ms-2 text-base text-neutral-900 dark:text-white">
            {i18n.gettext(value.label)}
        </Label>
        <OptionalErrorText text={value.error} />
    </div>
    """


class ChecklistWidget(Widget[Sequence[Checkable]]):
    """
    Widget for field of type Set.
    """

    template = """
    from fastlife import i18n, theme;

    <Widget widget_id={id} removable={removable}>
      <Details>
        <Summary id={id + '-summary'}>
          <H3 class={theme.H3_SUMMARY_CLASS}>{i18n.gettext(title)}</H3>
          <OptionalErrorText text={error} />
        </Summary>
        <div class="p-4">
          {
            for (v in value) <>
                <PydanticFormChecklistItem value={v} />
            </>
          }
        </div>
      </Details>
    </Widget>
    """
