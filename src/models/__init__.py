"""Data models for the appointment system."""

from src.models.appointment import (
    Appointment,
    AppointmentCreate,
    BookingResult,
    ServiceType,
    TimeSlot,
    SlotStatus,
)

__all__ = [
    "Appointment",
    "AppointmentCreate",
    "BookingResult",
    "ServiceType",
    "TimeSlot",
    "SlotStatus",
]
