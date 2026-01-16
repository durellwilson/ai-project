"""Data validation processor."""

from typing import Any

import pandas as pd
from pydantic import ValidationError

from ai_project.exceptions import ValidationError as ValidationErrorCustom
from ai_project.logger import get_logger
from ai_project.models import DataRecord

logger = get_logger(__name__)


class DataValidator:
    """Validate data against schema."""

    @staticmethod
    def validate_record(data: dict[str, Any]) -> DataRecord:
        """Validate single record.

        Args:
            data: Record data.

        Returns:
            Validated DataRecord.

        Raises:
            ValidationErrorCustom: If validation fails.
        """
        try:
            return DataRecord(**data)
        except ValidationError as e:
            logger.error("Record validation failed", error=str(e))
            raise ValidationErrorCustom(f"Invalid record: {e}") from e

    @staticmethod
    def validate_dataframe(df: pd.DataFrame) -> tuple[list[DataRecord], list[dict[str, Any]]]:
        """Validate all records in DataFrame.

        Args:
            df: DataFrame to validate.

        Returns:
            Tuple of (valid_records, error_records).

        Raises:
            ValidationErrorCustom: If all records fail validation.
        """
        valid_records: list[DataRecord] = []
        error_records: list[dict[str, Any]] = []

        for idx, row in df.iterrows():
            try:
                record = DataRecord(**row.to_dict())
                valid_records.append(record)
            except ValidationError as e:
                error_records.append({"row": idx, "error": str(e)})

        logger.info(
            "Validation complete",
            valid=len(valid_records),
            invalid=len(error_records),
        )

        if not valid_records:
            raise ValidationErrorCustom(f"All {len(error_records)} records failed validation")

        return valid_records, error_records

    @staticmethod
    def validate_schema(df: pd.DataFrame, required_columns: list[str]) -> bool:
        """Validate DataFrame schema.

        Args:
            df: DataFrame to validate.
            required_columns: Required column names.

        Returns:
            True if schema is valid.

        Raises:
            ValidationErrorCustom: If schema is invalid.
        """
        missing = set(required_columns) - set(df.columns)
        if missing:
            raise ValidationErrorCustom(f"Missing columns: {missing}")
        return True
