from fasthtml.common import *
from db.models import portfolios, assets, Portfolio
from frontend.components.tables import data_table


def portfolio_list_page():
    all_portfolios = portfolios()
    rows = [[p.name, p.description or "—", A("View", href=f"/portfolios/{p.id}", cls="link link-primary")] for p in all_portfolios]

    form = Form(method="post", action="/portfolios", cls="flex gap-2 items-end")(
        Input(name="name", placeholder="Portfolio name", cls="input input-bordered", required=True),
        Input(name="description", placeholder="Description", cls="input input-bordered"),
        Button("Create", type="submit", cls="btn btn-primary"),
    )

    return Div(cls="space-y-6")(
        H1("Portfolios", cls="text-3xl font-bold"),
        Div(cls="card bg-base-100 shadow-xl")(
            Div(cls="card-body")(
                H2("New Portfolio", cls="card-title"),
                form,
            ),
        ),
        data_table(["Name", "Description", ""], rows) if rows else P("No portfolios yet."),
    )


def portfolio_detail_page(portfolio_id: int):
    portfolio = portfolios[portfolio_id]
    portfolio_assets = [a for a in assets() if a.portfolio_id == portfolio_id]
    rows = [[a.symbol, f"{a.shares:.2f}", f"${a.avg_cost:.2f}"] for a in portfolio_assets]

    form = Form(method="post", action=f"/portfolios/{portfolio_id}/assets", cls="flex gap-2 items-end")(
        Input(name="symbol", placeholder="Symbol (e.g. AAPL)", cls="input input-bordered", required=True),
        Input(name="shares", type="number", step="0.01", placeholder="Shares", cls="input input-bordered", required=True),
        Input(name="avg_cost", type="number", step="0.01", placeholder="Avg Cost", cls="input input-bordered", required=True),
        Button("Add Asset", type="submit", cls="btn btn-primary"),
    )

    return Div(cls="space-y-6")(
        H1(portfolio.name, cls="text-3xl font-bold"),
        P(portfolio.description or "", cls="text-base-content/70"),
        Div(cls="card bg-base-100 shadow-xl")(
            Div(cls="card-body")(
                H2("Add Asset", cls="card-title"),
                form,
            ),
        ),
        Div(cls="card bg-base-100 shadow-xl")(
            Div(cls="card-body")(
                H2("Holdings", cls="card-title"),
                data_table(["Symbol", "Shares", "Avg Cost"], rows) if rows else P("No assets yet."),
            ),
        ),
    )
