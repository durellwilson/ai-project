"""Tests for configuration module."""

import pytest

from ai_project.config import Settings, get_settings


class TestSettings:
    """Test Settings class."""

    @pytest.mark.unit
    def test_default_settings(self) -> None:
        """Test default settings values."""
        settings = Settings()
        assert settings.app_env == "development"
        assert settings.log_level == "INFO"
        assert settings.data_cache_enabled is True

    @pytest.mark.unit
    def test_settings_from_env(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Test settings from environment variables."""
        monkeypatch.setenv("APP_ENV", "production")
        monkeypatch.setenv("LOG_LEVEL", "DEBUG")
        settings = Settings()
        assert settings.app_env == "production"
        assert settings.log_level == "DEBUG"

    @pytest.mark.unit
    def test_get_settings_singleton(self) -> None:
        """Test get_settings returns consistent instance."""
        settings1 = get_settings()
        settings2 = get_settings()
        assert settings1.app_env == settings2.app_env
