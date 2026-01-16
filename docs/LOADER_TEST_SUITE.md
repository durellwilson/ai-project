# Data Loader Test Suite - TDD Documentation

## Overview

This document describes the comprehensive test suite for the `DataLoader` module, demonstrating Test-Driven Development (TDD) best practices.

## Test Philosophy

The tests are written **FIRST**, before the implementation. This approach:
- Defines expected behavior clearly
- Makes implementation requirements obvious
- Ensures code is testable from the start
- Provides living documentation

## Test Structure

### Unit Tests (`tests/unit/processors/test_loader.py`)

**636+ lines of comprehensive unit tests** organized into logical test classes:

#### 1. TestDataLoaderBasics
Tests fundamental loading functionality:
- `test_loader_loads_valid_csv_file()` - CSV loading and structure
- `test_loader_loads_valid_json_file()` - JSON loading and structure
- `test_loader_detects_csv_format()` - Auto-detection of CSV
- `test_loader_detects_json_format()` - Auto-detection of JSON

**What's validated:**
- Data is returned as DataFrame
- All rows are present
- Column names are preserved
- Data types are correct

#### 2. TestDataLoaderErrors
Tests error handling and edge cases:
- `test_loader_raises_on_missing_file()` - FileNotFoundError
- `test_loader_raises_on_invalid_csv_format()` - Malformed CSV
- `test_loader_raises_on_invalid_json_format()` - Malformed JSON
- `test_loader_raises_on_permission_denied()` - Permission errors

**What's validated:**
- Appropriate exceptions are raised
- Error messages are helpful
- Errors don't crash the application

#### 3. TestDataLoaderDelimiters
Tests CSV delimiter handling:
- `test_loader_handles_different_csv_delimiters()` - Parametrized test
  - Comma (`,`)
  - Semicolon (`;`)
  - Tab (`\t`)
  - Pipe (`|`)
- `test_loader_auto_detects_delimiter()` - Automatic detection

**What's validated:**
- All common delimiters work
- Data is parsed correctly
- Column names are preserved

#### 4. TestDataLoaderEncoding
Tests file encoding support:
- `test_loader_handles_encoding()` - Parametrized test
  - UTF-8
  - Latin-1
  - UTF-16
- `test_loader_auto_detects_encoding()` - Automatic detection

**What's validated:**
- Special characters are preserved
- Non-ASCII text works correctly
- Encoding is detected automatically

#### 5. TestDataLoaderDataTypes
Tests data type preservation:
- `test_loader_preserves_numeric_types()` - int/float preservation
- `test_loader_handles_null_values()` - None/NaN handling
- `test_loader_handles_empty_file()` - Empty file handling

**What's validated:**
- Numbers stay numeric (not strings)
- Null values are recognized
- Empty files don't crash

#### 6. TestDataLoaderPerformance
Tests performance and efficiency:
- `test_loader_handles_large_files()` - Large file support (>100MB)
- `test_loader_caching_improves_performance()` - Caching effectiveness

**What's validated:**
- Large files load successfully
- Caching improves performance
- Memory usage is reasonable

#### 7. TestDataLoaderSaving
Tests save functionality:
- `test_loader_saves_csv_file()` - CSV saving
- `test_loader_saves_json_file()` - JSON saving
- `test_loader_creates_parent_directories()` - Directory creation

**What's validated:**
- Files are created correctly
- Data is preserved
- Parent directories are created

#### 8. TestDataLoaderEdgeCases
Tests special scenarios:
- `test_loader_handles_special_characters_in_filename()` - Filenames with spaces/dashes
- `test_loader_handles_unicode_in_data()` - Emoji and international characters
- `test_loader_handles_duplicate_column_names()` - Duplicate columns
- `test_loader_handles_very_wide_files()` - Many columns (100+)

**What's validated:**
- Special characters in filenames work
- Unicode data is preserved
- Edge cases are handled gracefully

### Integration Tests (`tests/integration/test_loader_integration.py`)

**End-to-end tests** that verify complete workflows:

