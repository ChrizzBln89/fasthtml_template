import os
from fasthtml.common import *
from frontend.components.navigation import navbar
from frontend.pages.dashboard import dashboard_page

PORT = int(os.getenv("PORT", 5001))

# Tailwind + DaisyUI via CDN
hdrs = (
    Link(rel="stylesheet", href="https://cdn.jsdelivr.net/npm/daisyui@4/dist/full.min.css"),
    Script(src="https://cdn.tailwindcss.com"),
)

app, rt = fast_app(hdrs=hdrs, live=True)


def page_layout(*content):
    return Div(cls="min-h-screen bg-base-200")(
        navbar(),
        Main(cls="container mx-auto p-6")(*content),
    )


@rt("/")
def get():
    return page_layout(dashboard_page())


serve(port=PORT)
