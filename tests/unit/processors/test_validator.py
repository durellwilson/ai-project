"""Tests for data validator."""

import pytest
from pydantic import ValidationError

from ai_project.exceptions import ValidationError as ValidationErrorCustom
from ai_project.models import DataRecord
from ai_project.processors.validator import DataValidator


class TestDataRecord:
    """Test DataRecord model."""

    @pytest.mark.unit
    def test_valid_record(self) -> None:
        """Test creating valid record."""
        record = DataRecord(id=1, value=10.5, label="test")
        assert record.id == 1
        assert record.value == 10.5
        assert record.label == "test"

    @pytest.mark.unit
    def test_negative_value_fails(self) -> None:
        """Test that negative values are rejected."""
        with pytest.raises(ValidationError):
            DataRecord(id=1, value=-5.0, label="test")

    @pytest.mark.unit
    def test_empty_label_fails(self) -> None:
        """Test that empty labels are rejected."""
        with pytest.raises(ValidationError):
            DataRecord(id=1, value=10.0, label="")


class TestDataValidator:
    """Test DataValidator class."""

    @pytest.mark.unit
    def test_validate_record_success(self) -> None:
        """Test validating valid record."""
        data = {"id": 1, "value": 10.5, "label": "test"}
        record = DataValidator.validate_record(data)
        assert record.id == 1

    @pytest.mark.unit
    def test_validate_record_failure(self) -> None:
        """Test validating invalid record."""
        data = {"id": 1, "value": -5.0, "label": "test"}
        with pytest.raises(ValidationErrorCustom):
            DataValidator.validate_record(data)

    @pytest.mark.unit
    def test_validate_dataframe_all_valid(self, sample_dataframe: pd.DataFrame) -> None:
        """Test validating DataFrame with all valid records."""
        import pandas as pd

        valid, errors = DataValidator.validate_dataframe(sample_dataframe)
        assert len(valid) == 5
        assert len(errors) == 0

    @pytest.mark.unit
    def test_validate_schema_success(self, sample_dataframe: pd.DataFrame) -> None:
        """Test schema validation success."""
        import pandas as pd

        result = DataValidator.validate_schema(sample_dataframe, ["id", "value", "label"])
        assert result is True

    @pytest.mark.unit
    def test_validate_schema_missing_columns(self, sample_dataframe: pd.DataFrame) -> None:
        """Test schema validation with missing columns."""
        import pandas as pd

        with pytest.raises(ValidationErrorCustom, match="Missing columns"):
            DataValidator.validate_schema(sample_dataframe, ["id", "missing_col"])
