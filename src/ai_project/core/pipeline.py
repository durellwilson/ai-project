"""Main data pipeline orchestrator."""

import time
from pathlib import Path

import pandas as pd

from ai_project.core.models import PipelineConfig, PipelineResult
from ai_project.exceptions import PipelineError
from ai_project.logger import get_logger
from ai_project.processors.cleaner import DataCleaner
from ai_project.processors.feature_eng import FeatureEngineer
from ai_project.processors.loader import DataLoader
from ai_project.processors.validator import DataValidator

logger = get_logger(__name__)


class DataPipeline:
    """Orchestrates data processing pipeline."""

    def __init__(self, config: PipelineConfig | None = None) -> None:
        """Initialize pipeline.

        Args:
            config: Pipeline configuration.
        """
        self.config = config or PipelineConfig()
        self.loader = DataLoader()
        self.validator = DataValidator()
        self.cleaner = DataCleaner()
        self.engineer = FeatureEngineer()

    def execute(self, input_file: Path | str) -> PipelineResult:
        """Execute pipeline on input file.

        Args:
            input_file: Path to input data file.

        Returns:
            Pipeline execution result.
        """
        start_time = time.time()
        errors: list[str] = []
        records_processed = 0
        records_failed = 0

        try:
            logger.info("Pipeline starting", config=self.config.model_dump())

            # Load data
            df = self.loader.load_csv(input_file)
            records_processed = len(df)

            # Validate
            if self.config.validate_data:
                try:
                    valid_records, error_records = self.validator.validate_dataframe(df)
                    records_failed = len(error_records)
                    if error_records:
                        errors.append(f"{records_failed} records failed validation")
                except Exception as e:
                    logger.warning("Validation failed", error=str(e))
                    errors.append(str(e))

            # Clean
            if self.config.clean_data:
                df = self.cleaner.clean(df)

            # Engineer features
            if self.config.engineer_features:
                numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
                if numeric_cols:
                    df = self.engineer.scale_features(df, numeric_cols, self.config.scaling_method)

            duration = time.time() - start_time

            logger.info(
                "Pipeline completed",
                success=True,
                duration=duration,
                records=len(df),
            )

            return PipelineResult(
                success=True,
                pipeline_name=self.config.name,
                records_processed=records_processed,
                records_failed=records_failed,
                duration_seconds=duration,
                errors=errors,
                metadata={"output_rows": len(df), "output_columns": len(df.columns)},
            )

        except Exception as e:
            duration = time.time() - start_time
            logger.error("Pipeline failed", error=str(e), duration=duration)
            raise PipelineError(f"Pipeline execution failed: {e}") from e
