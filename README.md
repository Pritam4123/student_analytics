# Student Performance Analytics Pipeline

[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://img.shields.io/badge/tests-126%20passed-brightgreen.svg)](https://github.com/Pritam4123/student_analytics/actions)
[![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen.svg)](https://github.com/Pritam4123/student_analytics)

A modular, production-ready Python pipeline that ingests student performance data from PostgreSQL, computes metrics, detects anomalies, and exports actionable JSON reports.

## About

The Student Performance Analytics Pipeline is a robust, scalable solution designed to analyze educational data efficiently. It seamlessly integrates with PostgreSQL databases to extract student performance records, applies advanced statistical methods for metric calculation, anomaly detection, and segmentation, and produces structured JSON reports. Built with a focus on reliability, modularity, and ease of use, the pipeline incorporates comprehensive error handling, configurable logging, and a user-friendly command-line interface. This tool empowers educators and administrators to gain actionable insights from data, supporting data-driven decision-making in academic environments.

### Key Objectives
- Automate the extraction and analysis of student performance data.
- Provide accurate metrics and anomaly detection to identify trends and outliers.
- Ensure data integrity through validation and quality checks.
- Deliver exportable reports for integration with visualization tools or further processing.

## Author

Pritam Dutta <duttapritam752@gmail.com>

## Features

- **Reliable Data Ingestion**: Secure connection to PostgreSQL databases with robust error handling
- **Advanced Analytics**: Metric computation, student segmentation, and correlation analysis
- **Anomaly Detection**: Statistical and rule-based detection of performance irregularities
- **Flexible Configuration**: Environment-based configuration for database connections and thresholds
- **CLI Interface**: Lightweight command-line interface with multiple execution modes
- **Comprehensive Testing**: 100% test coverage with pytest framework
- **Production Ready**: Modular architecture with proper error handling and logging

## Tech Stack

- **Python**: 3.10+
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Data Processing**: pandas for efficient data manipulation
- **Testing**: pytest with coverage reporting
- **CLI**: argparse for command-line interface
- **Logging**: Python logging module with structured output

## Quick Start

### Prerequisites

- Python 3.10 or higher
- PostgreSQL database
- Virtual environment (recommended)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Pritam4123/student_analytics.git
   cd student_analytics
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install the package:**
   ```bash
   pip install -e .
   ```

### Configuration

Set up your database connection using environment variables:

```bash
export DB_HOST=localhost
export DB_DATABASE=student_analytics_db
export DB_USER=postgres
export DB_PASSWORD=your_password
```

Or create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_DATABASE=student_analytics_db
DB_USER=postgres
DB_PASSWORD=your_password
```

### Usage

Run the analytics pipeline:

```bash
# Compute and display metrics
student-analytics --mode metrics

# Generate student segments
student-analytics --mode segment

# Detect anomalies
student-analytics --mode anomaly

# Run full pipeline with export
student-analytics --mode full --export
```

## CLI Reference

```
usage: student-analytics [-h] [--mode {metrics,segment,anomaly,full}] [--export]

Student Performance Analytics Pipeline

options:
  -h, --help            show this help message and exit
  --mode {metrics,segment,anomaly,full}
                        Pipeline execution mode
  --export              Export results to JSON file
```

## Project Structure

```
student_analytics/
├── analytics/          # Core analytics modules
│   ├── data_validation.py    # Data loading and validation
│   ├── performance_analysis.py  # Metrics and anomaly detection
│   ├── reporting.py           # JSON export functionality
│   ├── validation.py          # Data quality checks
│   └── insights.py            # Insight generation
├── config/             # Configuration management
│   └── settings.py     # Database and threshold settings
├── db/                 # Database utilities
│   ├── connection.py   # Database connection handling
│   ├── queries.py      # SQL query definitions
│   └── sql.sql         # Database schema
├── utils/              # Utility modules
│   ├── errors.py       # Custom exception classes
│   └── logger.py       # Logging configuration
└── main.py             # CLI entry point
```

## Testing

Run the comprehensive test suite:

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=student_analytics --cov-report=html

# Run specific test file
pytest tests/test_performance_analysis.py
```

## Development

### Setting up Development Environment

1. Follow installation steps above
2. Install development dependencies:
   ```bash
   pip install -r requirements-dev.txt  # if available
   ```

### Code Quality

- Follow PEP 8 style guidelines
- Use type hints for function parameters and return values
- Write comprehensive docstrings
- Maintain 100% test coverage

### Running Tests

```bash
# Run tests continuously during development
pytest --watch

# Run tests with detailed output
pytest -v

# Generate coverage report
pytest --cov=student_analytics --cov-report=term-missing
```

## Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details on:

- Setting up your development environment
- Code style guidelines
- Testing requirements
- Pull request process

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for a list of changes and version history.

## Support

- **Issues**: [GitHub Issues](https://github.com/Pritam4123/student_analytics/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Pritam4123/student_analytics/discussions)
- **Documentation**: See inline code documentation and docstrings

## Roadmap

- [ ] Web dashboard for visualization
- [ ] Additional anomaly detection algorithms
- [ ] REST API endpoints
- [ ] Docker containerization
- [ ] CI/CD pipeline integration

