"""Data loading processor with format detection and caching."""

import json
from pathlib import Path
from typing import Any

import chardet
import pandas as pd

from ai_project.exceptions import DataLoadError
from ai_project.logger import get_logger

logger = get_logger(__name__)

# Global cache for loaded files
_cache: dict[str, pd.DataFrame] = {}


class DataLoader:
    """Load data from CSV and JSON files with auto-detection and caching.

    Features:
        - Auto-detect file format (CSV vs JSON)
        - Auto-detect CSV delimiter (,;|\\t)
        - Auto-detect file encoding
        - Caching for repeated loads
        - Efficient large file handling
        - Comprehensive error handling

    Example:
        >>> loader = DataLoader()
        >>> df = loader.load_csv("data.csv")
        >>> df = loader.load_json("data.json")
        >>> df = loader.load_auto("data.csv")  # Auto-detect format
    """

    def __init__(self, cache_enabled: bool = True) -> None:
        """Initialize DataLoader.

        Args:
            cache_enabled: Enable caching of loaded files.
        """
        self.cache_enabled = cache_enabled

    def load_csv(
        self,
        file_path: Path | str,
        delimiter: str | None = None,
        encoding: str | None = None,
    ) -> pd.DataFrame:
        """Load CSV file with optional delimiter and encoding detection.

        Args:
            file_path: Path to CSV file.
            delimiter: CSV delimiter (auto-detect if None).
            encoding: File encoding (auto-detect if None).

        Returns:
            Loaded DataFrame.

        Raises:
            DataLoadError: If file cannot be loaded or is invalid.

        Example:
            >>> loader = DataLoader()
            >>> df = loader.load_csv("data.csv")
            >>> df = loader.load_csv("data.csv", delimiter=";")
        """
        try:
            file_path = Path(file_path)

            # Validate file exists
            if not file_path.exists():
                raise FileNotFoundError(f"File not found: {file_path}")

            # Check cache
            cache_key = str(file_path.resolve())
            if self.cache_enabled and cache_key in _cache:
                logger.info("Loading CSV from cache", file=str(file_path))
                return _cache[cache_key].copy()

            logger.info("Loading CSV", file=str(file_path))

            # Detect encoding if not provided
            if encoding is None:
                encoding = self._detect_encoding(file_path)

            # Detect delimiter if not provided
            if delimiter is None:
                delimiter = self._detect_delimiter(file_path, encoding)

            # Read CSV
            df = pd.read_csv(file_path, delimiter=delimiter, encoding=encoding)

            # Validate not empty
            if len(df) == 0 and len(df.columns) == 0:
                raise ValueError("CSV file is empty")

            # Cache result
            if self.cache_enabled:
                _cache[cache_key] = df.copy()

            logger.info("CSV loaded", rows=len(df), columns=len(df.columns))
            return df

        except FileNotFoundError as e:
            raise DataLoadError(f"File not found: {file_path}") from e
        except pd.errors.ParserError as e:
            raise DataLoadError(f"Failed to parse CSV: {e}") from e
        except Exception as e:
            raise DataLoadError(f"Failed to load CSV: {e}") from e

    def load_json(self, file_path: Path | str) -> pd.DataFrame:
        """Load JSON file.

        Args:
            file_path: Path to JSON file.

        Returns:
            Loaded DataFrame.

        Raises:
            DataLoadError: If file cannot be loaded or is invalid.

        Example:
            >>> loader = DataLoader()
            >>> df = loader.load_json("data.json")
        """
        try:
            file_path = Path(file_path)

            # Validate file exists
            if not file_path.exists():
                raise FileNotFoundError(f"File not found: {file_path}")

            # Check cache
            cache_key = str(file_path.resolve())
            if self.cache_enabled and cache_key in _cache:
                logger.info("Loading JSON from cache", file=str(file_path))
                return _cache[cache_key].copy()

            logger.info("Loading JSON", file=str(file_path))

            # Read JSON
            df = pd.read_json(file_path)

            # Validate not empty
            if len(df) == 0:
                raise ValueError("JSON file is empty")

            # Cache result
            if self.cache_enabled:
                _cache[cache_key] = df.copy()

            logger.info("JSON loaded", rows=len(df), columns=len(df.columns))
            return df

        except FileNotFoundError as e:
            raise DataLoadError(f"File not found: {file_path}") from e
        except json.JSONDecodeError as e:
            raise DataLoadError(f"Failed to parse JSON: {e}") from e
        except Exception as e:
            raise DataLoadError(f"Failed to load JSON: {e}") from e

    def load_auto(self, file_path: Path | str) -> pd.DataFrame:
        """Auto-detect format and load file.

        Detects format based on file extension (.csv or .json).

        Args:
            file_path: Path to data file.

        Returns:
            Loaded DataFrame.

        Raises:
            DataLoadError: If format cannot be detected or file cannot be loaded.

        Example:
            >>> loader = DataLoader()
            >>> df = loader.load_auto("data.csv")
            >>> df = loader.load_auto("data.json")
        """
        file_path = Path(file_path)
        suffix = file_path.suffix.lower()

        if suffix == ".csv":
            return self.load_csv(file_path)
        elif suffix == ".json":
            return self.load_json(file_path)
        else:
            raise DataLoadError(f"Unsupported file format: {suffix}")

    def save_csv(self, df: pd.DataFrame, file_path: Path | str) -> None:
        """Save DataFrame to CSV file.

        Args:
            df: DataFrame to save.
            file_path: Output file path.

        Raises:
            DataLoadError: If save fails.

        Example:
            >>> loader = DataLoader()
            >>> loader.save_csv(df, "output.csv")
        """
        try:
            file_path = Path(file_path)
            file_path.parent.mkdir(parents=True, exist_ok=True)
            df.to_csv(file_path, index=False)
            logger.info("CSV saved", file=str(file_path), rows=len(df))
        except Exception as e:
            raise DataLoadError(f"Failed to save CSV: {e}") from e

    def save_json(self, df: pd.DataFrame, file_path: Path | str) -> None:
        """Save DataFrame to JSON file.

        Args:
            df: DataFrame to save.
            file_path: Output file path.

        Raises:
            DataLoadError: If save fails.

        Example:
            >>> loader = DataLoader()
            >>> loader.save_json(df, "output.json")
        """
        try:
            file_path = Path(file_path)
            file_path.parent.mkdir(parents=True, exist_ok=True)
            df.to_json(file_path, orient="records")
            logger.info("JSON saved", file=str(file_path), rows=len(df))
        except Exception as e:
            raise DataLoadError(f"Failed to save JSON: {e}") from e

    @staticmethod
    def _detect_encoding(file_path: Path) -> str:
        """Detect file encoding using chardet.

        Reads first 10KB of file to detect encoding.

        Args:
            file_path: Path to file.

        Returns:
            Detected encoding name (defaults to utf-8).
        """
        try:
            with open(file_path, "rb") as f:
                raw = f.read(10000)
                result = chardet.detect(raw)
                encoding = result.get("encoding", "utf-8")
                return encoding or "utf-8"
        except Exception:
            return "utf-8"

    @staticmethod
    def _detect_delimiter(file_path: Path, encoding: str) -> str:
        """Detect CSV delimiter from first line.

        Checks for common delimiters: , ; | \\t

        Args:
            file_path: Path to CSV file.
            encoding: File encoding.

        Returns:
            Detected delimiter character (defaults to comma).
        """
        try:
            with open(file_path, "r", encoding=encoding) as f:
                first_line = f.readline()

            # Check for common delimiters in order of likelihood
            delimiters = [",", ";", "\t", "|"]
            for delim in delimiters:
                if delim in first_line:
                    return delim

            return ","  # Default to comma
        except Exception:
            return ","


