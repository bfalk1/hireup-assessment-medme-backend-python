"""
Tests for Booking Service

TODO: Implement all test methods.
These tests verify the core booking logic and conflict detection.
"""

import pytest
import asyncio
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock, patch

from src.services.booking_service import BookingService
from src.repositories.pharmacy_database import PharmacyDatabaseRepository
from src.models.appointment import (
    Appointment,
    BookingResult,
    ServiceType,
    SlotStatus,
    TimeSlot,
)


class TestBookingService:
    """Tests for the BookingService class."""

    @pytest.fixture
    def mock_repository(self):
        """Create a mock repository for testing."""
        repo = MagicMock(spec=PharmacyDatabaseRepository)
        repo.get_slots = AsyncMock()
        repo.get_slot = AsyncMock()
        repo.create_appointment = AsyncMock()
        repo.delete_appointment = AsyncMock()
        repo.get_appointment = AsyncMock()
        repo.pharmacy_exists = AsyncMock(return_value=True)
        return repo

    @pytest.fixture
    def booking_service(self, mock_repository):
        """Create a BookingService instance with mock repository."""
        return BookingService(mock_repository)

    @pytest.fixture
    def sample_slot(self):
        """Create a sample available time slot."""
        return TimeSlot(
            pharmacy_id="pharma_downtown",
            slot_time=datetime(2024, 3, 15, 14, 0),
            status=SlotStatus.AVAILABLE,
            duration_minutes=30,
        )

    @pytest.fixture
    def sample_slots(self):
        """Create a list of sample time slots."""
        base_date = datetime(2024, 3, 15, 9, 0)
        return [
            TimeSlot(
                pharmacy_id="pharma_downtown",
                slot_time=base_date.replace(hour=h),
                status=SlotStatus.AVAILABLE,
                duration_minutes=30,
            )
            for h in range(9, 17)
        ]

    # =========================================================================
    # TODO: Implement the following tests
    # =========================================================================

    @pytest.mark.asyncio
    async def test_get_available_slots_returns_slots(
        self, booking_service, mock_repository, sample_slots
    ):
        """
        Test that get_available_slots returns available time slots.
        
        Scenario:
        - Pharmacy has slots from 9 AM to 5 PM
        - Should return all available slots
        """
        # TODO: Implement this test
        # Hints:
        # - Set up mock_repository.get_slots to return sample_slots
        # - Call booking_service.get_available_slots("pharma_downtown", "2024-03-15")
        # - Assert slots are returned
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_get_available_slots_uses_cache(
        self, booking_service, mock_repository, sample_slots
    ):
        """
        CRITICAL TEST: Verify that available slots are cached for performance.
        
        Scenario:
        - First call should hit the repository
        - Second call should use cache (repository not called again)
        - Response time should be < 20ms for cached requests
        """
        # TODO: Implement this test
        # Hints:
        # - Set up mock_repository.get_slots to return sample_slots
        # - Call get_available_slots twice with same pharmacy/date
        # - Verify mock_repository.get_slots was called only ONCE
        # - Optionally measure response time of second call
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_book_appointment_success(
        self, booking_service, mock_repository, sample_slot
    ):
        """
        Test that booking an available slot succeeds.
        
        Scenario:
        - Slot at 2:00 PM is available
        - Book appointment for that slot
        - Should return SUCCESS with appointment details
        """
        # TODO: Implement this test
        # Hints:
        # - Set up mock_repository.get_slot to return sample_slot
        # - Set up mock_repository.create_appointment to return True
        # - Call book_appointment with valid parameters
        # - Assert result is BookingResult.SUCCESS
        # - Assert returned appointment has correct details
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_booking_returns_unavailable_when_slot_taken(
        self, booking_service, mock_repository
    ):
        """
        Test that booking a taken slot returns SLOT_UNAVAILABLE.
        
        Scenario:
        - Slot at 2:00 PM is already booked
        - Try to book same slot
        - Should return SLOT_UNAVAILABLE
        """
        # TODO: Implement this test
        # Hints:
        # - Set up a booked slot (status=SlotStatus.BOOKED)
        # - Or set up mock_repository.create_appointment to return False
        # - Call book_appointment
        # - Assert result is BookingResult.SLOT_UNAVAILABLE
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_concurrent_bookings_only_one_succeeds(self, mock_repository):
        """
        CRITICAL TEST: Verify that concurrent bookings don't cause double-booking.
        
        Scenario:
        - Slot at 2:00 PM is available
        - 10 concurrent requests try to book the same slot
        - EXACTLY ONE should succeed
        - The other 9 should fail with SLOT_UNAVAILABLE
        
        This tests the race condition handling.
        """
        # TODO: Implement this test
        # Hints:
        # - Create a BookingService with the mock repository
        # - Set up get_slot to return an available slot
        # - Set up create_appointment to return True (first call) or implement counter
        # - Use asyncio.gather to fire 10 concurrent book_appointment calls
        # - All calls should be for the same slot_time
        # - Count successes (BookingResult.SUCCESS) and failures (SLOT_UNAVAILABLE)
        # - Assert exactly 1 success and 9 failures
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_concurrent_bookings_different_slots_all_succeed(
        self, mock_repository
    ):
        """
        Test that concurrent bookings for DIFFERENT slots all succeed.
        
        Scenario:
        - 10 different time slots are available
        - 10 concurrent requests, each for a different slot
        - All 10 should succeed
        """
        # TODO: Implement this test
        # Hints:
        # - Create 10 different slot times
        # - Use asyncio.gather to book all 10 concurrently
        # - Assert all 10 results are BookingResult.SUCCESS
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_cancel_appointment_success(
        self, booking_service, mock_repository
    ):
        """
        Test that cancelling an appointment frees the slot.
        
        Scenario:
        - Appointment exists
        - Cancel the appointment
        - Should return True
        - Slot should become available again
        """
        # TODO: Implement this test
        # Hints:
        # - Set up mock_repository.get_appointment to return an appointment
        # - Set up mock_repository.delete_appointment to return True
        # - Call cancel_appointment
        # - Assert it returns True
        # - Verify cache was invalidated (slot should be available)
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_cancel_appointment_not_found(
        self, booking_service, mock_repository
    ):
        """
        Test that cancelling a non-existent appointment returns False.
        """
        # TODO: Implement this test
        # Hints:
        # - Set up mock_repository.get_appointment to return None
        # - Call cancel_appointment with invalid ID
        # - Assert it returns False
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_get_appointment_returns_appointment(
        self, booking_service, mock_repository
    ):
        """
        Test that get_appointment returns the appointment details.
        """
        # TODO: Implement this test
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_get_appointment_not_found_returns_none(
        self, booking_service, mock_repository
    ):
        """
        Test that get_appointment returns None for non-existent appointment.
        """
        # TODO: Implement this test
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_booking_invalid_pharmacy_returns_not_found(
        self, booking_service, mock_repository
    ):
        """
        Test that booking at non-existent pharmacy returns PHARMACY_NOT_FOUND.
        """
        # TODO: Implement this test
        # Hints:
        # - Set up mock_repository.pharmacy_exists to return False
        # - Call book_appointment with invalid pharmacy_id
        # - Assert result is BookingResult.PHARMACY_NOT_FOUND
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_cache_invalidated_after_booking(
        self, booking_service, mock_repository, sample_slots
    ):
        """
        Test that cache is invalidated after a successful booking.
        
        Scenario:
        - Get available slots (caches the result)
        - Book one slot
        - Get available slots again
        - The booked slot should not appear in the list
        """
        # TODO: Implement this test
        # Hints:
        # - Call get_available_slots (populates cache)
        # - Book one of the slots
        # - Call get_available_slots again
        # - Verify the booked slot is no longer in the list
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_cache_invalidated_after_cancellation(
        self, booking_service, mock_repository
    ):
        """
        Test that cache is invalidated after a cancellation.
        
        Scenario:
        - Slot is booked (not in available slots)
        - Cancel the appointment
        - Slot should now appear in available slots
        """
        # TODO: Implement this test
        pytest.skip("TODO: Implement this test")

    def test_invalidate_cache_clears_specific_pharmacy_date(
        self, booking_service
    ):
        """
        Test that invalidate_cache only clears the specific pharmacy/date.
        """
        # TODO: Implement this test
        pytest.skip("TODO: Implement this test")


