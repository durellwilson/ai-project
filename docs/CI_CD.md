# CI/CD Pipeline Documentation

## Overview

The AI Data Pipeline project uses GitHub Actions for continuous integration, testing, security scanning, and automated releases.

## Workflows

### 1. Python CI (`.github/workflows/python-ci.yml`)

**Triggers:**
- Push to `main` or `develop` branches
- Pull requests to `main` or `develop`
- Manual dispatch (`workflow_dispatch`)

**Jobs:**

#### Lint & Code Quality
- **Python Version:** 3.12
- **Steps:**
  - Install dependencies from `pyproject.toml`
  - Run Ruff linting
  - Check code formatting with Ruff
  - Type check with Pyright
- **Fails if:** Any linting or type errors found

#### Test Matrix
- **Python Versions:** 3.11, 3.12, 3.13
- **Steps:**
  - Install dependencies
  - Run pytest with coverage
  - Generate coverage XML
  - Upload to Codecov
- **Fails if:** Coverage < 80%

#### Security Scan
- **Steps:**
  - Run Bandit (security vulnerabilities)
  - Run pip-audit (dependency vulnerabilities)
  - Generate SBOM (Software Bill of Materials)
- **Artifacts:** Bandit report

#### Build Distribution
- **Steps:**
  - Install build tools
  - Build wheel and sdist
  - Validate package metadata
- **Artifacts:** Python distributions

#### Status Check
- Verifies all jobs passed
- Fails if any critical job failed

### 2. Security Scanning (`.github/workflows/python-security.yml`)

**Triggers:**
- Push to `main` or `develop`
- Pull requests to `main` or `develop`
- Daily schedule (2 AM UTC)
- Manual dispatch

**Jobs:**

#### CodeQL Analysis
- Analyzes code for security vulnerabilities
- Generates security alerts
- Supports Python language

#### Dependency Scanning
- Runs pip-audit for dependency vulnerabilities
- Runs Safety check for known vulnerabilities
- Generates JSON reports

#### Secret Scanning
- Uses TruffleHog to detect secrets
- Scans entire repository history
- Only reports verified secrets

#### SBOM Generation
- Generates Software Bill of Materials
- Uses CycloneDX format
- Tracks all dependencies

### 3. Release to PyPI (`.github/workflows/python-release.yml`)

**Triggers:**
- Tag push matching `v*.*.*` pattern (e.g., `v1.0.0`)
- Manual dispatch

**Jobs:**

#### Verify CI
- Runs full CI pipeline
- Ensures all tests pass
- Verifies code quality

#### Build Distributions
- Builds wheel and sdist
- Validates package metadata
- Stores artifacts

#### Publish to PyPI
- Publishes to official PyPI repository
- Requires `PYPI_API_TOKEN` secret
- Uses trusted publishing

#### Create GitHub Release
- Generates changelog from commits
- Creates GitHub release with notes
- Attaches distribution files

#### Publish to GitHub Packages
- Publishes to GitHub Packages registry
- Alternative distribution channel
- Uses GitHub token

## Setup Instructions

### 1. Configure Secrets

Add these secrets to your GitHub repository settings:

#### PyPI Token
```
Name: PYPI_API_TOKEN
Value: <your-pypi-token>
```

Get token from: https://pypi.org/manage/account/tokens/

#### Codecov Token (Optional)
```
Name: CODECOV_TOKEN
Value: <your-codecov-token>
```

### 2. Configure Environments

Create a `pypi` environment in repository settings:
- Settings → Environments → New environment
- Name: `pypi`
- Add deployment branch restrictions if desired

### 3. Enable Required Checks

In repository settings:
- Settings → Branches → Branch protection rules
- Require status checks to pass:
  - `lint`
  - `test (Python 3.12)`
  - `build`

## Usage

### Running CI Manually

```bash
# Trigger CI workflow
gh workflow run python-ci.yml

# Trigger security scan
gh workflow run python-security.yml
```

### Creating a Release

```bash
# Create and push tag
git tag v1.0.0
git push origin v1.0.0

# Or create via GitHub UI
# Releases → Draft a new release → Choose tag
```

### Monitoring Workflows