- `test_loader_with_real_csv_file()` - Real CSV file loading
- `test_loader_with_real_json_file()` - Real JSON file loading
- `test_loader_auto_detect_workflow()` - Format auto-detection
- `test_loader_save_and_reload_workflow()` - Round-trip data integrity
- `test_loader_batch_processing_workflow()` - Multiple file loading
- `test_loader_with_pipeline_workflow()` - Integration with pipeline
- `test_loader_performance_with_large_file()` - Performance validation
- `test_loader_error_recovery_workflow()` - Error handling in workflow

**What's validated:**
- Real-world usage patterns work
- Data integrity is maintained
- Performance is acceptable
- Errors don't break workflows

## Test Fixtures

### Core Fixtures (in `tests/conftest.py`)

```python
@pytest.fixture
def temp_dir() -> Path:
    """Temporary directory for test files."""

@pytest.fixture
def sample_csv_file(temp_dir: Path) -> Path:
    """CSV file with 5 rows of test data."""

@pytest.fixture
def sample_json_file(temp_dir: Path) -> Path:
    """JSON file with 5 records of test data."""

@pytest.fixture
def large_csv_file(temp_dir: Path) -> Path:
    """Large CSV file with 10,000 rows."""

@pytest.fixture
def csv_with_encoding(temp_dir: Path) -> Path:
    """CSV file with Latin-1 encoding."""

@pytest.fixture
def malformed_csv_file(temp_dir: Path) -> Path:
    """Intentionally broken CSV file."""

@pytest.fixture
def malformed_json_file(temp_dir: Path) -> Path:
    """Intentionally broken JSON file."""

@pytest.fixture
def empty_csv_file(temp_dir: Path) -> Path:
    """CSV with headers but no data."""

@pytest.fixture
def csv_with_nulls(temp_dir: Path) -> Path:
    """CSV with missing/null values."""
```

### Test Data Factory (in `tests/fixtures/sample_data.py`)

```python
class DataFactory:
    """Factory for creating test data."""
    
    @staticmethod
    def create_csv_data(num_rows: int = 100) -> pd.DataFrame:
        """Create sample CSV data."""
    
    @staticmethod
    def create_json_data(num_rows: int = 100) -> list[dict]:
        """Create sample JSON data."""
    
    @staticmethod
    def create_large_dataset(num_rows: int = 10000) -> bytes:
        """Create large dataset."""
    
    @staticmethod
    def create_csv_file(path: Path, num_rows: int = 100) -> Path:
        """Create CSV file."""
    
    @staticmethod
    def create_json_file(path: Path, num_rows: int = 100) -> Path:
        """Create JSON file."""
    
    @staticmethod
    def create_csv_with_delimiter(path: Path, delimiter: str = ";") -> Path:
        """Create CSV with custom delimiter."""
    
    @staticmethod
    def create_csv_with_encoding(path: Path, encoding: str = "utf-8") -> Path:
        """Create CSV with specific encoding."""
```

## Test Execution

### Run All Tests
```bash
pytest tests/unit/processors/test_loader.py -v
pytest tests/integration/test_loader_integration.py -v
```

### Run Specific Test Class
```bash
pytest tests/unit/processors/test_loader.py::TestDataLoaderBasics -v
```

### Run Specific Test
```bash
pytest tests/unit/processors/test_loader.py::TestDataLoaderBasics::test_loader_loads_valid_csv_file -v
```

### Run with Coverage
```bash
pytest tests/unit/processors/test_loader.py --cov=src/ai_project/processors/loader
```

### Run Only Unit Tests
```bash
pytest tests/unit/processors/test_loader.py -m unit
```

### Run Only Integration Tests
```bash
pytest tests/integration/test_loader_integration.py -m integration
```

### Run Slow Tests
```bash
pytest tests/unit/processors/test_loader.py -m slow
```

## Test Markers

Tests use pytest markers for organization:

- `@pytest.mark.unit` - Unit tests
- `@pytest.mark.integration` - Integration tests
- `@pytest.mark.slow` - Slow running tests
- `@pytest.mark.parametrize` - Parametrized tests

## Parametrized Tests

Tests use `@pytest.mark.parametrize` for testing multiple scenarios:

