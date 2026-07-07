# backend/middleware/logger.py

import logging
import time

from fastapi import Request

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("voice-agent")


async def log_requests(request: Request, call_next):

    start_time = time.time()

    logger.info(f"Request: {request.method} {request.url.path}")

    response = await call_next(request)

    process_time = round(time.time() - start_time, 3)

    logger.info(
        f"Completed {request.method} {request.url.path} "
        f"Status={response.status_code} "
        f"Time={process_time}s"
    )

    return response