# Contributing

We welcome contributions to the Student Performance Analytics Pipeline! This document outlines the process for contributing to this project.

## Development Setup

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/student-analytics.git`
3. Create a virtual environment: `python -m venv .venv`
4. Activate the environment: `source .venv/bin/activate` (Linux/Mac) or `.venv\Scripts\activate` (Windows)
5. Install dependencies: `pip install -r requirements.txt`
6. Install in development mode: `pip install -e .`

## Testing

- Run the full test suite: `python -m pytest`
- Run with coverage: `python -m pytest --cov=student_analytics`
- Run specific tests: `python -m pytest tests/test_specific_module.py`

## Code Style

- Follow PEP 8 style guidelines
- Use type hints where appropriate
- Write docstrings for all public functions and classes
- Keep functions small and focused on a single responsibility

## Pull Request Process

1. Create a feature branch from `main`: `git checkout -b feature/your-feature-name`
2. Make your changes and ensure tests pass
3. Update documentation if needed
4. Commit your changes with clear, descriptive messages
5. Push to your fork and create a pull request
6. Wait for review and address any feedback

## Commit Message Guidelines

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests liberally after the first line

## Reporting Issues

- Use the GitHub issue tracker
- Include detailed steps to reproduce the issue
- Include your environment details (Python version, OS, etc.)
- Include any relevant error messages or stack traces

## Code of Conduct

This project follows a code of conduct to ensure a welcoming environment for all contributors. By participating, you agree to:

- Be respectful and inclusive
- Focus on constructive feedback
- Accept responsibility for mistakes
- Show empathy towards other contributors
- Help create a positive community
