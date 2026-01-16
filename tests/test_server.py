"""Tests for server module."""

import pandas as pd
import pytest

from pipeline.server import DataServer


class TestDataServer:
    """Test DataServer class."""

    @pytest.fixture
    def server(self) -> DataServer:
        """Create server instance."""
        return DataServer()

    @pytest.fixture
    def valid_df(self) -> pd.DataFrame:
        """Create valid DataFrame."""
        return pd.DataFrame({
            "id": [1, 2, 3],
            "value": [10.0, 20.0, 30.0],
            "label": ["a", "b", "c"],
        })

    def test_load_valid_data(self, server: DataServer, valid_df: pd.DataFrame) -> None:
        """Test loading valid data."""
        server.load_data(valid_df)
        assert server.data is not None
        assert len(server.data) == 3

    def test_get_data_without_loading(self, server: DataServer) -> None:
        """Test getting data without loading raises error."""
        with pytest.raises(ValueError, match="No data loaded"):
            server.get_data()

    def test_prepare_data(self, server: DataServer, valid_df: pd.DataFrame) -> None:
        """Test data preparation."""
        server.load_data(valid_df)
        prepared = server.prepare_data()
        assert len(prepared) == 3

    def test_load_invalid_data(self, server: DataServer) -> None:
        """Test loading invalid data raises error."""
        invalid_df = pd.DataFrame({
            "id": [1],
            "value": [-10.0],
            "label": ["a"],
        })
        with pytest.raises(ValueError):
            server.load_data(invalid_df)
