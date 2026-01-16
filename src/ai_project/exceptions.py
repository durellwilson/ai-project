"""Custom exception hierarchy."""


class AIProjectError(Exception):
    """Base exception for AI Project."""

    pass


class ConfigurationError(AIProjectError):
    """Raised when configuration is invalid."""

    pass


class DataLoadError(AIProjectError):
    """Raised when data loading fails."""

    pass


class ValidationError(AIProjectError):
    """Raised when data validation fails."""

    pass


class ProcessingError(AIProjectError):
    """Raised when data processing fails."""

    pass


class PipelineError(AIProjectError):
    """Raised when pipeline execution fails."""

    pass
