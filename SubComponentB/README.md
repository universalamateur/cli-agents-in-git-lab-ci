# SubComponentB: Data Processing Service

## Overview
SubComponentB provides comprehensive data analysis, quality validation, and performance metrics for the DevSecOps demo application. It demonstrates data pipeline patterns, quality assessment, and automated reporting.

## Features
- **Text Analysis**: Word count, character frequency, pattern detection
- **NATO Pattern Analysis**: Frequency analysis of NATO phonetic conversions
- **Performance Metrics**: Response time analysis with percentiles and scoring
- **Data Quality Validation**: Empty samples, duplicates, encoding issues detection
- **Security Pattern Detection**: SQL injection keywords, XSS patterns, email/phone extraction
- **Comprehensive Reporting**: Quality grades and performance scores

## Usage

### Basic Usage
```bash
# Run data processing analysis
python data_processor.py

# No external dependencies required - uses Python standard library
```

### CI/CD Integration
This component is designed to run in GitLab CI pipelines:

```yaml
data-processing-job:
  stage: data-processing
  image: python:3.11
  script:
    - cd SubComponentB
    - python data_processor.py
  artifacts:
    paths:
      - SubComponentB/data_processing_results.json
    expire_in: 1 week
```

## Analysis Types

### Text Analysis
- Word and character counting
- Most common characters and words
- Email and phone number detection
- Security pattern analysis (SQL injection, XSS)

### NATO Conversion Analysis
- NATO word frequency analysis
- Conversion success rate calculation
- Pattern validation and statistics

### Performance Analysis
- Response time statistics (mean, median, percentiles)
- Performance categorization (EXCELLENT, GOOD, ACCEPTABLE, POOR)
- Threshold-based scoring

### Quality Validation
- Empty and duplicate sample detection
- Character encoding validation
- Quality scoring (0-100) with letter grades (A-F)

## Output
The service generates `data_processing_results.json` containing:
- Text analysis results for all processed samples
- NATO conversion pattern analysis
- Performance metrics and scoring
- Data quality assessment with grades
- Processing summary and timestamps

## Exit Codes
- `0`: Processing completed successfully (quality ≥80%, performance GOOD/EXCELLENT)
- `1`: Critical issues detected (quality <60% or performance POOR)

## Dependencies
- Python standard library only (no external dependencies)

## Demo Value
This component showcases:
- Data quality assessment patterns
- Performance monitoring and scoring
- Automated quality reporting
- Security-aware data processing
- Comprehensive metrics generation for GitLab Duo analysis