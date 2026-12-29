"""Text components."""

from xcomponent import XNode

from fastlife.adapters.xcomponent.registry import BUILTINS_CATALOG_NS, x_component


@x_component(namespace=BUILTINS_CATALOG_NS)
def P(
    children: XNode,
    id: str | None = None,
    class_: str | None = None,
) -> str:
    """
    <p> html tag rendering

    :param children: child node.
    :param id: unique identifier of the element.
    :param class_: css class for the node, defaults to
        :attr:`fastlife.template_globals.Globals.P_CLASS`.
    """
    return """
    from fastlife import theme;

    <p id={id} class={class_ or theme.P_CLASS}>
      {children}
    </p>
    """
