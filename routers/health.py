from fastapi import APIRouter, Depends
from starlette import status
from starlette.responses import JSONResponse

from dependencies import get_booking_service, get_current_user
from logs.logger import logger
from services.booking_service import BookingService

router = APIRouter(
    tags=["health"]
)

@router.get('/health', status_code=status.HTTP_200_OK)
async def get_bookings():
    logger.info(f'health checked by alb')
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"status": "healthy"}
    )