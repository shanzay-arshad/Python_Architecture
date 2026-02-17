class AppException(Exception):
    """Base application exception"""
    pass


class InvalidInputError(AppException):
    """Raised when input is invalid"""
    pass
