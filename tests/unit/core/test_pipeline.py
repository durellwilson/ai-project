"""Tests for pipeline."""

from pathlib import Path

import pytest

from ai_project.core.models import PipelineConfig
from ai_project.core.pipeline import DataPipeline


class TestDataPipeline:
    """Test DataPipeline class."""

    @pytest.mark.unit
    def test_pipeline_initialization(self) -> None:
        """Test pipeline initialization."""
        config = PipelineConfig(name="test_pipeline")
        pipeline = DataPipeline(config)
        assert pipeline.config.name == "test_pipeline"

    @pytest.mark.unit
    def test_pipeline_execute_success(self, sample_csv: Path) -> None:
        """Test successful pipeline execution."""
        config = PipelineConfig(
            name="test",
            validate_data=True,
            clean_data=True,
            engineer_features=False,
        )
        pipeline = DataPipeline(config)
        result = pipeline.execute(sample_csv)

        assert result.success is True
        assert result.pipeline_name == "test"
        assert result.records_processed == 5
        assert result.duration_seconds > 0

    @pytest.mark.unit
    def test_pipeline_with_feature_engineering(self, sample_csv: Path) -> None:
        """Test pipeline with feature engineering."""
        config = PipelineConfig(
            name="test_features",
            validate_data=True,
            clean_data=True,
            engineer_features=True,
            scaling_method="standard",
        )
        pipeline = DataPipeline(config)
        result = pipeline.execute(sample_csv)
        assert result.success is True
