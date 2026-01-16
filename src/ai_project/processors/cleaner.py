"""Data cleaning processor."""

import pandas as pd

from ai_project.exceptions import ProcessingError
from ai_project.logger import get_logger

logger = get_logger(__name__)


class DataCleaner:
    """Clean and preprocess data."""

    @staticmethod
    def remove_duplicates(df: pd.DataFrame, subset: list[str] | None = None) -> pd.DataFrame:
        """Remove duplicate rows.

        Args:
            df: Input DataFrame.
            subset: Columns to consider for duplicates.

        Returns:
            DataFrame with duplicates removed.
        """
        initial_len = len(df)
        df = df.drop_duplicates(subset=subset)
        removed = initial_len - len(df)
        logger.info("Duplicates removed", count=removed)
        return df

    @staticmethod
    def remove_nulls(df: pd.DataFrame, subset: list[str] | None = None) -> pd.DataFrame:
        """Remove rows with null values.

        Args:
            df: Input DataFrame.
            subset: Columns to check for nulls.

        Returns:
            DataFrame with null rows removed.
        """
        initial_len = len(df)
        df = df.dropna(subset=subset)
        removed = initial_len - len(df)
        logger.info("Null rows removed", count=removed)
        return df

    @staticmethod
    def normalize_numeric(
        df: pd.DataFrame, column: str, method: str = "minmax"
    ) -> pd.DataFrame:
        """Normalize numeric column.

        Args:
            df: Input DataFrame.
            column: Column to normalize.
            method: Normalization method (minmax, zscore).

        Returns:
            DataFrame with normalized column.

        Raises:
            ProcessingError: If normalization fails.
        """
        try:
            df = df.copy()
            if method == "minmax":
                col_min = df[column].min()
                col_max = df[column].max()
                df[column] = (df[column] - col_min) / (col_max - col_min)
            elif method == "zscore":
                mean = df[column].mean()
                std = df[column].std()
                df[column] = (df[column] - mean) / std
            else:
                raise ProcessingError(f"Unknown normalization method: {method}")
            logger.info("Column normalized", column=column, method=method)
            return df
        except Exception as e:
            raise ProcessingError(f"Normalization failed: {e}") from e

    @staticmethod
    def clean(df: pd.DataFrame) -> pd.DataFrame:
        """Apply all cleaning steps.

        Args:
            df: Input DataFrame.

        Returns:
            Cleaned DataFrame.
        """
        df = DataCleaner.remove_nulls(df)
        df = DataCleaner.remove_duplicates(df)
        logger.info("Data cleaning complete", rows=len(df))
        return df
