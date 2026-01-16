# Test-Driven Development (TDD) Workflow

## Overview

This guide demonstrates the complete TDD workflow for developing features in the AI Data Pipeline project. Follow this process to ensure code quality, test coverage, and maintainability.

## The TDD Cycle: Red → Green → Refactor

```
┌─────────────────────────────────────────────────────────────┐
│                    TDD Cycle                                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. RED: Write failing test                                │
│     └─→ Test fails (feature not implemented)              │
│                                                             │
│  2. GREEN: Write minimal implementation                    │
│     └─→ Test passes (feature works)                       │
│                                                             │
│  3. REFACTOR: Improve code                                 │
│     └─→ Tests still pass (code is better)                 │
│                                                             │
│  4. REPEAT: For next feature                               │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Step-by-Step Workflow

### Step 1: Choose Feature

Select a feature to implement. Examples:
- Data Cleaner
- Feature Engineer
- Data Validator
- New Processor

**Example**: "Data Cleaner - Remove Duplicates"

### Step 2: Create Test File

Create a new test file for your feature:

```bash
touch tests/unit/processors/test_cleaner.py
```

### Step 3: Write Failing Tests (RED)

Write tests that describe the desired behavior. Tests should **FAIL** because the feature doesn't exist yet.

**File**: `tests/unit/processors/test_cleaner.py`

```python
"""Tests for data cleaner module."""

import pandas as pd
import pytest

from ai_project.processors.cleaner import DataCleaner


class TestDataCleaner:
    """Test DataCleaner class."""

    @pytest.mark.unit
    def test_remove_duplicates(self) -> None:
        """Test removing duplicate rows.
        
        Validates:
        - Duplicate rows are removed
        - Original data is preserved
        - Returns DataFrame
        """
        # Arrange: Create DataFrame with duplicates
        df = pd.DataFrame({
            "id": [1, 2, 3, 1, 2],
            "name": ["Alice", "Bob", "Charlie", "Alice", "Bob"],
            "value": [100, 200, 300, 100, 200],
        })
        
        # Act: Remove duplicates
        cleaner = DataCleaner()
        result = cleaner.remove_duplicates(df)
        
        # Assert: Verify duplicates removed
        assert len(result) == 3
        assert list(result["id"]) == [1, 2, 3]

    @pytest.mark.unit
    def test_remove_nulls(self) -> None:
        """Test removing rows with null values.
        
        Validates:
        - Rows with nulls are removed
        - Valid rows are preserved
        """
        # Arrange
        df = pd.DataFrame({
            "id": [1, 2, None, 4],
            "name": ["Alice", "Bob", "Charlie", "Diana"],
            "value": [100, None, 300, 400],
        })
        
        # Act
        cleaner = DataCleaner()
        result = cleaner.remove_nulls(df)
        
        # Assert
        assert len(result) == 2
        assert result.isnull().sum().sum() == 0

    @pytest.mark.unit
    def test_normalize_numeric(self) -> None:
        """Test numeric normalization.
        
        Validates:
        - Values normalized to [0, 1]
        - Min is 0, max is 1
        """
        # Arrange
        df = pd.DataFrame({
            "value": [10, 20, 30, 40, 50],
        })
        
        # Act
        cleaner = DataCleaner()
        result = cleaner.normalize_numeric(df, "value", method="minmax")
        
        # Assert
        assert result["value"].min() == 0.0
        assert result["value"].max() == 1.0

    @pytest.mark.unit
    def test_clean_pipeline(self) -> None:
        """Test full cleaning pipeline.
        
        Validates:
        - All cleaning steps applied
        - Data is clean
        """
        # Arrange
        df = pd.DataFrame({
            "id": [1, 2, 2, None, 5],
            "name": ["Alice", "Bob", "Bob", "Charlie", "Diana"],
            "value": [100, 200, 200, 300, None],
        })
        
        # Act
        cleaner = DataCleaner()
        result = cleaner.clean(df)
        
        # Assert
        assert len(result) == 2  # Duplicates and nulls removed
        assert result.isnull().sum().sum() == 0
