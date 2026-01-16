"""Tests for data cleaner."""

import pandas as pd
import pytest

from ai_project.processors.cleaner import DataCleaner


class TestDataCleaner:
    """Test DataCleaner class."""

    @pytest.mark.unit
    def test_remove_duplicates(self, sample_dataframe_with_duplicates: pd.DataFrame) -> None:
        """Test removing duplicates."""
        assert len(sample_dataframe_with_duplicates) == 5
        cleaned = DataCleaner.remove_duplicates(sample_dataframe_with_duplicates)
        assert len(cleaned) == 3

    @pytest.mark.unit
    def test_remove_nulls(self, sample_dataframe_with_nulls: pd.DataFrame) -> None:
        """Test removing null values."""
        assert len(sample_dataframe_with_nulls) == 5
        cleaned = DataCleaner.remove_nulls(sample_dataframe_with_nulls)
        assert len(cleaned) == 2

    @pytest.mark.unit
    def test_normalize_numeric_minmax(self, sample_dataframe: pd.DataFrame) -> None:
        """Test minmax normalization."""
        normalized = DataCleaner.normalize_numeric(sample_dataframe, "value", method="minmax")
        assert normalized["value"].min() == 0.0
        assert normalized["value"].max() == 1.0

    @pytest.mark.unit
    def test_normalize_numeric_zscore(self, sample_dataframe: pd.DataFrame) -> None:
        """Test zscore normalization."""
        normalized = DataCleaner.normalize_numeric(sample_dataframe, "value", method="zscore")
        assert abs(normalized["value"].mean()) < 1e-10
        assert abs(normalized["value"].std() - 1.0) < 1e-10

    @pytest.mark.unit
    def test_clean_pipeline(self, sample_dataframe_with_nulls: pd.DataFrame) -> None:
        """Test full cleaning pipeline."""
        cleaned = DataCleaner.clean(sample_dataframe_with_nulls)
        assert len(cleaned) == 2
        assert cleaned.isnull().sum().sum() == 0
