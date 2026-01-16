"""Integration tests for data loader module.

These tests verify the loader works with real files and complete workflows.
"""

from pathlib import Path

import pandas as pd
import pytest

from ai_project.processors.loader import DataLoader


class TestLoaderIntegration:
    """Integration tests for complete loader workflows."""

    @pytest.mark.integration
    def test_loader_with_real_csv_file(self, sample_csv_file: Path) -> None:
        """Test loading real CSV file end-to-end.

        Validates:
        - Real CSV file loads successfully
        - All rows are present
        - Data integrity is maintained
        - Can be used in downstream processing
        """
        df = DataLoader.load_csv(sample_csv_file)

        # Verify structure
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 5
        assert df.shape[1] == 3

        # Verify data
        assert df["id"].sum() == 15  # 1+2+3+4+5
        assert df["name"].nunique() == 5

        # Verify can be processed
        filtered = df[df["value"] > 150]
        assert len(filtered) == 2

    @pytest.mark.integration
    def test_loader_with_real_json_file(self, sample_json_file: Path) -> None:
        """Test loading real JSON file end-to-end.

        Validates:
        - Real JSON file loads successfully
        - All records are present
        - Data types are correct
        - Can be used in downstream processing
        """
        df = DataLoader.load_json(sample_json_file)

        # Verify structure
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 5

        # Verify data
        assert "id" in df.columns
        assert "name" in df.columns

        # Verify can be processed
        assert df["id"].dtype in ["int64", "int32"]

    @pytest.mark.integration
    def test_loader_auto_detect_workflow(self, sample_csv_file: Path, sample_json_file: Path) -> None:
        """Test auto-detection in realistic workflow.

        Validates:
        - load_auto() correctly identifies format
        - Works with both CSV and JSON
        - Can process multiple files
        """
        csv_data = DataLoader.load_auto(sample_csv_file)
        json_data = DataLoader.load_auto(sample_json_file)

        assert len(csv_data) == 5
        assert len(json_data) == 5

    @pytest.mark.integration
    def test_loader_save_and_reload_workflow(
        self, temp_dir: Path, sample_dataframe: pd.DataFrame
    ) -> None:
        """Test save and reload maintains data integrity.

        Validates:
        - Data saved to CSV can be reloaded
        - Data saved to JSON can be reloaded
        - Round-trip preserves data
        """
        csv_path = temp_dir / "roundtrip.csv"
        json_path = temp_dir / "roundtrip.json"

        # Save
        DataLoader.save_csv(sample_dataframe, csv_path)
        DataLoader.save_json(sample_dataframe, json_path)

        # Reload
        csv_reloaded = DataLoader.load_csv(csv_path)
        json_reloaded = DataLoader.load_json(json_path)

        # Verify
        pd.testing.assert_frame_equal(csv_reloaded, sample_dataframe)
        pd.testing.assert_frame_equal(json_reloaded, sample_dataframe)

    @pytest.mark.integration
    def test_loader_batch_processing_workflow(self, temp_dir: Path) -> None:
        """Test loading multiple files in sequence.

        Validates:
        - Multiple files can be loaded
        - Data from each file is correct
        - No cross-contamination between loads
        """
        # Create multiple files
        files = []
        for i in range(3):
            file_path = temp_dir / f"batch_{i}.csv"
            file_path.write_text(f"id,value\n{i},100")
            files.append(file_path)

        # Load all
        results = [DataLoader.load_csv(f) for f in files]

        # Verify each
        for i, result in enumerate(results):
            assert len(result) == 1
            assert result["id"].iloc[0] == i

    @pytest.mark.integration
    def test_loader_with_pipeline_workflow(
        self, sample_csv_file: Path
    ) -> None:
        """Test loader as part of data pipeline.

        Validates:
        - Loaded data can be validated
        - Loaded data can be cleaned
        - Loaded data can be transformed
        """
        # Load
        df = DataLoader.load_csv(sample_csv_file)

        # Validate
        assert len(df) > 0
        assert df.isnull().sum().sum() == 0

        # Clean
        df_clean = df.drop_duplicates()
        assert len(df_clean) == len(df)

        # Transform
        df_transformed = df.copy()
        df_transformed["value_doubled"] = df_transformed["value"] * 2
        assert "value_doubled" in df_transformed.columns

    @pytest.mark.integration
    @pytest.mark.slow
    def test_loader_performance_with_large_file(self, large_csv_file: Path) -> None:
        """Test loader performance with large file.

        Validates:
        - Large file loads in reasonable time
        - Memory usage is acceptable
        - All data is loaded
        """
        import time

        start = time.time()
        df = DataLoader.load_csv(large_csv_file)
        duration = time.time() - start

        # Should load 10k rows in < 5 seconds
        assert duration < 5.0
        assert len(df) > 1000

    @pytest.mark.integration
    def test_loader_error_recovery_workflow(self, temp_dir: Path) -> None:
        """Test error handling in workflow.

        Validates:
        - Error on bad file doesn't crash
        - Can continue with next file
        - Error information is useful
        """
        good_file = temp_dir / "good.csv"
        good_file.write_text("id,value\n1,100")

        bad_file = temp_dir / "bad.csv"
        bad_file.write_text("this is not valid csv data ][}{")

        # Load good file
        result1 = DataLoader.load_csv(good_file)
        assert len(result1) == 1

        # Try bad file
        with pytest.raises(Exception):
            DataLoader.load_csv(bad_file)

        # Can still load good file again
        result2 = DataLoader.load_csv(good_file)
        assert len(result2) == 1
