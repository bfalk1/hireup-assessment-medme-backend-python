"""
API Routes

TODO: Implement the REST API endpoints for the appointment system.

Endpoints to implement:
- GET /api/slots/{pharmacy_id}/{date} - Get available time slots
- POST /api/appointments - Book an appointment
- GET /api/appointments/{appointment_id} - Get appointment details
- DELETE /api/appointments/{appointment_id} - Cancel an appointment
"""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional

from src.models.appointment import (
    Appointment,
    AppointmentCreate,
    AppointmentResponse,
    AvailableSlotsResponse,
    BookingResult,
    TimeSlot,
)
from src.services.booking_service import BookingService


router = APIRouter(prefix="/api", tags=["appointments"])


# Dependency to get the booking service
# This will be set by main.py
_booking_service: Optional[BookingService] = None


def set_booking_service(service: BookingService) -> None:
    """Set the booking service instance. Called from main.py."""
    global _booking_service
    _booking_service = service


def get_booking_service() -> BookingService:
    """Dependency to get the booking service."""
    if _booking_service is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Booking service not initialized"
        )
    return _booking_service


@router.get("/slots/{pharmacy_id}/{date}", response_model=AvailableSlotsResponse)
async def get_available_slots(
    pharmacy_id: str,
    date: str,
    service: BookingService = Depends(get_booking_service),
):
    """
    Get available time slots for a pharmacy on a specific date.
    
    Args:
        pharmacy_id: The pharmacy identifier (e.g., "pharma_downtown")
        date: Date in YYYY-MM-DD format (e.g., "2024-03-15")
        
    Returns:
        AvailableSlotsResponse with list of available slots
        
    TODO: Implement this endpoint:
    - Call service.get_available_slots()
    - Return the response with pharmacy_id, date, and slots
    - Handle errors appropriately
    """
    # TODO: Implement
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="get_available_slots endpoint not implemented"
    )


@router.post("/appointments", response_model=AppointmentResponse)
async def create_appointment(
    request: AppointmentCreate,
    service: BookingService = Depends(get_booking_service),
):
    """
    Book an appointment.
    
    Args:
        request: AppointmentCreate with pharmacy_id, slot_time, patient_id, service_type
        
    Returns:
        AppointmentResponse with booking result
        
    Status Codes:
        201 Created - Appointment booked successfully
        409 Conflict - Slot is already booked
        404 Not Found - Pharmacy or slot doesn't exist
        400 Bad Request - Invalid request data
        
    TODO: Implement this endpoint:
    - Call service.book_appointment()
    - Return 201 with appointment on success
    - Return 409 Conflict if slot is unavailable
    - Return 404 if pharmacy not found
    - Handle other error cases appropriately
    """
    # TODO: Implement
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="create_appointment endpoint not implemented"
    )


@router.get("/appointments/{appointment_id}", response_model=Appointment)
async def get_appointment(
    appointment_id: str,
    service: BookingService = Depends(get_booking_service),
):
    """
    Get appointment details by ID.
    
    Args:
        appointment_id: The appointment identifier
        
    Returns:
        Appointment details
        
    Status Codes:
        200 OK - Appointment found
        404 Not Found - Appointment doesn't exist
        
    TODO: Implement this endpoint:
    - Call service.get_appointment()
    - Return appointment if found
    - Return 404 if not found
    """
    # TODO: Implement
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="get_appointment endpoint not implemented"
    )


@router.delete("/appointments/{appointment_id}")
async def cancel_appointment(
    appointment_id: str,
    service: BookingService = Depends(get_booking_service),
):
    """
    Cancel an appointment.
    
    Args:
        appointment_id: The appointment identifier
        
    Returns:
        Success message
        
    Status Codes:
        200 OK - Appointment cancelled
        404 Not Found - Appointment doesn't exist
        
    TODO: Implement this endpoint:
    - Call service.cancel_appointment()
    - Return success message if cancelled
    - Return 404 if not found
    """
    # TODO: Implement
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="cancel_appointment endpoint not implemented"
    )
