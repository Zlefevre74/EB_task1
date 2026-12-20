from exceptions.base import AppError

class ServiceUnavailable(AppError):
    status_code: int = 503