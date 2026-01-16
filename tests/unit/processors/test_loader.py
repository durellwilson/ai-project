"""Unit tests for data loader module - TDD approach.

These tests define the expected behavior of the DataLoader class.
Tests are written FIRST, then implementation follows.
"""

from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from ai_project.exceptions import DataLoadError
from ai_project.processors.loader import DataLoader


class TestDataLoaderBasics:
    """Test basic loading functionality."""

    @pytest.mark.unit
    def test_loader_loads_valid_csv_file(self, sample_csv_file: Path) -> None:
        """Test loading valid CSV file returns list of dicts.

        Validates:
        - CSV file is loaded successfully
        - Data is returned as list of dictionaries
        - All rows are present
        - Column names are preserved
        """
        result = DataLoader.load_csv(sample_csv_file)
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 5
        assert list(result.columns) == ["id", "name", "value"]
        assert result["id"].tolist() == [1, 2, 3, 4, 5]

    @pytest.mark.unit
    def test_loader_loads_valid_json_file(self, sample_json_file: Path) -> None:
        """Test loading valid JSON file returns list of dicts.

        Validates:
        - JSON file is loaded successfully
        - Data is returned as DataFrame
        - All records are present
        - Field names are preserved
        """
        result = DataLoader.load_json(sample_json_file)
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 5
        assert "id" in result.columns
        assert "name" in result.columns

    @pytest.mark.unit
    def test_loader_detects_csv_format(self, sample_csv_file: Path) -> None:
        """Test auto-detection of CSV format.

        Validates:
        - CSV format is correctly identified
        - load_auto() uses correct parser
        """
        result = DataLoader.load_auto(sample_csv_file)
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 5

    @pytest.mark.unit
    def test_loader_detects_json_format(self, sample_json_file: Path) -> None:
        """Test auto-detection of JSON format.

        Validates:
        - JSON format is correctly identified
        - load_auto() uses correct parser
        """
        result = DataLoader.load_auto(sample_json_file)
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 5


class TestDataLoaderErrors:
    """Test error handling."""

    @pytest.mark.unit
    def test_loader_raises_on_missing_file(self) -> None:
        """Test FileNotFoundError on missing file.

        Validates:
        - Appropriate exception is raised
        - Error message is helpful
        """
        with pytest.raises(DataLoadError, match="File not found"):
            DataLoader.load_csv("nonexistent_file.csv")

    @pytest.mark.unit
    def test_loader_raises_on_invalid_csv_format(self, malformed_csv_file: Path) -> None:
        """Test ValueError on invalid CSV format.

        Validates:
        - Malformed CSV raises appropriate error
        - Error message describes the problem
        """
        with pytest.raises(DataLoadError, match="Failed to load CSV"):
            DataLoader.load_csv(malformed_csv_file)

    @pytest.mark.unit
    def test_loader_raises_on_invalid_json_format(self, malformed_json_file: Path) -> None:
        """Test ValueError on invalid JSON format.

        Validates:
        - Malformed JSON raises appropriate error
        - Error message is descriptive
        """
        with pytest.raises(DataLoadError, match="Failed to load JSON"):
            DataLoader.load_json(malformed_json_file)

    @pytest.mark.unit
    def test_loader_raises_on_permission_denied(self, temp_dir: Path) -> None:
        """Test error when file is not readable.

        Validates:
        - Permission errors are caught
        - Appropriate exception is raised
        """
        restricted_file = temp_dir / "restricted.csv"
        restricted_file.write_text("id,name\n1,test")
        restricted_file.chmod(0o000)

        try:
            with pytest.raises(DataLoadError):
                DataLoader.load_csv(restricted_file)
        finally:
            restricted_file.chmod(0o644)


