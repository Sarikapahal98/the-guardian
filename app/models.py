"""Database models for The Guardian."""
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column, relationship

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
    itineraries: Mapped[list["Itinerary"]] = relationship( 
        back_populates="trip", cascade="all, delete-orphan"
    )


class Itinerary(db.Model):
    """One candidate door-to-door plan for a trip."""

    __tablename__ = "itinerary"

    id: Mapped[int] = mapped_column(primary_key=True)
    trip_id: Mapped[int] = mapped_column(db.ForeignKey("trip.id"))

    trip: Mapped["Trip"] = relationship(back_populates="itineraries")

    legs: Mapped[list["Leg"]] = relationship(
        back_populates="itinerary", cascade="all, delete-orphan", order_by="Leg.sequence"
    )


class Leg(db.Model):
    """One segment of an itinerary, such as a cab ride or a flight."""

    __tablename__ = "leg"

    id: Mapped[int] = mapped_column(primary_key=True)
    itinerary_id: Mapped[int] = mapped_column(db.ForeignKey("itinerary.id"))

    sequence: Mapped[int]
    segment: Mapped[str] = mapped_column(db.String(20))
    mode: Mapped[str] = mapped_column(db.String(20))
    from_place: Mapped[str] = mapped_column(db.String(120))
    to_place: Mapped[str] = mapped_column(db.String(120))
    depart_at: Mapped[datetime]
    arrive_at: Mapped[datetime]
    cost_inr: Mapped[int]
    service_name: Mapped[str | None] = mapped_column(db.String(80))

    itinerary: Mapped["Itinerary"] = relationship(back_populates="legs")