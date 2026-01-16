"""Data validation module."""

from typing import Any

import pandas as pd
from pydantic import BaseModel, ValidationError, field_validator


class DataRecord(BaseModel):
    """Schema for individual data records."""

    id: int
    value: float
    label: str

    @field_validator("value")
    @classmethod
    def value_must_be_positive(cls, v: float) -> float:
        """Ensure value is positive."""
        if v < 0:
            raise ValueError("value must be non-negative")
        return v

    @field_validator("label")
    @classmethod
    def label_not_empty(cls, v: str) -> str:
        """Ensure label is not empty."""
        if not v.strip():
            raise ValueError("label cannot be empty")
        return v.strip()


class DataValidator:
    """Validates data against schema."""

    @staticmethod
    def validate_record(data: dict[str, Any]) -> DataRecord:
        """Validate a single record."""
        return DataRecord(**data)

    @staticmethod
    def validate_dataframe(df: pd.DataFrame) -> list[DataRecord]:
        """Validate all records in a DataFrame."""
        records = []
        errors = []

        for idx, row in df.iterrows():
            try:
                record = DataRecord(**row.to_dict())
                records.append(record)
            except ValidationError as e:
                errors.append({"row": idx, "error": str(e)})

        if errors:
            raise ValueError(f"Validation failed for {len(errors)} records: {errors}")

        return records
