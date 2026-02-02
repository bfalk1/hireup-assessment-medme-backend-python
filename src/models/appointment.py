"""
Appointment and Time Slot Models

These models define the data structures for the appointment system.
"""

from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field
import uuid


class ServiceType(str, Enum):
    """Types of services offered at pharmacies."""
    VACCINATION = "vaccination"
    CONSULTATION = "consultation"
    MEDICATION_REVIEW = "medication_review"


class SlotStatus(str, Enum):
    """Status of a time slot."""
    AVAILABLE = "available"
    BOOKED = "booked"
    BLOCKED = "blocked"  # Pharmacy blocked this slot


class BookingResult(str, Enum):
    """Result of a booking attempt."""
    SUCCESS = "success"
    SLOT_UNAVAILABLE = "slot_unavailable"
    INVALID_SLOT = "invalid_slot"
    PHARMACY_NOT_FOUND = "pharmacy_not_found"
    INVALID_SERVICE_TYPE = "invalid_service_type"


class TimeSlot(BaseModel):
    """Represents a bookable time slot at a pharmacy."""
    pharmacy_id: str
    slot_time: datetime
    status: SlotStatus = SlotStatus.AVAILABLE
    duration_minutes: int = 30
    appointment_id: Optional[str] = None

    class Config:
        frozen = False  # Allow mutation for cache updates

    def is_available(self) -> bool:
        """Check if the slot is available for booking."""
        return self.status == SlotStatus.AVAILABLE


class Appointment(BaseModel):
    """Represents a booked appointment."""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    pharmacy_id: str
    slot_time: datetime
    patient_id: str
    service_type: ServiceType
    created_at: datetime = Field(default_factory=datetime.utcnow)
    cancelled: bool = False

    class Config:
        frozen = False


class AppointmentCreate(BaseModel):
    """Request model for creating an appointment."""
    pharmacy_id: str
    slot_time: datetime
    patient_id: str
    service_type: ServiceType


class AppointmentResponse(BaseModel):
    """Response model for appointment endpoints."""
    appointment: Optional[Appointment] = None
    result: BookingResult
    message: str


class AvailableSlotsResponse(BaseModel):
    """Response model for available slots endpoint."""
    pharmacy_id: str
    date: str
    slots: list[TimeSlot]
    cached: bool = False
