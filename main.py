import os
from datetime import datetime
from dotenv import load_dotenv
from fasthtml.common import *
from frontend.components.navigation import navbar
from frontend.pages.dashboard import dashboard_page
from frontend.pages.portfolio import portfolio_list_page, portfolio_detail_page
from db.models import portfolios, assets, Portfolio, Asset

load_dotenv()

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


# --- Dashboard ---
@rt("/")
def get():
    return page_layout(dashboard_page())


# --- Portfolios ---
@rt("/portfolios")
def get():
    return page_layout(portfolio_list_page())


@rt("/portfolios")
def post(name: str, description: str = ""):
    portfolios.insert(Portfolio(name=name, description=description, created_at=datetime.now().isoformat()[:10]))
    return Redirect("/portfolios")


@rt("/portfolios/{portfolio_id}")
def get(portfolio_id: int):
    return page_layout(portfolio_detail_page(portfolio_id))


@rt("/portfolios/{portfolio_id}/assets")
def post(portfolio_id: int, symbol: str, shares: float, avg_cost: float):
    assets.insert(Asset(portfolio_id=portfolio_id, symbol=symbol.upper(), shares=shares, avg_cost=avg_cost))
    return Redirect(f"/portfolios/{portfolio_id}")


serve(port=PORT)
