"""Data cleaning module."""

import pandas as pd


class DataCleaner:
    """Cleans and preprocesses data."""

    @staticmethod
    def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate rows."""
        return df.drop_duplicates()

    @staticmethod
    def remove_nulls(df: pd.DataFrame) -> pd.DataFrame:
        """Remove rows with null values."""
        return df.dropna()

    @staticmethod
    def normalize_numeric(df: pd.DataFrame, column: str) -> pd.DataFrame:
        """Normalize numeric column to [0, 1]."""
        df = df.copy()
        col_min = df[column].min()
        col_max = df[column].max()
        df[column] = (df[column] - col_min) / (col_max - col_min)
        return df

    @staticmethod
    def clean(df: pd.DataFrame) -> pd.DataFrame:
        """Apply all cleaning steps."""
        df = DataCleaner.remove_nulls(df)
        df = DataCleaner.remove_duplicates(df)
        return df
