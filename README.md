# Technical Assessment: Senior Backend Developer (Python/FastAPI)

**Project:** Appointment Scheduling with Conflict Detection  
**Company:** MedMe Health  
**Role:** Senior Backend Developer  
**Tech Stack:** Python 3.12, FastAPI, pytest  
**Focus:** Concurrency, Conflict Detection, Caching, Time Slot Management

---

## Getting Started

Clone this repository:
```bash
git clone [REPO_URL]
cd medme-backend-assessment
```

See `SETUP.md` for detailed setup instructions.

---

## 1. Scenario & Context

You are a Senior Backend Engineer at MedMe Health. We build software that powers pharmacy services across Canada, enabling patients to book appointments for consultations, vaccinations, and health assessments.

**The Problem:** Our pharmacy partners are experiencing double-bookings. When multiple patients try to book the same time slot simultaneously, sometimes two or more get confirmed for the same slot. This creates chaos at the pharmacy counter and damages patient trust.

We currently rely on a legacy pharmacy database system that stores all appointment data. It's reliable but slow (~100ms latency per operation). We need a high-performance booking layer that guarantees **exactly one patient per time slot**.

**The "Ask" from the VP of Engineering:**
> "Build a robust appointment booking system that prevents double-bookings even under high concurrency. If 10 patients try to book the same 2:00 PM slot simultaneously, exactly one must succeed and the other 9 must receive 'slot unavailable'. Available slots must be retrievable in under 20ms for a responsive patient experience."

---

## 2. Technical Requirements

### A. The Booking Service (Conflict Detection)
Create a `BookingService` class that handles appointment reservations.
- Check if a time slot is available
- Reserve the slot atomically (prevent double-booking)
- Return appropriate success/failure status

### B. The Concurrency Challenge (Race Conditions)
**Scenario:** A popular vaccination slot at 2:00 PM opens up. 10 patients simultaneously hit "Book Now".

**Requirement:** Exactly ONE booking must succeed. The other 9 must fail with "slot unavailable".

**Constraint:** You cannot rely solely on the database for this check due to 100ms latency. You must implement a strategy to handle concurrent bookings efficiently (e.g., locking, atomic operations, or optimistic concurrency with conflict detection).

### C. Performance (The 20ms Limit)
The provided `PharmacyDatabaseRepository` has a simulated latency of 100ms. You must implement caching to ensure:
- Available slot queries respond in < 20ms (after cache warm-up)
- Slot availability is eventually consistent with the database

### D. API Endpoints
Implement the following REST endpoints:

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/slots/{pharmacy_id}/{date}` | Get available slots for a pharmacy on a date |
| POST | `/api/appointments` | Book an appointment |
| GET | `/api/appointments/{appointment_id}` | Get appointment details |
| DELETE | `/api/appointments/{appointment_id}` | Cancel an appointment |

### E. Testing (Critical)
You must implement comprehensive tests:
- **Test 1:** `test_booking_returns_unavailable_when_slot_taken`
- **Test 2:** `test_concurrent_bookings_only_one_succeeds` (10 concurrent bookings for same slot = 1 success, 9 failures)
- **Test 3:** `test_get_available_slots_uses_cache` (verify < 20ms response)

---

## 3. Project Structure

```
medme-backend-assessment/
├── src/
│   ├── __init__.py
│   ├── main.py                          # FastAPI app entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── appointment.py               # Pydantic models (provided)
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py                    # TODO: Implement API routes
│   ├── services/
│   │   ├── __init__.py
│   │   └── booking_service.py           # TODO: Implement
│   └── repositories/
│       ├── __init__.py
│       └── pharmacy_database.py         # PROVIDED - DO NOT MODIFY
├── tests/
│   ├── __init__.py
│   ├── test_booking_service.py          # TODO: Implement tests
│   └── test_booking_api.py              # TODO: Implement tests
├── conftest.py
├── requirements.txt
├── pyproject.toml
├── README.md
└── SETUP.md
```

---

## 4. What You Need to Implement

### BookingService (`src/services/booking_service.py`)
**Status:** Currently raises `NotImplementedError`

**Task:** Implement the booking service with conflict detection

**Methods to implement:**
- `book_appointment(pharmacy_id, slot_time, patient_id, service_type) -> BookingResult`
- `get_available_slots(pharmacy_id, date) -> List[TimeSlot]`
- `cancel_appointment(appointment_id) -> bool`
- `get_appointment(appointment_id) -> Optional[Appointment]`

**Requirements:**
- Implement caching to avoid 100ms database calls for slot queries
- Add concurrency control (locking/atomic operations) for bookings
- Ensure < 20ms latency for available slot queries
- Return `BookingResult.SLOT_UNAVAILABLE` if slot is already booked

### API Routes (`src/api/routes.py`)
**Status:** Needs implementation

**Task:** Implement REST endpoints

**Requirements:**
- GET `/api/slots/{pharmacy_id}/{date}` - Return available time slots
- POST `/api/appointments` - Create booking, return 409 Conflict if slot taken
- GET `/api/appointments/{appointment_id}` - Return appointment details
- DELETE `/api/appointments/{appointment_id}` - Cancel appointment

### Tests (`tests/`)
**Status:** Test files provided with stubs

**Task:** Implement all test methods

**Requirements:**
- `test_booking_returns_unavailable_when_slot_taken`
- `test_concurrent_bookings_only_one_succeeds`
- `test_get_available_slots_uses_cache`
- API integration tests

---

## 5. Provided Code (DO NOT MODIFY)

### `PharmacyDatabaseRepository` (`src/repositories/pharmacy_database.py`)
```python
# This simulates your slow legacy pharmacy system
# DO NOT MODIFY THIS FILE

