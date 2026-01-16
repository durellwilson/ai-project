"""Pydantic data models for validation."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field, field_validator


class DataRecord(BaseModel):
    """Single data record.

    Attributes:
        id: Unique identifier.
        value: Numeric value.
        label: String label.
        timestamp: Record timestamp.
    """

    id: int
    value: float
    label: str
    timestamp: datetime = Field(default_factory=datetime.now)

    @field_validator("value")
    @classmethod
    def value_must_be_positive(cls, v: float) -> float:
        """Validate value is non-negative."""
        if v < 0:
            raise ValueError("value must be non-negative")
        return v

    @field_validator("label")
    @classmethod
    def label_not_empty(cls, v: str) -> str:
        """Validate label is not empty."""
        if not v.strip():
            raise ValueError("label cannot be empty")
        return v.strip()


class ProcessingResult(BaseModel):
    """Result of data processing.

    Attributes:
        success: Whether processing succeeded.
        records_processed: Number of records processed.
        records_failed: Number of records that failed.
        errors: List of error messages.
        metadata: Additional metadata.
    """

    success: bool
    records_processed: int
    records_failed: int
    errors: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