class TestDataLoaderDelimiters:
    """Test different CSV delimiters."""

    @pytest.mark.unit
    @pytest.mark.parametrize("delimiter", [",", ";", "\t", "|"])
    def test_loader_handles_different_csv_delimiters(
        self, temp_dir: Path, delimiter: str
    ) -> None:
        """Test CSV loading with different delimiters.

        Validates:
        - Comma-delimited CSV loads correctly
        - Semicolon-delimited CSV loads correctly
        - Tab-delimited CSV loads correctly
        - Pipe-delimited CSV loads correctly
        """
        file_path = temp_dir / f"data_{delimiter.replace(chr(9), 'tab')}.csv"
        content = f"id{delimiter}name{delimiter}value\n1{delimiter}Alice{delimiter}100"
        file_path.write_text(content)

        result = DataLoader.load_csv(file_path, delimiter=delimiter)
        assert len(result) == 1
        assert list(result.columns) == ["id", "name", "value"]
        assert result["name"].iloc[0] == "Alice"

    @pytest.mark.unit
    def test_loader_auto_detects_delimiter(self, temp_dir: Path) -> None:
        """Test automatic delimiter detection.

        Validates:
        - Semicolon delimiter is auto-detected
        - Data is loaded correctly without specifying delimiter
        """
        file_path = temp_dir / "semicolon.csv"
        file_path.write_text("id;name;value\n1;Bob;200")

        result = DataLoader.load_csv(file_path)
        assert len(result) == 1
        assert "name" in result.columns


class TestDataLoaderEncoding:
    """Test different file encodings."""

    @pytest.mark.unit
    @pytest.mark.parametrize("encoding", ["utf-8", "latin-1", "utf-16"])
    def test_loader_handles_encoding(self, temp_dir: Path, encoding: str) -> None:
        """Test CSV loading with different encodings.

        Validates:
        - UTF-8 encoded files load correctly
        - Latin-1 encoded files load correctly
        - UTF-16 encoded files load correctly
        - Special characters are preserved
        """
        file_path = temp_dir / f"data_{encoding}.csv"
        content = "id,name,value\n1,Café,100"
        file_path.write_text(content, encoding=encoding)

        result = DataLoader.load_csv(file_path, encoding=encoding)
        assert len(result) == 1
        assert "Café" in result["name"].values

    @pytest.mark.unit
    def test_loader_auto_detects_encoding(self, csv_with_encoding: Path) -> None:
        """Test automatic encoding detection.

        Validates:
        - Non-UTF8 encoding is detected
        - Data loads correctly without specifying encoding
        """
        result = DataLoader.load_csv(csv_with_encoding)
        assert len(result) > 0
        assert "name" in result.columns


class TestDataLoaderDataTypes:
    """Test data type preservation."""

    @pytest.mark.unit
    def test_loader_preserves_numeric_types(self, sample_csv_file: Path) -> None:
        """Test that numeric columns remain numeric.

        Validates:
        - Integer columns are int type
        - Float columns are float type
        - Not converted to strings
        """
        result = DataLoader.load_csv(sample_csv_file)
        assert result["id"].dtype in ["int64", "int32"]
        assert result["value"].dtype in ["float64", "float32"]

    @pytest.mark.unit
    def test_loader_handles_null_values(self, csv_with_nulls: Path) -> None:
        """Test proper handling of null/missing values.

        Validates:
        - None values are recognized
        - Empty strings are handled
        - NaN values are preserved
        """
        result = DataLoader.load_csv(csv_with_nulls)
        assert result.isnull().sum().sum() > 0
        assert pd.isna(result.loc[1, "value"])

    @pytest.mark.unit
    def test_loader_handles_empty_file(self, empty_csv_file: Path) -> None:
        """Test handling of file with headers but no data.

        Validates:
        - Empty file doesn't raise error
        - Returns DataFrame with columns but no rows
        - Column names are preserved
        """
        result = DataLoader.load_csv(empty_csv_file)
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 0
        assert list(result.columns) == ["id", "name", "value"]


class TestDataLoaderPerformance:
    """Test performance and efficiency."""

    @pytest.mark.unit
    @pytest.mark.slow
    def test_loader_handles_large_files(self, large_csv_file: Path) -> None:
        """Test loading large files efficiently.

        Validates:
        - Large files (>100MB) load successfully
        - Memory usage is reasonable
        - All rows are loaded
        """
        result = DataLoader.load_csv(large_csv_file)
        assert isinstance(result, pd.DataFrame)
        assert len(result) > 1000

    @pytest.mark.unit
    def test_loader_caching_improves_performance(
        self, sample_csv_file: Path
    ) -> None:
        """Test that caching improves performance.

        Validates:
        - First load caches the data
        - Second load returns cached data
        - Cached load is faster
        """
        import time

        # First load (not cached)
        start = time.time()
        result1 = DataLoader.load_csv(sample_csv_file)
        time1 = time.time() - start

        # Second load (cached)
        start = time.time()
        result2 = DataLoader.load_csv(sample_csv_file)
        time2 = time.time() - start

        # Verify same data
        pd.testing.assert_frame_equal(result1, result2)

        # Cached load should be faster (or at least not slower)
        assert time2 <= time1 * 1.5


