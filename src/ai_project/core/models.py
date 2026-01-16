"""Core pipeline models."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class PipelineConfig(BaseModel):
    """Pipeline configuration.

    Attributes:
        name: Pipeline name.
        validate_data: Whether to validate data.
        clean_data: Whether to clean data.
        engineer_features: Whether to engineer features.
        scaling_method: Feature scaling method.
    """

    name: str = "default"
    validate_data: bool = True
    clean_data: bool = True
    engineer_features: bool = False
    scaling_method: str = "standard"


class PipelineResult(BaseModel):
    """Pipeline execution result.

    Attributes:
        success: Whether pipeline succeeded.
        pipeline_name: Name of executed pipeline.
        records_processed: Number of records processed.
        records_failed: Number of failed records.
        duration_seconds: Execution duration.
        errors: List of errors.
        metadata: Additional metadata.
        timestamp: Execution timestamp.
    """

    success: bool
    pipeline_name: str
    records_processed: int
    records_failed: int
    duration_seconds: float
    errors: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=datetime.now)
