"""Tests for feature engineering."""

import pandas as pd
import pytest

from ai_project.exceptions import ProcessingError
from ai_project.processors.feature_eng import FeatureEngineer


class TestFeatureEngineer:
    """Test FeatureEngineer class."""

    @pytest.mark.unit
    def test_scale_features_standard(self, sample_dataframe: pd.DataFrame) -> None:
        """Test standard scaling."""
        scaled = FeatureEngineer.scale_features(sample_dataframe, ["value"], method="standard")
        assert abs(scaled["value"].mean()) < 1e-10
        assert abs(scaled["value"].std() - 1.0) < 1e-10

    @pytest.mark.unit
    def test_scale_features_invalid_method(self, sample_dataframe: pd.DataFrame) -> None:
        """Test scaling with invalid method."""
        with pytest.raises(ProcessingError):
            FeatureEngineer.scale_features(sample_dataframe, ["value"], method="invalid")

    @pytest.mark.unit
    def test_select_features(self, sample_dataframe: pd.DataFrame) -> None:
        """Test feature selection."""
        df_selected, selected_cols = FeatureEngineer.select_features(
            sample_dataframe, threshold=0.0
        )
        assert len(selected_cols) > 0
        assert all(col in df_selected.columns for col in selected_cols)

    @pytest.mark.unit
    def test_create_interaction_features(self, sample_dataframe: pd.DataFrame) -> None:
        """Test interaction feature creation."""
        df_with_interaction = FeatureEngineer.create_interaction_features(
            sample_dataframe, "id", "value", name="id_x_value"
        )
        assert "id_x_value" in df_with_interaction.columns
        assert df_with_interaction["id_x_value"].iloc[0] == 1 * 10.0
