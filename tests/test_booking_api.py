"""
Tests for Booking API Endpoints

TODO: Implement all test methods.
These tests verify the REST API endpoints work correctly.
"""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from datetime import datetime
from fastapi import FastAPI
from fastapi.testclient import TestClient
import asyncio

from src.main import app
from src.api.routes import set_booking_service, router
from src.services.booking_service import BookingService
from src.models.appointment import (
    Appointment,
    BookingResult,
    ServiceType,
    SlotStatus,
    TimeSlot,
)


class TestGetSlotsEndpoint:
    """Tests for GET /api/slots/{pharmacy_id}/{date} endpoint."""

    @pytest.fixture
    def mock_booking_service(self):
        """Create a mock booking service."""
        service = MagicMock(spec=BookingService)
        service.get_available_slots = AsyncMock()
        service.book_appointment = AsyncMock()
        service.cancel_appointment = AsyncMock()
        service.get_appointment = AsyncMock()
        return service

    @pytest.fixture
    def app_with_service(self, mock_booking_service):
        """Create a FastAPI app with mocked booking service."""
        test_app = FastAPI()
        test_app.include_router(router)
        set_booking_service(mock_booking_service)
        return test_app

    @pytest.fixture
    def client(self, app_with_service):
        """Create a test client."""
        return TestClient(app_with_service)

    @pytest.fixture
    def sample_slots(self):
        """Create sample available slots."""
        return [
            TimeSlot(
                pharmacy_id="pharma_downtown",
                slot_time=datetime(2024, 3, 15, 9, 0),
                status=SlotStatus.AVAILABLE,
                duration_minutes=30,
            ),
            TimeSlot(
                pharmacy_id="pharma_downtown",
                slot_time=datetime(2024, 3, 15, 9, 30),
                status=SlotStatus.AVAILABLE,
                duration_minutes=30,
            ),
        ]

    # =========================================================================
    # TODO: Implement the following tests
    # =========================================================================

    def test_get_slots_returns_available_slots(
        self, client, mock_booking_service, sample_slots
    ):
        """
        Test that GET /api/slots returns available time slots.
        
        Scenario:
        - Pharmacy has available slots
        - Should return 200 with list of slots
        """
        # TODO: Implement this test
        # Hints:
        # - Set up mock_booking_service.get_available_slots.return_value = sample_slots
        # - Make GET request to /api/slots/pharma_downtown/2024-03-15
        # - Assert response status is 200
        # - Assert response contains slots
        pytest.skip("TODO: Implement this test")

    def test_get_slots_empty_when_no_availability(
        self, client, mock_booking_service
    ):
        """
        Test that GET /api/slots returns empty list when no slots available.
        """
        # TODO: Implement this test
        # - Set up mock to return empty list
        # - Assert response has empty slots list
        pytest.skip("TODO: Implement this test")

    def test_get_slots_invalid_date_format(self, client, mock_booking_service):
        """
        Test that GET /api/slots returns error for invalid date format.
        """
        # TODO: Implement this test (optional)
        pytest.skip("TODO: Implement this test")


class TestCreateAppointmentEndpoint:
    """Tests for POST /api/appointments endpoint."""

    @pytest.fixture
    def mock_booking_service(self):
        """Create a mock booking service."""
        service = MagicMock(spec=BookingService)
        service.get_available_slots = AsyncMock()
        service.book_appointment = AsyncMock()
        service.cancel_appointment = AsyncMock()
        service.get_appointment = AsyncMock()
        return service

    @pytest.fixture
    def app_with_service(self, mock_booking_service):
        """Create a FastAPI app with mocked booking service."""
        test_app = FastAPI()
        test_app.include_router(router)
        set_booking_service(mock_booking_service)
        return test_app

    @pytest.fixture
    def client(self, app_with_service):
        """Create a test client."""
        return TestClient(app_with_service)

    @pytest.fixture
    def valid_appointment_request(self):
        """Create a valid appointment request payload."""
        return {
            "pharmacy_id": "pharma_downtown",
            "slot_time": "2024-03-15T14:00:00",
            "patient_id": "patient_123",
            "service_type": "vaccination",
        }

    @pytest.fixture
    def sample_appointment(self):
        """Create a sample appointment."""
        return Appointment(
            id="apt_12345",
            pharmacy_id="pharma_downtown",
            slot_time=datetime(2024, 3, 15, 14, 0),
            patient_id="patient_123",
            service_type=ServiceType.VACCINATION,
        )

    # =========================================================================
    # TODO: Implement the following tests
    # =========================================================================

    def test_create_appointment_success(
        self, client, mock_booking_service, valid_appointment_request, sample_appointment
    ):
        """
        Test that POST /api/appointments creates an appointment successfully.
        
        Scenario:
        - Valid request with available slot
        - Should return 201 Created with appointment details
        """
        # TODO: Implement this test
        # Hints:
        # - Set up mock_booking_service.book_appointment.return_value = (BookingResult.SUCCESS, sample_appointment)
        # - Make POST request with valid_appointment_request
        # - Assert response status is 201
        # - Assert response contains appointment with correct ID
        pytest.skip("TODO: Implement this test")

    def test_create_appointment_returns_409_when_slot_taken(
        self, client, mock_booking_service, valid_appointment_request
    ):
        """
        Test that POST /api/appointments returns 409 Conflict when slot is taken.
        
        Scenario:
        - Slot is already booked
        - Should return 409 Conflict
        """
        # TODO: Implement this test
        # Hints:
        # - Set up mock to return (BookingResult.SLOT_UNAVAILABLE, None)
        # - Make POST request
        # - Assert response status is 409
        pytest.skip("TODO: Implement this test")

    def test_create_appointment_returns_404_when_pharmacy_not_found(
        self, client, mock_booking_service, valid_appointment_request
    ):
        """
        Test that POST /api/appointments returns 404 when pharmacy doesn't exist.
        """
        # TODO: Implement this test
        # - Set up mock to return (BookingResult.PHARMACY_NOT_FOUND, None)
        # - Assert response status is 404
        pytest.skip("TODO: Implement this test")

    def test_create_appointment_validates_required_fields(
        self, client, mock_booking_service
    ):
        """
        Test that POST /api/appointments validates required fields.
        """
        # TODO: Implement this test
        # - Make request with missing fields
        # - Assert response status is 422 (validation error)
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_concurrent_create_appointments_returns_one_success(
        self, mock_booking_service
    ):
        """
        CRITICAL TEST: Concurrent booking requests to same slot.
        
        Scenario:
        - 10 concurrent POST requests for the same slot
        - Only 1 should return 201 Created
        - Other 9 should return 409 Conflict
        """
        # TODO: Implement this test
        # This is a more advanced integration test
        # Hints:
        # - Use httpx.AsyncClient for async requests
        # - Create 10 concurrent requests with asyncio.gather
        # - Count 201 and 409 responses
        # - Assert exactly 1x 201 and 9x 409
        pytest.skip("TODO: Implement this test")


