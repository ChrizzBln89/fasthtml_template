from dataclasses import dataclass
from db.config import db


@dataclass
class Visit:
    name: str
    id: int = None


visits = db.create(Visit, pk="id", if_not_exists=True)