```

### Step 4: Run Tests (Should FAIL)

```bash
pytest tests/unit/processors/test_cleaner.py -v
```

**Expected Output**:
```
FAILED tests/unit/processors/test_cleaner.py::TestDataCleaner::test_remove_duplicates
FAILED tests/unit/processors/test_cleaner.py::TestDataCleaner::test_remove_nulls
FAILED tests/unit/processors/test_cleaner.py::TestDataCleaner::test_normalize_numeric
FAILED tests/unit/processors/test_cleaner.py::TestDataCleaner::test_clean_pipeline

4 failed in 0.05s
```

### Step 5: Implement Feature (GREEN)

Write **minimal** code to make tests pass. Don't over-engineer!

**File**: `src/ai_project/processors/cleaner.py`

```python
"""Data cleaning processor."""

import pandas as pd

from ai_project.logger import get_logger

logger = get_logger(__name__)


class DataCleaner:
    """Clean and preprocess data."""

    @staticmethod
    def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate rows.

        Args:
            df: Input DataFrame.

        Returns:
            DataFrame with duplicates removed.
        """
        initial_len = len(df)
        df = df.drop_duplicates()
        removed = initial_len - len(df)
        logger.info("Duplicates removed", count=removed)
        return df

    @staticmethod
    def remove_nulls(df: pd.DataFrame) -> pd.DataFrame:
        """Remove rows with null values.

        Args:
            df: Input DataFrame.

        Returns:
            DataFrame with null rows removed.
        """
        initial_len = len(df)
        df = df.dropna()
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
        """
        df = df.copy()
        if method == "minmax":
            col_min = df[column].min()
            col_max = df[column].max()
            df[column] = (df[column] - col_min) / (col_max - col_min)
        elif method == "zscore":
            mean = df[column].mean()
            std = df[column].std()
            df[column] = (df[column] - mean) / std
        logger.info("Column normalized", column=column, method=method)
        return df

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
```

### Step 6: Run Tests (Should PASS)

```bash
pytest tests/unit/processors/test_cleaner.py -v
```

**Expected Output**:
```
PASSED tests/unit/processors/test_cleaner.py::TestDataCleaner::test_remove_duplicates
PASSED tests/unit/processors/test_cleaner.py::TestDataCleaner::test_remove_nulls
PASSED tests/unit/processors/test_cleaner.py::TestDataCleaner::test_normalize_numeric
PASSED tests/unit/processors/test_cleaner.py::TestDataCleaner::test_clean_pipeline

4 passed in 0.15s
```

### Step 7: Refactor (Improve Code)

Now that tests pass, improve the code:
- Add error handling
- Add more logging
- Optimize performance
- Add docstrings
- Add type hints

**Tests should still pass!**

```bash
pytest tests/unit/processors/test_cleaner.py -v
```

### Step 8: Run All Quality Checks

```bash
# Format code
black src tests

# Lint
ruff check src tests --fix

# Type check
pyright src

# Run all tests
pytest --cov

# All checks
make quality
```

### Step 9: Commit Feature

Use Conventional Commits:

```bash
git add src/ai_project/processors/cleaner.py tests/unit/processors/test_cleaner.py
git commit -m "feat: add data cleaner with duplicate and null removal"
```

### Step 10: Push and Create PR

```bash
git push origin feat/data-cleaner
# Create PR on GitHub
```

### Step 11: CI/CD Validates

GitHub Actions automatically:
- ✅ Runs linting
- ✅ Runs type checking
- ✅ Runs all tests
- ✅ Checks coverage (80%+)
- ✅ Builds distribution

### Step 12: Repeat

Choose next feature and repeat the cycle!

## TDD Best Practices

### 1. Write One Test at a Time
```python
# ✅ Good: One test per method
def test_remove_duplicates(self):
    ...

def test_remove_nulls(self):
    ...

# ❌ Bad: Multiple assertions in one test
def test_cleaner(self):
    # Remove duplicates
    assert ...
    # Remove nulls
    assert ...
```

### 2. Use Arrange-Act-Assert Pattern
```python
def test_remove_duplicates(self):
    # Arrange: Setup test data
    df = pd.DataFrame({"id": [1, 2, 1]})
    
    # Act: Execute function
    result = cleaner.remove_duplicates(df)
    
    # Assert: Verify result
    assert len(result) == 2
