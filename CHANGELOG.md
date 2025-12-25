# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial release of Student Performance Analytics Pipeline
- Modular architecture with analytics, validation, and reporting components
- PostgreSQL integration for data ingestion
- Comprehensive test suite with 100% coverage
- CLI interface with multiple modes (metrics, segment, anomaly, full)
- JSON export functionality for reports
- Anomaly detection and segmentation analysis
- Data validation with business rule checks

### Technical Details
- Python 3.14 compatibility
- Dependencies: pandas, SQLAlchemy, pytest, psycopg2-binary
- Configurable thresholds and database connections
- Error handling and logging utilities
