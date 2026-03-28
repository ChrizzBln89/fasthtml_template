from fasthtml.common import *


def navbar():
    return Nav(cls="navbar bg-base-200 shadow-sm")(
        Div(cls="flex-1")(
            A("Hello World", href="/", cls="btn btn-ghost text-xl"),
        ),
    )