```

### 3. Test Edge Cases
```python
def test_remove_duplicates_empty_dataframe(self):
    """Test with empty DataFrame."""
    df = pd.DataFrame()
    result = cleaner.remove_duplicates(df)
    assert len(result) == 0

def test_remove_duplicates_no_duplicates(self):
    """Test with no duplicates."""
    df = pd.DataFrame({"id": [1, 2, 3]})
    result = cleaner.remove_duplicates(df)
    assert len(result) == 3
```

### 4. Use Descriptive Test Names
```python
# ✅ Good: Clear what's being tested
def test_remove_duplicates_returns_dataframe_with_unique_rows(self):
    ...

# ❌ Bad: Unclear
def test_remove_duplicates(self):
    ...
```

### 5. Keep Tests Independent
```python
# ✅ Good: Each test is independent
def test_remove_duplicates(self):
    df = pd.DataFrame({"id": [1, 2, 1]})
    result = cleaner.remove_duplicates(df)
    assert len(result) == 2

def test_remove_nulls(self):
    df = pd.DataFrame({"id": [1, None, 3]})
    result = cleaner.remove_nulls(df)
    assert len(result) == 2

# ❌ Bad: Tests depend on each other
def test_cleaner_step1(self):
    self.df = pd.DataFrame(...)

def test_cleaner_step2(self):
    # Depends on test_cleaner_step1
    result = cleaner.clean(self.df)
```

## Common TDD Mistakes

### ❌ Writing Implementation First
**Problem**: Tests become afterthought, may not cover edge cases

**Solution**: Always write tests first!

### ❌ Writing Too Much Code
**Problem**: Over-engineering, tests take longer to pass

**Solution**: Write minimal code to pass tests

### ❌ Not Running Tests Frequently
**Problem**: Bugs accumulate, hard to debug

**Solution**: Run tests after every change

### ❌ Skipping Refactoring
**Problem**: Code becomes messy, hard to maintain

**Solution**: Always refactor after tests pass

### ❌ Ignoring Test Failures
**Problem**: Tests become unreliable

**Solution**: Fix failing tests immediately

## TDD Workflow Checklist

- [ ] Choose feature
- [ ] Create test file
- [ ] Write failing tests (RED)
- [ ] Run tests (verify they fail)
- [ ] Write minimal implementation (GREEN)
- [ ] Run tests (verify they pass)
- [ ] Refactor code (REFACTOR)
- [ ] Run all quality checks
- [ ] Commit with conventional message
- [ ] Push and create PR
- [ ] Wait for CI/CD validation
- [ ] Merge when approved
- [ ] Repeat for next feature

## Example: Complete Feature Development

### Feature: Add Feature Scaling

**Step 1-3: Write Tests**
```python
def test_scale_features_standard(self):
    """Test standard scaling."""
    df = pd.DataFrame({"value": [1, 2, 3, 4, 5]})
    engineer = FeatureEngineer()
    result = engineer.scale_features(df, ["value"], method="standard")
    assert abs(result["value"].mean()) < 1e-10
    assert abs(result["value"].std() - 1.0) < 1e-10
```

**Step 4: Run Tests (FAIL)**
```bash
pytest tests/unit/processors/test_feature_eng.py::test_scale_features_standard -v
# FAILED - FeatureEngineer not implemented
```

**Step 5: Implement**
```python
from sklearn.preprocessing import StandardScaler

class FeatureEngineer:
    @staticmethod
    def scale_features(df, columns, method="standard"):
        df = df.copy()
        if method == "standard":
            scaler = StandardScaler()
            df[columns] = scaler.fit_transform(df[columns])
        return df
```

**Step 6: Run Tests (PASS)**
```bash
pytest tests/unit/processors/test_feature_eng.py::test_scale_features_standard -v
# PASSED
```

**Step 7: Refactor & Quality Checks**
```bash
make quality
```

**Step 8-12: Commit & Deploy**
```bash
git commit -m "feat: add feature scaling with standard method"
git push origin feat/feature-scaling
# Create PR → CI/CD validates → Merge
```

## Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [TDD Best Practices](https://en.wikipedia.org/wiki/Test-driven_development)
- [Pandas Testing](https://pandas.pydata.org/docs/reference/testing.html)
- [Project Testing Guide](TESTING.md)

---

**Last Updated**: January 16, 2026
