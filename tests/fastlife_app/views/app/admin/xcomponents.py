from xcomponent import XNode

from fastlife import XTemplate, x_component


@x_component(namespace="login")
def Layout(children: XNode):
    return """
    from layout import Layout;
    <>
    <!DOCTYPE html>
    <html>
        <Head />
        <Body>
            <div style="background: #ee0000">
            {children}
            </div>
        </Body>
    </html>
    </>
    """


class XSigninTemplate(XTemplate):
    namespace = "login"
