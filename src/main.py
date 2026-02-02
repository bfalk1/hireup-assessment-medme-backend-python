"""
MedMe Health Appointment Scheduling API

Main entry point for the FastAPI application.
"""

from fastapi import FastAPI

from src.repositories.pharmacy_database import PharmacyDatabaseRepository
from src.services.booking_service import BookingService
from src.api.routes import router, set_booking_service

app = FastAPI(
    title="MedMe Appointment Scheduling API",
    description="Technical Assessment: Appointment Scheduling with Conflict Detection",
    version="1.0.0",
)

# Initialize repository (singleton - simulates persistent database)
repository = PharmacyDatabaseRepository()

# Initialize booking service
# TODO: Uncomment once BookingService is implemented
# booking_service = BookingService(repository)
# set_booking_service(booking_service)

# Register API routes
app.include_router(router)


@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "medme-appointment-scheduling",
        "version": "1.0.0",
    }


@app.get("/health")
async def health_check():
    """Detailed health check."""
    return {
        "status": "healthy",
        "database": "connected",
        "cache": "active",
    }


# Startup event to warm cache for common pharmacies
@app.on_event("startup")
async def startup_event():
    """
    Application startup tasks.
    
    TODO: Optionally warm the cache for today's date for all pharmacies.
    This improves response time for the first requests of the day.
    """
    # Example (uncomment when service is ready):
    # from datetime import date
    # today = date.today().isoformat()
    # for pharmacy_id in ["pharma_downtown", "pharma_mall", "pharma_clinic"]:
    #     await booking_service.warm_cache(pharmacy_id, today)
    pass
