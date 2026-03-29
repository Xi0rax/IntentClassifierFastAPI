from fastapi import APIRouter

from app.utils.uptime_test import health_check

router = APIRouter()


@router.get("/uptime")
def health():
    return health_check()
