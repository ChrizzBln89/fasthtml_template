from fasthtml.common import *


def hero_card(title, subtitle=""):
    return Div(cls="hero min-h-[50vh]")(
        Div(cls="hero-content text-center")(
            Div(cls="max-w-md")(
                H1(title, cls="text-5xl font-bold"),
                P(subtitle, cls="py-6") if subtitle else None,
            ),
        ),
    )
