# student_analytics/utils/errors.py

class AnalyticsError(Exception):
    """Base class for all analytics-related errors."""
    pass


class DataLoadError(AnalyticsError):
    """Raised when data loading fails."""
    pass


class ValidationError(ValueError, AnalyticsError):
    """Raised when validation fails."""
    pass
