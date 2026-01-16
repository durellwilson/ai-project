"""Data serving interface."""

import pandas as pd

from pipeline.cleaner import DataCleaner
from pipeline.validator import DataValidator


class DataServer:
    """Serves validated and cleaned data."""

    def __init__(self) -> None:
        """Initialize server."""
        self.data: pd.DataFrame | None = None
        self.validator = DataValidator()
        self.cleaner = DataCleaner()

    def load_data(self, df: pd.DataFrame) -> None:
        """Load and validate data."""
        self.validator.validate_dataframe(df)
        self.data = df

    def prepare_data(self) -> pd.DataFrame:
        """Clean and prepare data for serving."""
        if self.data is None:
            raise ValueError("No data loaded")
        return self.cleaner.clean(self.data)

    def get_data(self) -> pd.DataFrame:
        """Get prepared data."""
        if self.data is None:
            raise ValueError("No data loaded")
        return self.prepare_data()
