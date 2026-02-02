"""
Pharmacy Database Repository

This simulates the slow legacy pharmacy database system with ~100ms latency per operation.
DO NOT call this directly on every request - you must implement caching!

IMPORTANT: DO NOT MODIFY THIS FILE.
This class is provided as-is and must be used as specified.
"""

import asyncio
from datetime import datetime, timedelta
from typing import Dict, List, Optional

from src.models.appointment import (
    Appointment,
    ServiceType,
    SlotStatus,
    TimeSlot,
)


class PharmacyDatabaseRepository:
    """
    Legacy pharmacy database repository that simulates a slow database.
    This has a simulated latency of ~100ms per operation.
    
    DO NOT MODIFY THIS CLASS.
    """

    def __init__(self):
        # In-memory storage for simulation purposes
        self._appointments: Dict[str, Appointment] = {}
        self._booked_slots: Dict[str, str] = {}  # {pharmacy_id:slot_time -> appointment_id}
        self._lock = asyncio.Lock()
        
        # Pharmacy configurations
        self._pharmacies = {
            "pharma_downtown": {
                "name": "Downtown Pharmacy",
                "start_hour": 9,
                "end_hour": 17,
                "slot_duration": 30,
            },
            "pharma_mall": {
                "name": "Mall Pharmacy", 
                "start_hour": 10,
                "end_hour": 20,
                "slot_duration": 30,
            },
            "pharma_clinic": {
                "name": "Clinic Pharmacy",
                "start_hour": 8,
                "end_hour": 16,
                "slot_duration": 30,
            },
        }

    def _generate_slots_for_date(self, pharmacy_id: str, date: str) -> List[TimeSlot]:
        """Generate time slots for a pharmacy on a given date."""
        if pharmacy_id not in self._pharmacies:
            return []
        
        config = self._pharmacies[pharmacy_id]
        date_obj = datetime.strptime(date, "%Y-%m-%d")
        slots = []
        
        current_time = date_obj.replace(
            hour=config["start_hour"], 
            minute=0, 
            second=0, 
            microsecond=0
        )
        end_time = date_obj.replace(
            hour=config["end_hour"],
            minute=0,
            second=0,
            microsecond=0
        )
        
        while current_time < end_time:
            slot_key = f"{pharmacy_id}:{current_time.isoformat()}"
            appointment_id = self._booked_slots.get(slot_key)
            
            slot = TimeSlot(
                pharmacy_id=pharmacy_id,
                slot_time=current_time,
                status=SlotStatus.BOOKED if appointment_id else SlotStatus.AVAILABLE,
                duration_minutes=config["slot_duration"],
                appointment_id=appointment_id,
            )
            slots.append(slot)
            current_time += timedelta(minutes=config["slot_duration"])
        
        return slots

    async def get_slots(self, pharmacy_id: str, date: str) -> List[TimeSlot]:
        """
        Gets all time slots for a pharmacy on a specific date.
        Simulated latency: ~100ms
        
        Args:
            pharmacy_id: The pharmacy identifier
            date: Date string in YYYY-MM-DD format
            
        Returns:
            List of TimeSlot objects for the day
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            return self._generate_slots_for_date(pharmacy_id, date)

    async def get_slot(self, pharmacy_id: str, slot_time: datetime) -> Optional[TimeSlot]:
        """
        Gets a specific time slot.
        Simulated latency: ~100ms
        
        Args:
            pharmacy_id: The pharmacy identifier
            slot_time: The datetime of the slot
            
        Returns:
            TimeSlot if found, None otherwise
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            if pharmacy_id not in self._pharmacies:
                return None
            
            slot_key = f"{pharmacy_id}:{slot_time.isoformat()}"
            appointment_id = self._booked_slots.get(slot_key)
            
            config = self._pharmacies[pharmacy_id]
            return TimeSlot(
                pharmacy_id=pharmacy_id,
                slot_time=slot_time,
                status=SlotStatus.BOOKED if appointment_id else SlotStatus.AVAILABLE,
                duration_minutes=config["slot_duration"],
                appointment_id=appointment_id,
            )

    async def create_appointment(self, appointment: Appointment) -> bool:
        """
        Creates an appointment and marks the slot as booked.
        Simulated latency: ~100ms
        
        This method is atomic - if the slot is already booked, it returns False.
        
        Args:
            appointment: The appointment to create
            
        Returns:
            True if appointment created successfully, False if slot was already booked
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            slot_key = f"{appointment.pharmacy_id}:{appointment.slot_time.isoformat()}"
            
            # Check if slot is already booked
            if slot_key in self._booked_slots:
                return False
            
            # Book the slot
            self._booked_slots[slot_key] = appointment.id
            self._appointments[appointment.id] = appointment
            return True

    async def get_appointment(self, appointment_id: str) -> Optional[Appointment]:
        """
        Gets an appointment by ID.
        Simulated latency: ~100ms
        
        Args:
            appointment_id: The appointment identifier
            
        Returns:
            Appointment if found, None otherwise
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            return self._appointments.get(appointment_id)

    async def delete_appointment(self, appointment_id: str) -> bool:
        """
        Deletes an appointment and frees up the time slot.
        Simulated latency: ~100ms
        
        Args:
            appointment_id: The appointment identifier
            
        Returns:
            True if appointment was deleted, False if not found
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            appointment = self._appointments.get(appointment_id)
            if not appointment:
                return False
            
            # Free up the slot
            slot_key = f"{appointment.pharmacy_id}:{appointment.slot_time.isoformat()}"
            if slot_key in self._booked_slots:
                del self._booked_slots[slot_key]
            
            # Mark as cancelled (or delete)
            appointment.cancelled = True
            return True

    async def get_appointments_by_patient(self, patient_id: str) -> List[Appointment]:
        """
        Gets all appointments for a patient.
        Simulated latency: ~100ms
        
        Args:
            patient_id: The patient identifier
            
        Returns:
            List of appointments for the patient
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        async with self._lock:
            return [
                apt for apt in self._appointments.values()
                if apt.patient_id == patient_id and not apt.cancelled
            ]

    async def pharmacy_exists(self, pharmacy_id: str) -> bool:
        """
        Checks if a pharmacy exists.
        Simulated latency: ~100ms
        
        Args:
            pharmacy_id: The pharmacy identifier
            
        Returns:
            True if pharmacy exists, False otherwise
        """
        await asyncio.sleep(0.1)  # Simulate database latency
        
        return pharmacy_id in self._pharmacies
