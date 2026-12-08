from exceptions.base import AppError

class AlreadyExistsError(AppError):
    status_code: int = 409