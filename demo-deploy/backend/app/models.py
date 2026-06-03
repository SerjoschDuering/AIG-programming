"""Our data = one table. Each saved note is one row."""

from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class Item(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)  # unique row id, set by the DB
    text: str  # the note
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
