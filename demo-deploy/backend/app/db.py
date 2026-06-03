"""Where notes are stored.

No DATABASE_URL -> a local file (dev). With one -> real Postgres (prod).
Same code, both places.
"""

import os

from sqlmodel import Session, SQLModel, create_engine


def _normalize(url: str) -> str:
    # Neon/Render give "postgres://" — point it at the no-compile psycopg driver.
    if url.startswith("postgres://"):
        url = "postgresql://" + url[len("postgres://"):]
    if url.startswith("postgresql://"):
        url = "postgresql+psycopg://" + url[len("postgresql://"):]
    return url


DATABASE_URL = _normalize(os.getenv("DATABASE_URL", "sqlite:///./app.db"))
_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, echo=False, connect_args=_args)


def init_db() -> None:
    SQLModel.metadata.create_all(engine)  # make the table if missing


def get_session():
    with Session(engine) as session:
        yield session