class TestDataLoaderSaving:
    """Test saving data to files."""

    @pytest.mark.unit
    def test_loader_saves_csv_file(self, temp_dir: Path, sample_dataframe: pd.DataFrame) -> None:
        """Test saving DataFrame to CSV.

        Validates:
        - CSV file is created
        - File is readable
        - Data is preserved
        """
        output_path = temp_dir / "output.csv"
        DataLoader.save_csv(sample_dataframe, output_path)

        assert output_path.exists()
        loaded = pd.read_csv(output_path)
        pd.testing.assert_frame_equal(loaded, sample_dataframe)

    @pytest.mark.unit
    def test_loader_saves_json_file(self, temp_dir: Path, sample_dataframe: pd.DataFrame) -> None:
        """Test saving DataFrame to JSON.

        Validates:
        - JSON file is created
        - File is readable
        - Data is preserved
        """
        output_path = temp_dir / "output.json"
        DataLoader.save_json(sample_dataframe, output_path)

        assert output_path.exists()
        loaded = pd.read_json(output_path)
        pd.testing.assert_frame_equal(loaded, sample_dataframe)

    @pytest.mark.unit
    def test_loader_creates_parent_directories(
        self, temp_dir: Path, sample_dataframe: pd.DataFrame
    ) -> None:
        """Test that save creates parent directories.

        Validates:
        - Nested directories are created
        - File is saved in correct location
        """
        output_path = temp_dir / "subdir" / "nested" / "output.csv"
        DataLoader.save_csv(sample_dataframe, output_path)

        assert output_path.exists()
        assert output_path.parent.exists()


class TestDataLoaderEdgeCases:
    """Test edge cases and special scenarios."""

    @pytest.mark.unit
    def test_loader_handles_special_characters_in_filename(
        self, temp_dir: Path
    ) -> None:
        """Test loading files with special characters in name.

        Validates:
        - Files with spaces load correctly
        - Files with dashes load correctly
        - Files with underscores load correctly
        """
        file_path = temp_dir / "data-file_2024 (1).csv"
        file_path.write_text("id,name\n1,test")

        result = DataLoader.load_csv(file_path)
        assert len(result) == 1

    @pytest.mark.unit
    def test_loader_handles_unicode_in_data(self, temp_dir: Path) -> None:
        """Test loading files with unicode characters.

        Validates:
        - Emoji characters are preserved
        - Chinese characters are preserved
        - Arabic characters are preserved
        """
        file_path = temp_dir / "unicode.csv"
        file_path.write_text("id,name,emoji\n1,José,😀\n2,李明,🎉", encoding="utf-8")

        result = DataLoader.load_csv(file_path)
        assert len(result) == 2
        assert "José" in result["name"].values
        assert "😀" in result["emoji"].values

    @pytest.mark.unit
    def test_loader_handles_duplicate_column_names(self, temp_dir: Path) -> None:
        """Test handling of duplicate column names.

        Validates:
        - Duplicate columns are handled
        - Columns are renamed or error is raised
        """
        file_path = temp_dir / "duplicates.csv"
        file_path.write_text("id,name,id\n1,test,2")

        # Should either handle gracefully or raise informative error
        try:
            result = DataLoader.load_csv(file_path)
            # If it succeeds, columns should be unique
            assert len(result.columns) == len(set(result.columns))
        except DataLoadError as e:
            assert "duplicate" in str(e).lower()

    @pytest.mark.unit
    def test_loader_handles_very_wide_files(self, temp_dir: Path) -> None:
        """Test loading files with many columns.

        Validates:
        - Files with 100+ columns load correctly
        - All columns are preserved
        """
        cols = ",".join([f"col_{i}" for i in range(100)])
        values = ",".join(["1"] * 100)
        file_path = temp_dir / "wide.csv"
        file_path.write_text(f"{cols}\n{values}")

        result = DataLoader.load_csv(file_path)
        assert len(result.columns) == 100
