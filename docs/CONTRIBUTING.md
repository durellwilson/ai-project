# Contributing Guide

## Code of Conduct

Be respectful, inclusive, and professional. We're all here to learn and build something great together.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/ai-project.git`
3. Create feature branch: `git checkout -b feat/your-feature`
4. Follow development workflow below

## Development Workflow

### 1. Write Tests First (TDD)
```python
# tests/unit/test_your_feature.py
import pytest

def test_your_feature():
    """Test your feature."""
    # Arrange
    data = {"id": 1, "value": 10}
    
    # Act
    result = your_function(data)
    
    # Assert
    assert result == expected_value
```

### 2. Run Test (Should Fail)
```bash
pytest tests/unit/test_your_feature.py
# FAILED - Feature not implemented yet
```

### 3. Implement Feature
```python
# src/ai_project/your_module.py
def your_function(data):
    """Your feature implementation."""
    return data["value"] * 2
```

### 4. Run Test (Should Pass)
```bash
pytest tests/unit/test_your_feature.py
# PASSED
```

### 5. Run Quality Checks
```bash
make quality
# or
black src tests
ruff check src tests --fix
pyright src
pytest --cov
```

### 6. Commit with Conventional Commits
```bash
git add .
git commit -m "feat: add your feature"
```

## Commit Message Format

Use Conventional Commits:

```
feat: add new feature
fix: fix bug in module
docs: update documentation
test: add tests for feature
refactor: refactor code structure
perf: improve performance
chore: update dependencies
```

### Examples
```bash
git commit -m "feat: add data validation"
git commit -m "fix: handle null values in cleaner"
git commit -m "docs: update API reference"
git commit -m "test: add edge case tests"
```

## Pull Request Process

### 1. Push Your Branch
```bash
git push origin feat/your-feature
```

### 2. Create Pull Request
- Go to GitHub repository
- Click "New Pull Request"
- Select your branch
- Fill in PR template

### 3. PR Description Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests added
- [ ] Integration tests added
- [ ] All tests passing
- [ ] Coverage maintained (80%+)

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex logic
- [ ] Documentation updated
- [ ] No new warnings generated
```

## Code Review Expectations

### What We Look For
- ✅ Tests written first (TDD)
- ✅ All tests passing
- ✅ Code quality checks passing
- ✅ Type hints on all functions
- ✅ Docstrings (Google style)
- ✅ No hardcoded values
- ✅ Error handling
- ✅ Logging where appropriate

### Review Process
1. Automated checks run (CI/CD)
2. Code review by maintainers
3. Address feedback
4. Approval and merge

## Testing Requirements

### Before Creating PR
```bash
# Run all tests
pytest

# Check coverage
pytest --cov=src/ai_project --cov-fail-under=80

# Run quality checks
make quality

# Run security checks
bandit -r src
pip-audit
```

### Test Coverage
- Minimum 80% coverage required
- All public functions must have tests
- Test error cases
- Test edge cases

### Test Types
- **Unit Tests**: Test individual functions
- **Integration Tests**: Test components together
- **Performance Tests**: Test with large datasets

## Documentation Requirements

### Code Documentation
- Docstrings on all public functions (Google style)
- Type hints on all parameters and returns
- Comments explaining complex logic
- Examples in docstrings

### Project Documentation
- Update README.md if needed
- Update relevant docs/ files
- Add examples if new feature
- Update API reference

## Areas for Contribution

### Code
- Bug fixes
- New features
- Performance improvements
- Code refactoring

### Documentation
- Typo fixes
- Clarifications
- New examples
- Translations

### Testing
- Additional test cases
- Edge case coverage
- Performance tests
- Integration tests

### Infrastructure
- CI/CD improvements
- Dependency updates
- Development tools
- Documentation tools

## Questions?

- 📖 Check [documentation](../docs/)
- 🐛 Search [existing issues](https://github.com/YOUR_ORG/ai-project/issues)
- 💬 Start a [discussion](https://github.com/YOUR_ORG/ai-project/discussions)
- 📧 Email: support@example.com

## Recognition

Contributors are recognized in:
- CONTRIBUTORS.md file
- GitHub contributors page
- Release notes

Thank you for contributing! 🎉

---

**Last Updated**: January 15, 2026
