# Project Structure Summary

## Complete File Listing

### Configuration Files
```
.env.example                    # Environment variables template
.gitignore                      # Git ignore rules
.python-version                 # Python 3.12 specification
.pre-commit-config.yaml         # Pre-commit hooks configuration
pyproject.toml                  # Modern Python packaging (PEP 517/518)
pytest.ini                      # Pytest configuration
Makefile                        # Make commands for development
tasks.py                        # Invoke task definitions
```

### Source Code (`src/ai_project/`)
```
__init__.py                     # Package initialization
__main__.py                     # CLI entry point (Typer)
config.py                       # Pydantic Settings configuration
logger.py                       # Structured logging with structlog
exceptions.py                   # Custom exception hierarchy
models.py                       # Pydantic data models

processors/
├── __init__.py
├── loader.py                   # CSV/JSON data loading
├── validator.py                # Schema validation
├── cleaner.py                  # Data cleaning & preprocessing
└── feature_eng.py              # Feature engineering

core/
├── __init__.py
├── models.py                   # PipelineConfig, PipelineResult
└── pipeline.py                 # Main pipeline orchestrator
```

### Tests (`tests/`)
```
__init__.py
conftest.py                     # Pytest fixtures and configuration

unit/
├── __init__.py
├── test_config.py              # Configuration tests
├── processors/
│   ├── __init__.py
│   ├── test_loader.py
│   ├── test_validator.py
│   ├── test_cleaner.py
│   └── test_feature_eng.py
└── core/
    ├── __init__.py
    └── test_pipeline.py

integration/
├── __init__.py
└── test_pipeline_flow.py       # End-to-end pipeline tests

fixtures/
├── __init__.py
├── sample_data.py              # Test data factories
└── test_data/
    └── sample.csv              # Sample test data
```

### Documentation (`docs/`)
```
INSTALLATION.md                 # Setup and installation guide
DEVELOPMENT.md                  # Development workflow
TESTING.md                      # TDD philosophy and testing guide
ARCHITECTURE.md                 # System design and architecture
API.md                          # API reference documentation
```

### Root Documentation
```
README.md                       # Quick start guide
CONTRIBUTING.md                 # Contribution guidelines
PROJECT_STRUCTURE.md            # This file
```

### Automation
```
scripts/
└── setup-dev.sh                # macOS development setup script

.github/workflows/
└── tests.yml                   # GitHub Actions CI/CD pipeline
```

## Key Statistics

- **Total Files**: 50+
- **Python Modules**: 20+
- **Test Files**: 10+
- **Documentation Files**: 8+
- **Configuration Files**: 8+

## Architecture Layers

### 1. Configuration Layer
- `config.py` - Settings management
- `logger.py` - Logging setup
- `.env.example` - Environment template

### 2. Data Models Layer
- `models.py` - Pydantic validation models
- `core/models.py` - Pipeline models

### 3. Processing Layer
- `processors/loader.py` - Data ingestion
- `processors/validator.py` - Validation
- `processors/cleaner.py` - Cleaning
- `processors/feature_eng.py` - Feature engineering

### 4. Orchestration Layer
- `core/pipeline.py` - Pipeline orchestrator

### 5. Interface Layer
- `__main__.py` - CLI interface

### 6. Testing Layer
- `tests/unit/` - Unit tests
- `tests/integration/` - Integration tests
- `tests/fixtures/` - Test data

## Development Workflow

### Quick Start
```bash
# Setup
./scripts/setup-dev.sh

# Or manually
python3.12 -m venv venv
source venv/bin/activate
pip install -e ".[dev]"
```

### Development Commands
```bash
# Using Make
make quality                    # Run all checks
make test                       # Run tests
make format                     # Format code
make lint                       # Lint code
make type-check                 # Type check

# Or using Invoke
invoke quality
invoke test
invoke format
```

### Testing
```bash
pytest                          # All tests
pytest -m unit                  # Unit tests only
pytest -m integration           # Integration tests only
pytest --cov                    # With coverage
```

## Code Quality Standards

- **Type Hints**: 100% coverage (PEP 484)
- **Docstrings**: Google-style on all public functions
- **Test Coverage**: Minimum 80%
- **Linting**: Ruff
- **Formatting**: Black
- **Type Checking**: Pyright (strict mode)
- **Pre-commit Hooks**: Configured and enforced

## Dependencies

### Core
- pydantic>=2.0 - Data validation
- pandas>=2.0 - Data manipulation
- numpy>=1.24 - Numerical computing
- typer>=0.9 - CLI framework
- structlog>=23.0 - Structured logging
- python-dotenv>=1.0 - Environment variables

### Development
- pytest>=7.4 - Testing framework
- pytest-cov>=4.1 - Coverage reporting
- pytest-asyncio>=0.21 - Async testing
- pytest-mock>=3.11 - Mocking
- black>=23.0 - Code formatting
- ruff>=0.1 - Linting
- pyright>=1.1 - Type checking
- pre-commit>=3.3 - Git hooks
- invoke>=2.2 - Task automation

## Conventional Commits

All commits follow conventional commit format:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation
- `test:` - Test changes
- `refactor:` - Code refactoring
- `perf:` - Performance improvement
- `chore:` - Maintenance

## CI/CD Pipeline

GitHub Actions workflow runs on:
- Push to main/develop
- Pull requests
- Automated checks:
  - Linting (ruff)
  - Type checking (pyright)
  - Formatting (black)
  - Tests with coverage
  - Coverage upload to Codecov

## Next Steps

1. **Setup**: Run `./scripts/setup-dev.sh`
2. **Read**: Check `docs/INSTALLATION.md`
3. **Develop**: Follow `docs/DEVELOPMENT.md`
4. **Test**: Review `docs/TESTING.md`
5. **Contribute**: See `CONTRIBUTING.md`

## File Purposes Quick Reference

| File | Purpose |
|------|---------|
| `pyproject.toml` | Project metadata and dependencies |
| `pytest.ini` | Test configuration |
| `.pre-commit-config.yaml` | Git hooks for code quality |
| `config.py` | Application settings |
| `logger.py` | Logging setup |
| `exceptions.py` | Custom exceptions |
| `models.py` | Data validation models |
| `processors/` | Data processing modules |
| `core/pipeline.py` | Main orchestrator |
| `tests/` | Test suite |
| `docs/` | Documentation |
| `scripts/` | Automation scripts |
| `.github/workflows/` | CI/CD configuration |

---

**Project**: AI Data Pipeline  
**Python**: 3.12+  
**Status**: Production-Ready  
**Last Updated**: 2026-01-15
