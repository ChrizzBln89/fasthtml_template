from fasthtml.common import *


def navbar():
    return Nav(cls="navbar bg-base-200 shadow-sm")(
        Div(cls="flex-1")(
            A("Portfolio Tracker", href="/", cls="btn btn-ghost text-xl"),
        ),
        Div(cls="flex-none")(
            Ul(cls="menu menu-horizontal px-1")(
                Li(A("Dashboard", href="/")),
                Li(A("Portfolios", href="/portfolios")),
            ),
        ),
    )
