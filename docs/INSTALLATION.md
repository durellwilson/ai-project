# Installation Guide

## System Requirements

- **Python**: 3.11, 3.12, or 3.13
- **OS**: macOS, Linux, or Windows
- **RAM**: 2GB minimum (4GB recommended)
- **Disk**: 500MB for installation and dependencies

## Quick Install

### Using pip
```bash
pip install ai-project
```

### From Source
```bash
git clone https://github.com/YOUR_ORG/ai-project.git
cd ai-project
pip install -e .
```

### Development Installation
```bash
git clone https://github.com/YOUR_ORG/ai-project.git
cd ai-project
pip install -e ".[dev]"
```

## Virtual Environment Setup

### Using venv
```bash
# Create virtual environment
python3.12 -m venv venv

# Activate (macOS/Linux)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install package
pip install -e ".[dev]"
```

### Using conda
```bash
# Create environment
conda create -n ai-project python=3.12

# Activate
conda activate ai-project

# Install
pip install -e ".[dev]"
```

## Automated Setup (macOS)

```bash
./scripts/setup-dev.sh
```

This script:
- Creates virtual environment
- Installs dependencies
- Sets up pre-commit hooks
- Creates data directories
- Runs initial tests

## Dependency Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'pandas'`
**Solution**: Install dependencies
```bash
pip install -e ".[dev]"
```

### Issue: `pip: command not found`
**Solution**: Use python -m pip
```bash
python -m pip install -e ".[dev]"
```

### Issue: Permission denied
**Solution**: Use virtual environment
```bash
python3.12 -m venv venv
source venv/bin/activate
pip install -e ".[dev]"
```

### Issue: Conflicting dependencies
**Solution**: Fresh install
```bash
pip cache purge
pip install -e ".[dev]" --force-reinstall
```

## Verification

### Verify Installation
```bash
# Check Python version
python --version

# Check package installed
python -c "import ai_project; print(ai_project.__version__)"

# Run tests
pytest --version
pytest tests/ -v
```

### Test CLI
```bash
ai-project info
ai-project validate data/sample.csv
```

## Platform-Specific Notes

### macOS
- Use Homebrew for Python: `brew install python@3.12`
- Use pyenv for version management: `brew install pyenv`

### Linux
- Ubuntu: `sudo apt-get install python3.12 python3.12-venv`
- Fedora: `sudo dnf install python3.12`

### Windows
- Download from [python.org](https://www.python.org/downloads/)
- Use Windows Subsystem for Linux (WSL) for better compatibility

## Next Steps

1. ✅ Verify installation: `pytest`
2. 📖 Read [Development Guide](DEVELOPMENT.md)
3. 🧪 Check [Testing Guide](TESTING.md)
4. 🚀 Try [Quick Start](../README.md#quick-start)

---

**Last Updated**: January 15, 2026
