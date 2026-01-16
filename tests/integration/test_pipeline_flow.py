"""Integration tests for pipeline flow."""

from pathlib import Path

import pandas as pd
import pytest

from ai_project.core.models import PipelineConfig
from ai_project.core.pipeline import DataPipeline
from ai_project.processors.loader import DataLoader


class TestPipelineFlow:
    """Test complete pipeline flow."""

    @pytest.mark.integration
    def test_end_to_end_pipeline(self, temp_dir: Path) -> None:
        """Test complete pipeline from load to save."""
        # Create test data
        input_df = pd.DataFrame({
            "id": [1, 2, 3, 4, 5],
            "value": [10.0, 20.0, 30.0, 40.0, 50.0],
            "label": ["a", "b", "c", "d", "e"],
        })
        input_file = temp_dir / "input.csv"
        input_df.to_csv(input_file, index=False)

        # Execute pipeline
        config = PipelineConfig(
            name="integration_test",
            validate_data=True,
            clean_data=True,
            engineer_features=True,
        )
        pipeline = DataPipeline(config)
        result = pipeline.execute(input_file)

        # Verify result
        assert result.success is True
        assert result.records_processed == 5
        assert result.records_failed == 0

    @pytest.mark.integration
    def test_pipeline_with_dirty_data(self, temp_dir: Path) -> None:
        """Test pipeline with dirty data."""
        # Create dirty data
        dirty_df = pd.DataFrame({
            "id": [1, 2, 2, None, 5],
            "value": [10.0, 20.0, 20.0, 40.0, None],
            "label": ["a", "b", "b", "d", "e"],
        })
        input_file = temp_dir / "dirty.csv"
        dirty_df.to_csv(input_file, index=False)

        # Execute pipeline
        config = PipelineConfig(
            name="dirty_data_test",
            validate_data=False,
            clean_data=True,
            engineer_features=False,
        )
        pipeline = DataPipeline(config)
        result = pipeline.execute(input_file)

        # Should handle dirty data gracefully
        assert result.success is True
