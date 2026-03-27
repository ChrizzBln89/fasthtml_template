from dataclasses import dataclass
from db.config import db


@dataclass
class Portfolio:
    name: str
    description: str = ""
    created_at: str = ""
    id: int = None


@dataclass
class Asset:
    portfolio_id: int
    symbol: str
    shares: float = 0.0
    avg_cost: float = 0.0
    id: int = None


@dataclass
class Transaction:
    portfolio_id: int
    symbol: str
    action: str = ""    # BUY or SELL
    shares: float = 0.0
    price: float = 0.0
    date: str = ""
    id: int = None


portfolios = db.create(Portfolio, pk="id", if_not_exists=True)
assets = db.create(Asset, pk="id", if_not_exists=True)
transactions = db.create(Transaction, pk="id", if_not_exists=True)
