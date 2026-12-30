"""Our own errors. All of them inherit from SIMSError, so one 'except SIMSError' catches all."""


class SIMSError(Exception):
    pass


class ValidationError(SIMSError):
    """Wrong input (bad name, bad score, bad date ...)."""
    """ wrong data like score 0-100, wrong name, wrong date"""


class NotFoundError(SIMSError):
    """Student, courrse, teacher or department does not exist."""
    """ error what you search something that not exist"""


class DuplicateError(SIMSError):
    """ID already exists."""
    """They check only id"""


class EnrollmentError(SIMSError):
    """Course is full, or student is already in / not in the course."""
    """The problem of ចុះឈ្មោះចូលរៀន"""


class FileError(SIMSError):
    """Cannot read (file doesn't exist) or write (you dont have permission to save it) the data file."""