class TestGetAppointmentEndpoint:
    """Tests for GET /api/appointments/{appointment_id} endpoint."""

    @pytest.fixture
    def mock_booking_service(self):
        """Create a mock booking service."""
        service = MagicMock(spec=BookingService)
        service.get_available_slots = AsyncMock()
        service.book_appointment = AsyncMock()
        service.cancel_appointment = AsyncMock()
        service.get_appointment = AsyncMock()
        return service

    @pytest.fixture
    def app_with_service(self, mock_booking_service):
        """Create a FastAPI app with mocked booking service."""
        test_app = FastAPI()
        test_app.include_router(router)
        set_booking_service(mock_booking_service)
        return test_app

    @pytest.fixture
    def client(self, app_with_service):
        """Create a test client."""
        return TestClient(app_with_service)

    @pytest.fixture
    def sample_appointment(self):
        """Create a sample appointment."""
        return Appointment(
            id="apt_12345",
            pharmacy_id="pharma_downtown",
            slot_time=datetime(2024, 3, 15, 14, 0),
            patient_id="patient_123",
            service_type=ServiceType.VACCINATION,
        )

    # =========================================================================
    # TODO: Implement the following tests
    # =========================================================================

    def test_get_appointment_success(
        self, client, mock_booking_service, sample_appointment
    ):
        """
        Test that GET /api/appointments/{id} returns appointment details.
        """
        # TODO: Implement this test
        # - Set up mock to return sample_appointment
        # - Make GET request
        # - Assert response status is 200
        # - Assert response contains correct appointment details
        pytest.skip("TODO: Implement this test")

    def test_get_appointment_returns_404_when_not_found(
        self, client, mock_booking_service
    ):
        """
        Test that GET /api/appointments/{id} returns 404 when not found.
        """
        # TODO: Implement this test
        # - Set up mock to return None
        # - Assert response status is 404
        pytest.skip("TODO: Implement this test")


class TestCancelAppointmentEndpoint:
    """Tests for DELETE /api/appointments/{appointment_id} endpoint."""

    @pytest.fixture
    def mock_booking_service(self):
        """Create a mock booking service."""
        service = MagicMock(spec=BookingService)
        service.get_available_slots = AsyncMock()
        service.book_appointment = AsyncMock()
        service.cancel_appointment = AsyncMock()
        service.get_appointment = AsyncMock()
        return service

    @pytest.fixture
    def app_with_service(self, mock_booking_service):
        """Create a FastAPI app with mocked booking service."""
        test_app = FastAPI()
        test_app.include_router(router)
        set_booking_service(mock_booking_service)
        return test_app

    @pytest.fixture
    def client(self, app_with_service):
        """Create a test client."""
        return TestClient(app_with_service)

    # =========================================================================
    # TODO: Implement the following tests
    # =========================================================================

    def test_cancel_appointment_success(self, client, mock_booking_service):
        """
        Test that DELETE /api/appointments/{id} cancels the appointment.
        """
        # TODO: Implement this test
        # - Set up mock_booking_service.cancel_appointment.return_value = True
        # - Make DELETE request
        # - Assert response status is 200
        pytest.skip("TODO: Implement this test")

    def test_cancel_appointment_returns_404_when_not_found(
        self, client, mock_booking_service
    ):
        """
        Test that DELETE /api/appointments/{id} returns 404 when not found.
        """
        # TODO: Implement this test
        # - Set up mock to return False
        # - Assert response status is 404
        pytest.skip("TODO: Implement this test")

    def test_cancel_appointment_frees_slot_for_rebooking(
        self, mock_booking_service
    ):
        """
        Integration test: After cancellation, slot should be available again.
        """
        # TODO: Implement this test (optional)
        # - Book a slot
        # - Cancel the booking
        # - Verify slot appears in available slots
        pytest.skip("TODO: Implement this test")
