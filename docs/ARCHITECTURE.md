# Architecture

## System Design

```
┌─────────────────────────────────────────────────────────────┐
│                     User Application                         │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│                    CLI Interface                             │
│                   (Typer-based)                              │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│                  DataPipeline                                │
│              (Orchestrator)                                  │
└────────────────────────┬────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
┌───────▼──────┐ ┌──────▼──────┐ ┌──────▼──────┐
│   Loader     │ │  Validator  │ │   Cleaner   │
│              │ │             │ │             │
│ • CSV        │ │ • Schema    │ │ • Duplicates│
│ • JSON       │ │ • Types     │ │ • Nulls     │
│ • Auto-detect│ │ • Ranges    │ │ • Normalize │
└──────────────┘ └─────────────┘ └─────────────┘
                         │
                ┌────────▼────────┐
                │ FeatureEngineer │
                │                 │
                │ • Scaling       │
                │ • Selection     │
                │ • Interactions  │
                └─────────────────┘
```

## Component Descriptions

### 1. DataLoader
**Responsibility**: Load data from files

**Features**:
- Auto-detect format (CSV, JSON)
- Auto-detect delimiter (`,`, `;`, `\t`, `|`)
- Auto-detect encoding (UTF-8, Latin-1, UTF-16)
- Caching for performance
- Error handling with helpful messages

**Key Methods**:
- `load_csv()` - Load CSV files
- `load_json()` - Load JSON files
- `load_auto()` - Auto-detect and load
- `save_csv()` - Save to CSV
- `save_json()` - Save to JSON

### 2. DataValidator
**Responsibility**: Validate data against schema

**Features**:
- Pydantic-based validation
- Type checking
- Range validation
- Custom validators
- Detailed error messages

**Key Methods**:
- `validate_record()` - Validate single record
- `validate_dataframe()` - Validate all records
- `validate_schema()` - Check required columns

### 3. DataCleaner
**Responsibility**: Clean and preprocess data

**Features**:
- Remove duplicates
- Handle null values
- Normalize numeric columns
- Multiple normalization methods

**Key Methods**:
- `remove_duplicates()` - Remove duplicate rows
- `remove_nulls()` - Remove rows with nulls
- `normalize_numeric()` - Normalize columns
- `clean()` - Full cleaning pipeline

### 4. FeatureEngineer
**Responsibility**: Create and engineer features

**Features**:
- Feature scaling (standard, minmax)
- Feature selection
- Interaction features
- Variance-based selection

**Key Methods**:
- `scale_features()` - Scale numeric features
- `select_features()` - Select important features
- `create_interaction_features()` - Create interactions

### 5. DataPipeline
**Responsibility**: Orchestrate all processors

**Features**:
- Configurable pipeline
- Error handling
- Performance tracking
- Logging

**Key Methods**:
- `execute()` - Run pipeline on file
- Returns `PipelineResult` with metrics

## Data Flow

```
Input File
    ↓
[Load] → DataFrame
    ↓
[Validate] → Valid records + Errors
    ↓
[Clean] → Cleaned DataFrame
    ↓
[Engineer] → Features DataFrame
    ↓
Output/Serving
```

## Design Decisions

### 1. Modular Architecture
**Why**: Each processor has single responsibility, easy to test and extend

### 2. Pydantic for Validation
**Why**: Type-safe, automatic validation, helpful error messages

### 3. Caching Strategy
**Why**: Improves performance for repeated loads, transparent to user

### 4. Structured Logging
**Why**: Better debugging, production monitoring, context tracking

### 5. Type Hints Throughout
**Why**: Catch errors early, better IDE support, self-documenting code

## Module Responsibilities

| Module | Responsibility |
|--------|-----------------|
| `config.py` | Application settings |
| `logger.py` | Structured logging |
| `exceptions.py` | Custom exceptions |
| `models.py` | Pydantic data models |
| `processors/loader.py` | Data loading |
| `processors/validator.py` | Data validation |
| `processors/cleaner.py` | Data cleaning |
| `processors/feature_eng.py` | Feature engineering |
| `core/pipeline.py` | Pipeline orchestration |

## Key Classes

### DataLoader
```python
class DataLoader:
    def load_csv(file_path, delimiter=None, encoding=None) -> pd.DataFrame
    def load_json(file_path) -> pd.DataFrame
    def load_auto(file_path) -> pd.DataFrame
    def save_csv(df, file_path) -> None
    def save_json(df, file_path) -> None
```

### DataValidator
```python
class DataValidator:
    def validate_record(data) -> DataRecord
    def validate_dataframe(df) -> tuple[list, list]
    def validate_schema(df, columns) -> bool
```

### DataCleaner
```python
class DataCleaner:
    def remove_duplicates(df) -> pd.DataFrame
    def remove_nulls(df) -> pd.DataFrame
    def normalize_numeric(df, column, method) -> pd.DataFrame
    def clean(df) -> pd.DataFrame
```

### DataPipeline
```python
class DataPipeline:
    def __init__(config: PipelineConfig)
    def execute(file_path) -> PipelineResult
```

## Error Handling Strategy

```
User Input
    ↓
[Validation] → DataLoadError
    ↓
[Processing] → ValidationError, ProcessingError
    ↓
[Pipeline] → PipelineError
    ↓
[Logging] → Structured error logs
    ↓
[User] → Helpful error message
```

## Async/Await Support

Currently synchronous, but designed for async:
- All I/O operations can be made async
- No blocking operations in core logic
- Ready for async/await migration

## Future Roadmap

### Phase 1 (Current)
- ✅ CSV/JSON loading
- ✅ Basic validation
- ✅ Data cleaning
- ✅ Feature engineering

### Phase 2
- [ ] Async/await support
- [ ] Streaming for large files
- [ ] Parquet format support
- [ ] Excel format support

### Phase 3
- [ ] Database connections
- [ ] Remote file loading (S3, HTTP)
- [ ] Real-time data pipelines
- [ ] ML model integration

### Phase 4
- [ ] Distributed processing
- [ ] GPU acceleration
- [ ] Advanced feature engineering
- [ ] AutoML integration

---

**Last Updated**: January 15, 2026
