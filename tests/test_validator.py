"""Tests for validator module."""

import pytest
from pydantic import ValidationError

from pipeline.validator import DataRecord, DataValidator


class TestDataRecord:
    """Test DataRecord model."""

    def test_valid_record(self) -> None:
        """Test creating valid record."""
        record = DataRecord(id=1, value=10.5, label="test")
        assert record.id == 1
        assert record.value == 10.5
        assert record.label == "test"

    def test_negative_value_fails(self) -> None:
        """Test that negative values are rejected."""
        with pytest.raises(ValidationError):
            DataRecord(id=1, value=-5.0, label="test")

    def test_empty_label_fails(self) -> None:
        """Test that empty labels are rejected."""
        with pytest.raises(ValidationError):
            DataRecord(id=1, value=10.0, label="")

    def test_whitespace_label_stripped(self) -> None:
        """Test that labels are stripped of whitespace."""
        record = DataRecord(id=1, value=10.0, label="  test  ")
        assert record.label == "test"


class TestDataValidator:
    """Test DataValidator class."""

    def test_validate_valid_record(self) -> None:
        """Test validating a valid record."""
        data = {"id": 1, "value": 10.5, "label": "test"}
        record = DataValidator.validate_record(data)
        assert record.id == 1

    def test_validate_invalid_record(self) -> None:
        """Test validating an invalid record."""
        data = {"id": 1, "value": -5.0, "label": "test"}
        with pytest.raises(ValidationError):
            DataValidator.validate_record(data)