```bash
# View workflow runs
gh run list

# View specific workflow
gh run view <run-id>

# View logs
gh run view <run-id> --log
```

## Caching Strategy

### pip Cache
- Caches pip packages between runs
- Reduces installation time
- Automatically managed by `actions/setup-python`

### Pre-commit Cache
- Caches pre-commit hooks
- Speeds up linting

## Status Badges

Add to README.md:

```markdown
[![Python CI](https://github.com/YOUR_ORG/ai-project/actions/workflows/python-ci.yml/badge.svg)](https://github.com/YOUR_ORG/ai-project/actions/workflows/python-ci.yml)
[![Security Scanning](https://github.com/YOUR_ORG/ai-project/actions/workflows/python-security.yml/badge.svg)](https://github.com/YOUR_ORG/ai-project/actions/workflows/python-security.yml)
[![codecov](https://codecov.io/gh/YOUR_ORG/ai-project/branch/main/graph/badge.svg)](https://codecov.io/gh/YOUR_ORG/ai-project)
```

## Troubleshooting

### Tests Failing

1. Check test output in workflow logs
2. Run tests locally: `pytest -v`
3. Check Python version compatibility
4. Verify dependencies: `pip install -e ".[dev]"`

### Linting Failures

1. Run locally: `ruff check src tests`
2. Auto-fix: `ruff check --fix src tests`
3. Format: `black src tests`

### Type Checking Failures

1. Run locally: `pyright src`
2. Check type hints in code
3. Review Pyright configuration in `pyproject.toml`

### Coverage Below 80%

1. Run coverage locally: `pytest --cov`
2. View coverage report: `open htmlcov/index.html`
3. Add tests for uncovered code
4. Check coverage requirements in `pyproject.toml`

### Release Failures

1. Verify tag format: `v*.*.*`
2. Check PyPI token is valid
3. Verify package metadata: `twine check dist/*`
4. Check for duplicate version on PyPI

## Best Practices

### Commit Messages
Use Conventional Commits:
```
feat: add new feature
fix: fix bug
docs: update documentation
test: add tests
refactor: refactor code
perf: improve performance
chore: update dependencies
```

### Branch Protection
- Require PR reviews
- Require status checks to pass
- Require branches to be up to date
- Dismiss stale PR approvals

### Versioning
Use Semantic Versioning:
- `MAJOR.MINOR.PATCH`
- `v1.0.0` for releases
- `v1.0.0-alpha` for pre-releases

### Testing
- Write tests first (TDD)
- Maintain 80%+ coverage
- Test error cases
- Test edge cases

## Performance Optimization

### Reduce Workflow Time

1. **Use Matrix Strategy**
   - Test multiple Python versions in parallel
   - Reduces total time

2. **Cache Dependencies**
   - pip cache enabled by default
   - Reduces installation time

3. **Fail Fast**
   - Lint before tests
   - Stop on first failure

4. **Concurrency**
   - Cancel previous runs on new push
   - Saves resources

## Security Considerations

### Secrets Management
- Never commit secrets
- Use GitHub Secrets
- Rotate tokens regularly
- Use least privilege tokens

### Dependency Security
- Run pip-audit regularly
- Update dependencies promptly
- Review security advisories
- Use SBOM for tracking

### Code Security
- Enable CodeQL scanning
- Review security alerts
- Fix vulnerabilities promptly
- Use secret scanning

## Monitoring & Alerts

### GitHub Notifications
- Watch repository for workflow failures
- Enable email notifications
- Set up branch protection rules

### Codecov Integration
- Automatic coverage reports
- Coverage trend tracking
- Pull request comments

### Security Alerts
- GitHub Security tab
- Dependabot alerts
- CodeQL alerts

## Maintenance

### Regular Tasks
- Update dependencies monthly
- Review and update workflows
- Check for deprecated actions
- Monitor security advisories

### Quarterly Review
- Analyze workflow performance
- Review test coverage trends
- Update Python versions
- Audit security settings

## References

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Python Packaging Guide](https://packaging.python.org/)
- [PyPI Publishing](https://packaging.python.org/guides/publishing-package-distribution-releases-using-github-actions-and-codecov/)
- [Semantic Versioning](https://semver.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
