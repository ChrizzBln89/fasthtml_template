from fasthtml.common import *
from db.models import portfolios, assets
from frontend.components.cards import stat_card, stats_row
from frontend.components.tables import data_table


def dashboard_page():
    all_portfolios = portfolios()
    all_assets = assets()

    stats = stats_row(
        stat_card("Portfolios", str(len(all_portfolios))),
        stat_card("Total Assets", str(len(all_assets))),
    )

    rows = [[p.name, p.description or "—", p.created_at or "—"] for p in all_portfolios]
    table = data_table(["Name", "Description", "Created"], rows)

    return Div(cls="space-y-6")(
        H1("Dashboard", cls="text-3xl font-bold"),
        stats,
        Div(cls="card bg-base-100 shadow-xl")(
            Div(cls="card-body")(
                H2("Your Portfolios", cls="card-title"),
                table if rows else P("No portfolios yet. Create one to get started."),
            ),
        ),
    )
