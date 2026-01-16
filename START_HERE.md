# 🚀 START HERE - AI Project Scaffold

Welcome! This is a **production-ready Python 3.12 AI data pipeline** scaffold built with test-driven development (TDD) principles.

## ⚡ Quick Start (5 minutes)

### 1. Setup Environment
```bash
cd /Users/rellonaut/Projects/KIRO

# Automated setup (recommended)
./scripts/setup-dev.sh

# Or manual setup
python3.12 -m venv venv
source venv/bin/activate
pip install -e ".[dev]"
```

### 2. Verify Installation
```bash
# Run tests
pytest

# Check CLI
ai-project info
```

### 3. Start Developing
```bash
# Run all quality checks
make quality

# Or individual commands
pytest                  # Run tests
black src tests        # Format code
ruff check src tests   # Lint code
pyright src            # Type check
```

## 📚 Documentation Map

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [README.md](README.md) | Project overview | 5 min |
| [docs/INSTALLATION.md](docs/INSTALLATION.md) | Setup guide | 10 min |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | System design | 15 min |
| [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) | Dev workflow | 10 min |
| [docs/TESTING.md](docs/TESTING.md) | TDD philosophy | 15 min |
| [docs/API.md](docs/API.md) | API reference | 20 min |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Contribution guide | 5 min |

## 🎯 Project Structure

```
src/ai_project/              # Source code
├── config.py               # Settings management
├── logger.py               # Structured logging
├── exceptions.py           # Custom exceptions
├── models.py               # Data models
├── processors/             # Data processors
│   ├── loader.py          # Load CSV/JSON
│   ├── validator.py       # Validate data
│   ├── cleaner.py         # Clean data
│   └── feature_eng.py     # Engineer features
└── core/
    └── pipeline.py        # Orchestrator

tests/                       # Test suite
├── unit/                   # Unit tests
├── integration/            # Integration tests
└── fixtures/               # Test data

docs/                        # Documentation
├── INSTALLATION.md
├── DEVELOPMENT.md
├── TESTING.md
├── ARCHITECTURE.md
└── API.md
```

## 🔧 Common Commands

### Development
```bash
make install                # Install dependencies
make test                   # Run tests
make format                 # Format code
make lint                   # Lint code
make type-check             # Type check
make quality                # All checks
make clean                  # Clean artifacts
```

### Testing
```bash
pytest                      # All tests
pytest -m unit             # Unit tests only
pytest -m integration      # Integration tests only
pytest --cov               # With coverage
pytest -v                  # Verbose
pytest -s                  # Show output
```

### CLI
```bash
ai-project process data.csv --output output.csv
ai-project validate data.csv
ai-project info
```

## 📊 Project Stats

- **50+** files
- **37** Python modules
- **10** documentation files
- **636+** lines of code
- **80%+** test coverage target
- **100%** type hints
- **Python 3.12+** required

## ✨ Key Features

✅ Type hints throughout (PEP 484)  
✅ Google-style docstrings  
✅ Pydantic v2 validation  
✅ Structured logging  
✅ Custom exception hierarchy  
✅ Comprehensive test suite  
✅ CI/CD with GitHub Actions  
✅ Pre-commit hooks  
✅ Development automation  
✅ Complete documentation  

## 🎓 Learning Path

### Day 1: Setup & Overview
1. Read [README.md](README.md)
2. Run `./scripts/setup-dev.sh`
3. Review [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

### Day 2: Development
1. Read [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md)
2. Explore source code in `src/ai_project/`
3. Run `pytest -v` to see tests

### Day 3: Testing
1. Read [docs/TESTING.md](docs/TESTING.md)
2. Review test files in `tests/`
3. Write a simple test

### Day 4: Deep Dive
1. Read [docs/API.md](docs/API.md)
2. Study processor modules
3. Understand pipeline orchestration

### Day 5: Contributing
1. Read [CONTRIBUTING.md](CONTRIBUTING.md)
2. Create a feature branch
3. Write tests first (TDD)
4. Submit PR

## 🚦 Development Workflow

```
1. Create branch
   git checkout -b feat/feature-name

2. Write failing test
   pytest tests/unit/test_new.py

3. Write code to pass test
   # Implement feature

4. Run all checks
   make quality

5. Commit
   git commit -m "feat: add feature"

6. Push and PR
   git push origin feat/feature-name
```

## 🐛 Troubleshooting

### Python Version Issues
```bash
python --version              # Check version
pyenv install 3.12.0         # Install 3.12
pyenv local 3.12.0           # Use 3.12
```

### Import Errors
```bash
pip install -e .             # Reinstall package
echo $PYTHONPATH              # Check path
```

### Test Failures
```bash
pytest -v -s                 # Verbose with output
pytest --pdb                 # Debug mode
```

## 📞 Need Help?

1. **Setup Issues**: See [docs/INSTALLATION.md](docs/INSTALLATION.md)
2. **Development Questions**: Check [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md)
3. **Testing Help**: Read [docs/TESTING.md](docs/TESTING.md)
4. **API Questions**: Review [docs/API.md](docs/API.md)
5. **Architecture**: Study [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

## 🎯 Next Steps

1. ✅ Run `./scripts/setup-dev.sh`
2. ✅ Run `pytest --cov` to verify
3. ✅ Read [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
4. ✅ Explore `src/ai_project/` code
5. ✅ Write your first test!

## 📋 Checklist

- [ ] Environment setup complete
- [ ] Tests passing (`pytest`)
- [ ] Code quality passing (`make quality`)
- [ ] Read ARCHITECTURE.md
- [ ] Read DEVELOPMENT.md
- [ ] Read TESTING.md
- [ ] Explored source code
- [ ] Ready to develop!

---

**Status**: ✅ Production-Ready  
**Python**: 3.12+  
**Last Updated**: 2026-01-15  
**Location**: `/Users/rellonaut/Projects/KIRO`

**Happy coding! 🚀**
