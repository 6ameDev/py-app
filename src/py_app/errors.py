from fastapi import Request
from fastapi.responses import JSONResponse


class CustomError(Exception):
    def __init__(self, message: str):
        self.message = message


async def custom_error_handler(request: Request, err: CustomError):
    return JSONResponse(
        status_code=400,
        content={"error": err.message, "path": str(request.url)},
    )
