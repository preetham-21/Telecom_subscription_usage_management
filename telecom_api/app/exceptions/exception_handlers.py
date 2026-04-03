from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.custom_exceptions import BadRequestException, NotFoundException


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(NotFoundException)
    async def not_found_handler(_: Request, exc: NotFoundException):
        return JSONResponse(status_code=404, content={"detail": exc.message})

    @app.exception_handler(BadRequestException)
    async def bad_request_handler(_: Request, exc: BadRequestException):
        return JSONResponse(status_code=400, content={"detail": exc.message})