class TestBookingServicePerformance:
    """Performance tests for the BookingService."""

    @pytest.fixture
    def real_repository(self):
        """Create a real repository for performance testing."""
        return PharmacyDatabaseRepository()

    @pytest.fixture
    def booking_service(self, real_repository):
        """Create a BookingService with real repository."""
        return BookingService(real_repository)

    @pytest.mark.asyncio
    async def test_cached_response_under_20ms(self, booking_service):
        """
        CRITICAL TEST: Verify that cached slot queries respond in < 20ms.
        
        This test uses the real repository to verify caching works.
        """
        # TODO: Implement this test
        # Hints:
        # - First call to get_available_slots (cache miss - will be slow)
        # - Measure time for second call
        # - Assert second call takes < 20ms (0.02 seconds)
        import time
        
        # Warm up cache
        # await booking_service.get_available_slots("pharma_downtown", "2024-03-15")
        
        # Measure cached call
        # start = time.perf_counter()
        # await booking_service.get_available_slots("pharma_downtown", "2024-03-15")
        # elapsed = time.perf_counter() - start
        
        # assert elapsed < 0.02, f"Cached response took {elapsed*1000:.2f}ms, should be < 20ms"
        pytest.skip("TODO: Implement this test")

    @pytest.mark.asyncio
    async def test_concurrent_booking_stress_test(self, booking_service):
        """
        Stress test: 50 concurrent bookings for the same slot.
        
        Should still result in exactly 1 success.
        """
        # TODO: Implement this test (optional, for extra credit)
        pytest.skip("TODO: Implement this test")
