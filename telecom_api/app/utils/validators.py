import re

from app.exceptions.custom_exceptions import BadRequestException


def validate_mobile(number: str):
    if not re.fullmatch(r"^[6-9]\d{9}$", number):
        raise BadRequestException("Invalid mobile number")
