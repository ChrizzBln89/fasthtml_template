from fasthtml.common import *
from frontend.components.cards import hero_card


def dashboard_page():
    return Div(cls="space-y-6")(
        hero_card("Hello, World!", "A FastHTML template with HTMX, DaisyUI & Tailwind CSS."),
    )
