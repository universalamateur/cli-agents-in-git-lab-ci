# SubComponentA: API Validation Service

## Overview
SubComponentA provides comprehensive API validation and health checking capabilities for the DevSecOps demo application. It demonstrates automated testing, performance monitoring, and CI/CD integration patterns.

## Features
- **Health Checks**: Validates all application endpoints
- **NATO Transformation Testing**: Specific validation for NATO phonetic conversion
- **Performance Monitoring**: Response time analysis and thresholds
- **CI/CD Integration**: JSON artifact generation for GitLab pipeline analysis
- **Configurable Base URLs**: Supports testing different environments

## Usage

### Basic Usage
```bash
# Test local application
python api_validator.py

# Test specific URL
python api_validator.py http://staging.example.com

# Install dependencies first
pip install -r requirements.txt
```

### CI/CD Integration
This component is designed to run in GitLab CI pipelines:

```yaml
api-validation-job:
  stage: api-validation
  image: python:3.11
  script:
    - cd SubComponentA
    - pip install -r requirements.txt
    - python api_validator.py $API_BASE_URL
  artifacts:
    paths:
      - SubComponentA/api_validation_results.json
    expire_in: 1 week
```

## Output
The service generates `api_validation_results.json` containing:
- Health check results for all endpoints
- NATO transformation test results
- Performance metrics and response times
- Overall validation summary and status

## Exit Codes
- `0`: All validations passed successfully
- `1`: Critical issues detected (health status CRITICAL)

## Dependencies
- `requests==2.31.0`: HTTP client for API testing

## Demo Value
This component showcases:
- Automated API testing patterns
- Performance monitoring integration
- CI/CD pipeline artifact generation
- Real-world validation scenarios for GitLab Duo analysis