"""Database models for The Guardian."""
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column

from app.extensions import db


class Trip(db.Model):
    """One search request made by the user."""

    __tablename__ = "trip"

    id: Mapped[int] = mapped_column(primary_key=True)
    origin_name: Mapped[str] = mapped_column(db.String(120))
    destination_name: Mapped[str] = mapped_column(db.String(120))

    origin_lat: Mapped[float | None]
    origin_lon: Mapped[float | None]
    destination_lat: Mapped[float | None]
    destination_lon: Mapped[float | None]
    distance_km: Mapped[float | None]

    budget_inr: Mapped[int]
    depart_after: Mapped[datetime]
    deadline: Mapped[datetime]
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)