class PharmacyDatabaseRepository:
    async def get_slots(self, pharmacy_id: str, date: str) -> List[TimeSlot]:
        """Gets all time slots for a pharmacy on a date. 100ms latency."""
        
    async def get_appointment(self, appointment_id: str) -> Optional[Appointment]:
        """Gets an appointment by ID. 100ms latency."""
        
    async def create_appointment(self, appointment: Appointment) -> bool:
        """Creates an appointment. Returns False if slot already booked. 100ms latency."""
        
    async def delete_appointment(self, appointment_id: str) -> bool:
        """Deletes an appointment. 100ms latency."""
```

### Pre-seeded Data
**Pharmacies:**
- `pharma_downtown` - Downtown Pharmacy (slots: 9 AM - 5 PM, every 30 min)
- `pharma_mall` - Mall Pharmacy (slots: 10 AM - 8 PM, every 30 min)
- `pharma_clinic` - Clinic Pharmacy (slots: 8 AM - 4 PM, every 30 min)

**Service Types:**
- `vaccination` - Vaccination appointment (15 min)
- `consultation` - Pharmacist consultation (30 min)  
- `medication_review` - Medication review (45 min)

---

## 6. Success Criteria

Your implementation is complete when:
- [ ] All tests implemented and passing (`pytest`)
- [ ] `BookingService` fully implemented with conflict detection
- [ ] API endpoints working correctly
- [ ] Concurrent booking test passes: 10 requests for same slot = 1 success, 9 failures
- [ ] Available slots query responds in < 20ms (caching)
- [ ] Cancelled appointments free up the slot for rebooking

---

## 7. Testing

### Run Tests
```bash
pytest -v
```

### Test the API
```bash
# Start the API
uvicorn src.main:app --reload

# Get available slots
curl http://localhost:8000/api/slots/pharma_downtown/2024-03-15

# Book an appointment
curl -X POST http://localhost:8000/api/appointments \
  -H "Content-Type: application/json" \
  -d '{
    "pharmacy_id": "pharma_downtown",
    "slot_time": "2024-03-15T14:00:00",
    "patient_id": "patient_123",
    "service_type": "vaccination"
  }'

# Try to book the same slot (should return 409 Conflict)
curl -X POST http://localhost:8000/api/appointments \
  -H "Content-Type: application/json" \
  -d '{
    "pharmacy_id": "pharma_downtown", 
    "slot_time": "2024-03-15T14:00:00",
    "patient_id": "patient_456",
    "service_type": "vaccination"
  }'
```

---

## 8. Evaluation Criteria

We're looking for:
1. **Correctness** - Does the concurrency test pass? No double-bookings?
2. **Performance** - Are slot queries under 20ms after cache warm-up?
3. **Code Quality** - Clean, readable, well-organized code
4. **Testing** - Comprehensive tests that verify requirements
5. **Architecture** - Sensible separation of concerns, proper use of async/await

---

## 9. Bonus Points

These are not required but will strengthen your submission:
- Implement slot expiry (hold slot for 5 minutes during checkout)
- Add appointment reminders endpoint
- Implement waitlist when slots are full
- Add metrics/logging for monitoring

---

## Questions?

If anything is unclear, make reasonable assumptions and document them. We're more interested in your problem-solving approach than perfect requirements interpretation.

Good luck! 🚀
