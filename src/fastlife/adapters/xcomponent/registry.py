from collections import defaultdict
from collections.abc import Callable

from xcomponent import Catalog
from xcomponent.service.catalog import Component, Function

from fastlife.adapters.tamahagane import RegistryHub, th_attach

BUILTINS_CATALOG_NS = "builtins"
PYDANTICFORM_CATALOG_NS = "pydantic_form"


class XComponentRegistry:
    """
    Build the XComponent catalog using tamahagane.

    To avoid a global catalog, we generate the catalog by scanning using
    tamahagane.
    """

    components: dict[str, dict[str, Component]]

    functions: dict[str, dict[str, Function]]
    properties: dict[
        str, dict[str, Function]
    ]  # FIXME type is Property in future xcomponent

    def __init__(self) -> None:
        self.components = defaultdict(dict)
        self.functions = defaultdict(dict)
        self.properties = defaultdict(dict)

    def register_xcomponent(
        self,
        name: str,
        component: Component,
        *,
        namespace: str,
    ) -> None:
        """Register a xcomponent component to the application template engine."""
        self.components[namespace][name] = component

    def register_xfunction(
        self,
        name: str,
        func: Function,
        *,
        namespace: str,
    ) -> None:
        """Register a xcomponent function to the application template engine."""
        self.functions[namespace][name] = func

    def register_xproperty(
        self,
        name: str,
        prop: Function,
        *,
        namespace: str,
    ) -> None:
        """Register a xcomponent function to the application template engine."""
        self.properties[namespace][name] = prop

    def build_catalog(self) -> Catalog:
        catalog = Catalog()
        for ns, components in self.components.items():
            for name, component in components.items():
                catalog.component(name, namespace=ns)(component)

        for ns, functions in self.functions.items():
            for name, function in functions.items():
                catalog.function(name, namespace=ns)(function)

        for ns, properties in self.properties.items():
            for name, property in properties.items():
                catalog.property(name, namespace=ns)(property)

        return catalog


def x_component(
    *,
    name: str | None = None,
    namespace: str | None = None,
) -> Callable[[Component], Component]:
    """
    Register a component to the XComponent catalog for the application.

    It differ from from @catalog.component decorator of the xcomponent library,
    in the way the catalog is created.
    The fastlife configurator will register the component to a catalog during
    the configuration.

    :param name: override the name of the component, default is the python function
        name.
    :param use: import a catalog as a namespace components.
    """

    def decorator(wrapped: Component) -> Component:
        def callback(registry: RegistryHub) -> None:
            registry.fastlife.register_xcomponent(
                name or wrapped.__name__,  # type: ignore
                wrapped,
                namespace=namespace or wrapped.__module__,
            )

        th_attach(wrapped, callback)
        return wrapped

    return decorator


def x_function(
    *,
    name: str | None = None,
    namespace: str | None = None,
) -> Callable[[Function], Function]:
    """
    Register a component to the XComponent function for the application.

    It differ from from @catalog.function decorator of the xcomponent library,
    in the way the catalog is created.
    The fastlife configurator will register the function to a catalog during
    the configuration.

    :param name: override the name of the function, default is the python function name.
    """
    function_name = name

    def decorator(wrapped: Function) -> Function:
        def callback(registry: RegistryHub) -> None:
            registry.fastlife.register_xfunction(
                function_name or wrapped.__name__,  # type: ignore
                wrapped,
                namespace=namespace or wrapped.__module__,
            )

        th_attach(wrapped, callback)
        return wrapped

    return decorator


def x_property(
    *,
    name: str | None = None,
    namespace: str | None = None,
) -> Callable[[Function], Function]:
    """
    Register a component to the XComponent function for the application.

    It differ from from @catalog.function decorator of the xcomponent library,
    in the way the catalog is created.
    The fastlife configurator will register the function to a catalog during
    the configuration.

    :param name: override the name of the function, default is the python function name.
    """
    function_name = name

    def decorator(wrapped: Function) -> Function:
        def callback(registry: RegistryHub) -> None:
            registry.fastlife.register_xproperty(
                function_name or wrapped.__name__,  # type: ignore
                wrapped,
                namespace=namespace or wrapped.__module__,
            )

        th_attach(wrapped, callback)
        return wrapped

    return decorator
