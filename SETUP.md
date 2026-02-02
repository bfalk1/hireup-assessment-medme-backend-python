# Setup Instructions

## Prerequisites

- Python 3.12 or higher
- pip or poetry for package management

## Quick Start

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Tests

```bash
# Run all tests
pytest -v

# Run with coverage
pytest --cov=src -v

# Run specific test file
pytest tests/test_booking_service.py -v
```

### 4. Run the API

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`

### 5. Test the API

```bash
# Health check
curl http://localhost:8000/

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

# Get appointment details
curl http://localhost:8000/api/appointments/{appointment_id}

# Cancel appointment
curl -X DELETE http://localhost:8000/api/appointments/{appointment_id}
```

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Structure

```
medme-backend-assessment/
├── src/
│   ├── __init__.py
│   ├── main.py                          # FastAPI entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── appointment.py               # Data models (provided)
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
├── README.md
└── SETUP.md
```

## Troubleshooting

### Import Errors

Make sure you're running from the project root directory:
```bash
cd medme-backend-assessment
pytest -v
```

### Async Test Issues

Ensure pytest-asyncio is installed and tests are marked properly:
```python
@pytest.mark.asyncio
async def test_something():
    ...
```

### Port Already in Use

If port 8000 is busy, use a different port:
```bash
uvicorn src.main:app --reload --port 8001
```

## Tips

1. **Start with the service** - Implement `BookingService` first, then the API routes
2. **Use asyncio.Lock** - Python's asyncio.Lock can help with per-slot concurrency control
3. **Think about cache keys** - Use `{pharmacy_id}:{date}` as cache keys for slot data
4. **Atomic slot reservation** - The key challenge is ensuring only one booking succeeds per slot
5. **Fire-and-forget for DB writes** - Use `asyncio.create_task()` for background database persistence
6. **Consider slot-level locks** - A lock per time slot is more granular than a global lock

## Implementation Hints

### Caching Strategy
```python
# Consider a structure like:
_slot_cache: Dict[str, Dict[str, TimeSlot]] = {}  # {pharmacy:date -> {slot_time -> slot}}
_cache_locks: Dict[str, asyncio.Lock] = {}  # Per-slot locks for bookings
```

### Conflict Detection
```python
# When booking, you need to:
# 1. Acquire lock for the specific slot
# 2. Check if slot is still available in cache
# 3. Mark slot as booked in cache
# 4. Persist to database (can be async)
# 5. Release lock
```

### Testing Concurrency
```python
# Use asyncio.gather to simulate concurrent requests:
results = await asyncio.gather(*[
    service.book_appointment(pharmacy_id, slot_time, f"patient_{i}", "vaccination")
    for i in range(10)
])
```
