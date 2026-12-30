from fastlife import Configurator, configure
from fastlife.shared_utils.resolver import resolve


@configure
def includeme(conf: Configurator):

    settings = conf.registry.settings
    css_class = resolve(settings.xcomponent_global_catalog_class)()

    def css():
        return css_class

    conf.register_xproperty("theme", css, namespace="fastlife")
