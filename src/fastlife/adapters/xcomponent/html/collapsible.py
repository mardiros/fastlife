"""Collapsible components, using details/summary."""

from xcomponent import XNode

from fastlife.adapters.xcomponent.registry import BUILTINS_CATALOG_NS, x_component


@x_component(namespace=BUILTINS_CATALOG_NS)
def Details(
    children: XNode,
    id: str | None = None,
    class_: str | None = None,
    open: bool = True,
) -> str:
    """
    Produce a ``<details>`` html node in order to create a collapsible box.

    .. code-block:: html

      from fastlife import theme;
      <Details>
        <Summary id="my-summary">
          <H3 class={theme.H3_SUMMARY_CLASS}>A title</H3>
        </Summary>
        <div>
          Some content
        </div>
      </Details>

    :param id: unique identifier of the element.
    :param class_: css class for the node, defaults to
        :attr:`fastlife.template_globals.Globals.DETAILS_CLASS`.
    :param open: open/close state.
    """
    return """
    from fastlife import theme;

    <details id={id} class={class_ or theme.DETAILS_CLASS} open={open}>
        {children}
    </details>
    """


@x_component(namespace=BUILTINS_CATALOG_NS)
def Summary(
    children: XNode,
    id: str | None = None,
    class_: str | None = None,
    open: bool = True,
) -> str:
    """
    Create html ``<summary>`` node for the
    :func:`fastlife.adapters.xcomponent.html.collapsible.Details` component.

    :param id: unique identifier of the element.
    :param class_: css class for the node, defaults to
        :attr:`fastlife.template_globals.Globals.SUMMARY_CLASS`.
    :param open: Open or collapse the content of the details.
    """
    return """
    from fastlife import theme;

    <summary id={id} class={class_ or theme.SUMMARY_CLASS}
      style="list-style: none; -webkit-user-select: none; -moz-user-select: none; -ms-user-select: none; user-select: none;"
      onclick={"document.getElementById('" + id + "-icon').classList.toggle('rotate-90')"}>
      <Icon name="chevron-right" id={id + '-icon'}
        class={
            if (open) {
                theme.SUMMARY_OPEN_ICON_CLASS
            }
            else {
                theme.SUMMARY_CLOSED_ICON_CLASS
            }
        }/>
        { children }
    </summary>
    """