# Static methods for backward compatibility
def load_csv(
    file_path: Path | str,
    delimiter: str | None = None,
    encoding: str | None = None,
    use_cache: bool = True,
) -> pd.DataFrame:
    """Load CSV file (static method for backward compatibility).

    Args:
        file_path: Path to CSV file.
        delimiter: CSV delimiter (auto-detect if None).
        encoding: File encoding (auto-detect if None).
        use_cache: Use cached data if available.

    Returns:
        Loaded DataFrame.

    Raises:
        DataLoadError: If file cannot be loaded.
    """
    loader = DataLoader(cache_enabled=use_cache)
    return loader.load_csv(file_path, delimiter=delimiter, encoding=encoding)


def load_json(file_path: Path | str, use_cache: bool = True) -> pd.DataFrame:
    """Load JSON file (static method for backward compatibility).

    Args:
        file_path: Path to JSON file.
        use_cache: Use cached data if available.

    Returns:
        Loaded DataFrame.

    Raises:
        DataLoadError: If file cannot be loaded.
    """
    loader = DataLoader(cache_enabled=use_cache)
    return loader.load_json(file_path)


def load_auto(file_path: Path | str) -> pd.DataFrame:
    """Auto-detect format and load file (static method for backward compatibility).

    Args:
        file_path: Path to data file.

    Returns:
        Loaded DataFrame.

    Raises:
        DataLoadError: If format cannot be detected or file cannot be loaded.
    """
    loader = DataLoader()
    return loader.load_auto(file_path)


def save_csv(df: pd.DataFrame, file_path: Path | str) -> None:
    """Save DataFrame to CSV (static method for backward compatibility).

    Args:
        df: DataFrame to save.
        file_path: Output file path.

    Raises:
        DataLoadError: If save fails.
    """
    loader = DataLoader()
    loader.save_csv(df, file_path)


def save_json(df: pd.DataFrame, file_path: Path | str) -> None:
    """Save DataFrame to JSON (static method for backward compatibility).

    Args:
        df: DataFrame to save.
        file_path: Output file path.

    Raises:
        DataLoadError: If save fails.
    """
    loader = DataLoader()
    loader.save_json(df, file_path)
