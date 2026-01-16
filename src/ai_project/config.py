"""Application configuration using Pydantic Settings."""

from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings from environment variables.

    Attributes:
        app_env: Application environment (development, production).
        app_debug: Enable debug mode.
        log_level: Logging level.
        data_input_path: Path to input data directory.
        data_output_path: Path to output data directory.
        data_cache_enabled: Enable data caching.
        feature_scaling_method: Method for feature scaling.
        feature_selection_threshold: Threshold for feature selection.
    """

    app_env: str = "development"
    app_debug: bool = False
    log_level: str = "INFO"

    data_input_path: Path = Path("./data/input")
    data_output_path: Path = Path("./data/output")
    data_cache_enabled: bool = True

    feature_scaling_method: str = "standard"
    feature_selection_threshold: float = 0.8

    class Config:
        """Pydantic config."""

        env_file = ".env"
        case_sensitive = False

    def __init__(self, **data: dict) -> None:
        """Initialize settings and create data directories."""
        super().__init__(**data)
        self.data_input_path.mkdir(parents=True, exist_ok=True)
        self.data_output_path.mkdir(parents=True, exist_ok=True)


def get_settings() -> Settings:
    """Get application settings singleton.

    Returns:
        Settings instance.
    """
    return Settings()
