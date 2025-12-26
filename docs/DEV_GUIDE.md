# Linting and Formatting
- Use [flake8](https://flake8.pycqa.org/) for linting (PEP8 compliance)
- Use [black](https://black.readthedocs.io/) for code formatting
- Configure and run with pre-commit hooks (see .pre-commit-config.yaml)

# Testing
- Use [unittest] (built-in) or [pytest] for tests in tests/
- Target: 90%+ code coverage for core logic

# CI/CD
- GitHub Actions pipeline: .github/workflows/ci.yml
- All PRs must pass lint, format, and test checks

# Dev Experience
- Modular src/ structure for easy extension
- Config-driven, no hardcoded secrets
- See docs/ for architecture and contributing
