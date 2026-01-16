"""Tests for cleaner module."""

import pandas as pd
import pytest

from pipeline.cleaner import DataCleaner


class TestDataCleaner:
    """Test DataCleaner class."""

    @pytest.fixture
    def sample_df(self) -> pd.DataFrame:
        """Create sample DataFrame."""
        return pd.DataFrame({
            "id": [1, 2, 3, 4],
            "value": [10.0, 20.0, 30.0, 40.0],
            "label": ["a", "b", "c", "d"],
        })

    def test_remove_duplicates(self, sample_df: pd.DataFrame) -> None:
        """Test removing duplicates."""
        df_with_dupes = pd.concat([sample_df, sample_df.iloc[[0]]], ignore_index=True)
        assert len(df_with_dupes) == 5
        cleaned = DataCleaner.remove_duplicates(df_with_dupes)
        assert len(cleaned) == 4

    def test_remove_nulls(self, sample_df: pd.DataFrame) -> None:
        """Test removing null values."""
        df_with_nulls = sample_df.copy()
        df_with_nulls.loc[0, "value"] = None
        assert len(df_with_nulls) == 4
        cleaned = DataCleaner.remove_nulls(df_with_nulls)
        assert len(cleaned) == 3

    def test_normalize_numeric(self, sample_df: pd.DataFrame) -> None:
        """Test numeric normalization."""
        normalized = DataCleaner.normalize_numeric(sample_df, "value")
        assert normalized["value"].min() == 0.0
        assert normalized["value"].max() == 1.0

    def test_clean_pipeline(self, sample_df: pd.DataFrame) -> None:
        """Test full cleaning pipeline."""
        df_dirty = pd.concat([sample_df, sample_df.iloc[[0]]], ignore_index=True)
        df_dirty.loc[1, "value"] = None
        cleaned = DataCleaner.clean(df_dirty)
        assert len(cleaned) == 3
