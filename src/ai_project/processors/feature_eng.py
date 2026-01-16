"""Feature engineering processor."""

import pandas as pd
from sklearn.preprocessing import StandardScaler

from ai_project.exceptions import ProcessingError
from ai_project.logger import get_logger

logger = get_logger(__name__)


class FeatureEngineer:
    """Engineer features for ML models."""

    @staticmethod
    def scale_features(
        df: pd.DataFrame, columns: list[str], method: str = "standard"
    ) -> pd.DataFrame:
        """Scale numeric features.

        Args:
            df: Input DataFrame.
            columns: Columns to scale.
            method: Scaling method (standard, minmax).

        Returns:
            DataFrame with scaled features.

        Raises:
            ProcessingError: If scaling fails.
        """
        try:
            df = df.copy()
            if method == "standard":
                scaler = StandardScaler()
                df[columns] = scaler.fit_transform(df[columns])
            else:
                raise ProcessingError(f"Unknown scaling method: {method}")
            logger.info("Features scaled", columns=columns, method=method)
            return df
        except Exception as e:
            raise ProcessingError(f"Feature scaling failed: {e}") from e

    @staticmethod
    def select_features(
        df: pd.DataFrame, threshold: float = 0.8
    ) -> tuple[pd.DataFrame, list[str]]:
        """Select features based on variance threshold.

        Args:
            df: Input DataFrame.
            threshold: Variance threshold for selection.

        Returns:
            Tuple of (filtered_df, selected_columns).
        """
        numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
        variances = df[numeric_cols].var()
        selected = variances[variances > threshold].index.tolist()
        logger.info("Features selected", total=len(numeric_cols), selected=len(selected))
        return df[selected], selected

    @staticmethod
    def create_interaction_features(
        df: pd.DataFrame, col1: str, col2: str, name: str | None = None
    ) -> pd.DataFrame:
        """Create interaction feature between two columns.

        Args:
            df: Input DataFrame.
            col1: First column.
            col2: Second column.
            name: Name for interaction feature.

        Returns:
            DataFrame with interaction feature.
        """
        df = df.copy()
        name = name or f"{col1}_x_{col2}"
        df[name] = df[col1] * df[col2]
        logger.info("Interaction feature created", name=name)
        return df
