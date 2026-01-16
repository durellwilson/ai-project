"""Test data factories for loader tests."""

from io import BytesIO
from pathlib import Path

import pandas as pd


class DataFactory:
    """Factory for creating test data in various formats."""

    @staticmethod
    def create_csv_data(num_rows: int = 100) -> pd.DataFrame:
        """Create sample CSV data.

        Args:
            num_rows: Number of rows to generate.

        Returns:
            DataFrame with test data.
        """
        return pd.DataFrame({
            "id": range(1, num_rows + 1),
            "name": [f"user_{i}" for i in range(1, num_rows + 1)],
            "value": [float(i * 10) for i in range(1, num_rows + 1)],
            "category": [f"cat_{i % 5}" for i in range(num_rows)],
        })

    @staticmethod
    def create_json_data(num_rows: int = 100) -> list[dict]:
        """Create sample JSON data.

        Args:
            num_rows: Number of records to generate.

        Returns:
            List of dictionaries.
        """
        return [
            {
                "id": i,
                "name": f"user_{i}",
                "value": float(i * 10),
                "category": f"cat_{i % 5}",
            }
            for i in range(1, num_rows + 1)
        ]

    @staticmethod
    def create_large_dataset(num_rows: int = 10000) -> bytes:
        """Create large CSV dataset as bytes.

        Args:
            num_rows: Number of rows to generate.

        Returns:
            CSV data as bytes.
        """
        df = DataFactory.create_csv_data(num_rows)
        return df.to_csv(index=False).encode("utf-8")

    @staticmethod
    def create_csv_file(path: Path, num_rows: int = 100) -> Path:
        """Create CSV file with test data.

        Args:
            path: Path where to save file.
            num_rows: Number of rows.

        Returns:
            Path to created file.
        """
        df = DataFactory.create_csv_data(num_rows)
        df.to_csv(path, index=False)
        return path

    @staticmethod
    def create_json_file(path: Path, num_rows: int = 100) -> Path:
        """Create JSON file with test data.

        Args:
            path: Path where to save file.
            num_rows: Number of records.

        Returns:
            Path to created file.
        """
        df = DataFactory.create_csv_data(num_rows)
        df.to_json(path, orient="records")
        return path

    @staticmethod
    def create_csv_with_delimiter(path: Path, delimiter: str = ";", num_rows: int = 50) -> Path:
        """Create CSV file with custom delimiter.

        Args:
            path: Path where to save file.
            delimiter: Delimiter character.
            num_rows: Number of rows.

        Returns:
            Path to created file.
        """
        df = DataFactory.create_csv_data(num_rows)
        df.to_csv(path, index=False, sep=delimiter)
        return path

    @staticmethod
    def create_csv_with_encoding(
        path: Path, encoding: str = "utf-8", num_rows: int = 50
    ) -> Path:
        """Create CSV file with specific encoding.

        Args:
            path: Path where to save file.
            encoding: File encoding.
            num_rows: Number of rows.

        Returns:
            Path to created file.
        """
        df = DataFactory.create_csv_data(num_rows)
        df.to_csv(path, index=False, encoding=encoding)
        return path


def create_sample_data(rows: int = 100) -> pd.DataFrame:
    """Create sample data for testing.

    Args:
        rows: Number of rows to generate.

    Returns:
        Sample DataFrame.
    """
    return pd.DataFrame({
        "id": range(1, rows + 1),
        "value": [float(i * 10) for i in range(1, rows + 1)],
        "label": [f"label_{i % 5}" for i in range(rows)],
    })


def create_sample_data_with_nulls(rows: int = 100, null_ratio: float = 0.1) -> pd.DataFrame:
    """Create sample data with null values.

    Args:
        rows: Number of rows.
        null_ratio: Ratio of null values.

    Returns:
        DataFrame with nulls.
    """
    df = create_sample_data(rows)
    null_count = int(rows * null_ratio)
    for i in range(null_count):
        df.loc[i, "value"] = None
    return df
