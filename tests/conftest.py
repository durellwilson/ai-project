"""Pytest configuration and shared fixtures."""

import tempfile
from pathlib import Path

import pandas as pd
import pytest


@pytest.fixture
def temp_dir() -> Path:
    """Create temporary directory for tests.

    Yields:
        Path to temporary directory.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def sample_csv(temp_dir: Path) -> Path:
    """Create sample CSV file.

    Args:
        temp_dir: Temporary directory.

    Returns:
        Path to sample CSV file.
    """
    df = pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "value": [10.0, 20.0, 30.0, 40.0, 50.0],
        "label": ["a", "b", "c", "d", "e"],
    })
    file_path = temp_dir / "sample.csv"
    df.to_csv(file_path, index=False)
    return file_path


@pytest.fixture
def sample_dataframe() -> pd.DataFrame:
    """Create sample DataFrame.

    Returns:
        Sample DataFrame.
    """
    return pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "value": [10.0, 20.0, 30.0, 40.0, 50.0],
        "label": ["a", "b", "c", "d", "e"],
    })


@pytest.fixture
def sample_dataframe_with_nulls() -> pd.DataFrame:
    """Create DataFrame with null values.

    Returns:
        DataFrame with nulls.
    """
    return pd.DataFrame({
        "id": [1, 2, None, 4, 5],
        "value": [10.0, None, 30.0, 40.0, 50.0],
        "label": ["a", "b", "c", None, "e"],
    })


@pytest.fixture
def sample_dataframe_with_duplicates() -> pd.DataFrame:
    """Create DataFrame with duplicates.

    Returns:
        DataFrame with duplicates.
    """
    df = pd.DataFrame({
        "id": [1, 2, 3, 1, 2],
        "value": [10.0, 20.0, 30.0, 10.0, 20.0],
        "label": ["a", "b", "c", "a", "b"],
    })
    return df


# ============================================================================
# DATA LOADER FIXTURES
# ============================================================================


@pytest.fixture
def sample_csv_file(temp_dir: Path) -> Path:
    """Create sample CSV file for loader tests.

    Returns:
        Path to CSV file with 5 rows of test data.
    """
    file_path = temp_dir / "sample.csv"
    file_path.write_text("id,name,value\n1,Alice,100\n2,Bob,150\n3,Charlie,200\n4,Diana,250\n5,Eve,300")
    return file_path


@pytest.fixture
def sample_json_file(temp_dir: Path) -> Path:
    """Create sample JSON file for loader tests.

    Returns:
        Path to JSON file with 5 records of test data.
    """
    file_path = temp_dir / "sample.json"
    df = pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "name": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
        "value": [100, 150, 200, 250, 300],
    })
    df.to_json(file_path, orient="records")
    return file_path


@pytest.fixture
def large_csv_file(temp_dir: Path) -> Path:
    """Create large CSV file for performance tests.

    Returns:
        Path to CSV file with 10,000 rows.
    """
    file_path = temp_dir / "large.csv"
    df = pd.DataFrame({
        "id": range(10000),
        "name": [f"user_{i}" for i in range(10000)],
        "value": [i * 1.5 for i in range(10000)],
    })
    df.to_csv(file_path, index=False)
    return file_path


@pytest.fixture
def csv_with_encoding(temp_dir: Path) -> Path:
    """Create CSV file with non-UTF8 encoding.

    Returns:
        Path to CSV file encoded in Latin-1.
    """
    file_path = temp_dir / "encoded.csv"
    content = "id,name,city\n1,José,São Paulo\n2,François,Montréal"
    file_path.write_text(content, encoding="latin-1")
    return file_path


@pytest.fixture
def malformed_csv_file(temp_dir: Path) -> Path:
    """Create intentionally malformed CSV file.

    Returns:
        Path to CSV file with inconsistent columns.
    """
    file_path = temp_dir / "malformed.csv"
    file_path.write_text("id,name,value\n1,Alice\n2,Bob,200,extra")
    return file_path


@pytest.fixture
def malformed_json_file(temp_dir: Path) -> Path:
    """Create intentionally malformed JSON file.

    Returns:
        Path to invalid JSON file.
    """
    file_path = temp_dir / "malformed.json"
    file_path.write_text("{invalid json content}")
    return file_path


@pytest.fixture
def empty_csv_file(temp_dir: Path) -> Path:
    """Create CSV file with headers but no data.

    Returns:
        Path to empty CSV file.
    """
    file_path = temp_dir / "empty.csv"
    file_path.write_text("id,name,value")
    return file_path


@pytest.fixture
def csv_with_nulls(temp_dir: Path) -> Path:
    """Create CSV file with null/missing values.

    Returns:
        Path to CSV file with nulls.
    """
    file_path = temp_dir / "nulls.csv"
    file_path.write_text("id,name,value\n1,Alice,100\n2,,\n3,Charlie,300")
    return file_path
