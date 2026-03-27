from fasthtml.common import *


def stat_card(title, value, description=""):
    return Div(cls="stat")(
        Div(title, cls="stat-title"),
        Div(value, cls="stat-value"),
        Div(description, cls="stat-desc") if description else None,
    )


def stats_row(*cards):
    return Div(cls="stats shadow w-full")(*cards)
