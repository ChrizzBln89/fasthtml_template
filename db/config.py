import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

STAGE = os.getenv("STAGE", "DEV")
DATABASE_URL = os.getenv("DATABASE_URL", "")


def get_db():
    if STAGE == "PROD" and DATABASE_URL:
        from fastpg import pg
        return pg(DATABASE_URL)
    else:
        from fastlite import database
        return database("data.db")


db = get_db()