```python
@pytest.mark.parametrize("delimiter", [",", ";", "\t", "|"])
def test_loader_handles_different_csv_delimiters(
    self, temp_dir: Path, delimiter: str
) -> None:
    """Test with multiple delimiters."""
```

This runs the test 4 times, once for each delimiter.

## Test Isolation

Each test is completely independent:
- Uses temporary directories (cleaned up automatically)
- Creates its own test files
- No shared state between tests
- Can run in any order

## Assertions

Tests use specific, meaningful assertions:

```python
# Good - specific assertion
assert result["id"].dtype in ["int64", "int32"]

# Good - clear error message
assert len(result) == 5, f"Expected 5 rows, got {len(result)}"

# Good - DataFrame comparison
pd.testing.assert_frame_equal(loaded, sample_dataframe)
```

## Test Coverage

The test suite aims for **80%+ code coverage**:

```bash
pytest tests/unit/processors/test_loader.py --cov=src/ai_project/processors/loader --cov-report=html
```

## TDD Workflow

### Step 1: Write Failing Test
```python
def test_loader_loads_valid_csv_file(self, sample_csv_file: Path) -> None:
    result = DataLoader.load_csv(sample_csv_file)
    assert isinstance(result, pd.DataFrame)
    assert len(result) == 5
```

### Step 2: Run Test (RED)
```bash
pytest tests/unit/processors/test_loader.py::TestDataLoaderBasics::test_loader_loads_valid_csv_file
# FAILED - DataLoader doesn't exist yet
```

### Step 3: Write Minimal Implementation (GREEN)
```python
class DataLoader:
    @staticmethod
    def load_csv(file_path: Path | str) -> pd.DataFrame:
        return pd.read_csv(file_path)
```

### Step 4: Run Test Again
```bash
pytest tests/unit/processors/test_loader.py::TestDataLoaderBasics::test_loader_loads_valid_csv_file
# PASSED
```

### Step 5: Refactor (REFACTOR)
Add error handling, logging, caching, etc.

### Step 6: Run All Tests
```bash
pytest tests/unit/processors/test_loader.py -v
# All tests pass
```

## Best Practices Demonstrated

1. **Test Names Describe Behavior**
   - `test_loader_loads_valid_csv_file` - Clear what's being tested

2. **One Assertion Per Test (Usually)**
   - Each test validates one behavior
   - Easy to identify what failed

3. **Arrange-Act-Assert Pattern**
   ```python
   # Arrange
   file_path = temp_dir / "data.csv"
   
   # Act
   result = DataLoader.load_csv(file_path)
   
   # Assert
   assert len(result) == 5
   ```

4. **Use Fixtures for Setup**
   - Reduces duplication
   - Improves readability
   - Easier to maintain

5. **Parametrized Tests for Multiple Scenarios**
   - Tests multiple cases efficiently
   - Reduces code duplication

6. **Test Error Cases**
   - Missing files
   - Malformed data
   - Permission errors

7. **Test Edge Cases**
   - Empty files
   - Large files
   - Special characters
   - Unicode data

8. **Integration Tests for Workflows**
   - Tests real-world usage
   - Verifies components work together

## Running the Full Test Suite

```bash
# Install dependencies
pip install -e ".[dev]"

# Run all loader tests
pytest tests/unit/processors/test_loader.py tests/integration/test_loader_integration.py -v

# With coverage
pytest tests/unit/processors/test_loader.py tests/integration/test_loader_integration.py --cov=src/ai_project/processors/loader --cov-report=html

# View coverage report
open htmlcov/index.html
```

## Expected Test Results

All tests should pass:
- **Unit Tests**: ~40 tests
- **Integration Tests**: ~8 tests
- **Total**: ~48 tests
- **Coverage**: 80%+

## Extending the Tests

To add new tests:

1. Create test method in appropriate class
2. Use existing fixtures or create new ones
3. Follow naming convention: `test_<what_is_being_tested>`
4. Add docstring explaining what's validated
5. Run test to verify it fails first (TDD)
6. Implement feature to make test pass

## References

- [Pytest Documentation](https://docs.pytest.org/)
- [TDD Best Practices](https://en.wikipedia.org/wiki/Test-driven_development)
- [Pandas Testing](https://pandas.pydata.org/docs/reference/testing.html)
