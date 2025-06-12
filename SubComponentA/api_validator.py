#!/usr/bin/env python3
"""
SubComponentA: API Validation Service

This component validates API endpoints and responses for the main application.
It demonstrates API testing, schema validation, and health checks.
"""

import json
import sys
import requests
import time
from typing import Dict, List, Optional


class APIValidator:
    """
    Validates API endpoints for functionality, performance, and compliance.
    """
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.results = []
        
    def validate_endpoint(self, endpoint: str, method: str = "GET", 
                         expected_status: int = 200, timeout: int = 5) -> Dict:
        """
        Validate a single API endpoint.
        
        Args:
            endpoint: The endpoint path to test
            method: HTTP method to use
            expected_status: Expected HTTP status code
            timeout: Request timeout in seconds
            
        Returns:
            Dictionary with validation results
        """
        test_result = {
            "endpoint": endpoint,
            "method": method,
            "expected_status": expected_status,
            "passed": False,
            "response_time": None,
            "actual_status": None,
            "error": None
        }
        
        try:
            start_time = time.time()
            url = f"{self.base_url}{endpoint}"
            
            if method.upper() == "GET":
                response = requests.get(url, timeout=timeout)
            elif method.upper() == "POST":
                response = requests.post(url, timeout=timeout)
            else:
                raise ValueError(f"Unsupported method: {method}")
                
            test_result["response_time"] = round((time.time() - start_time) * 1000, 2)
            test_result["actual_status"] = response.status_code
            test_result["passed"] = response.status_code == expected_status
            
        except requests.exceptions.RequestException as e:
            test_result["error"] = str(e)
        except Exception as e:
            test_result["error"] = f"Unexpected error: {str(e)}"
            
        self.results.append(test_result)
        return test_result
    
    def validate_nato_transformation(self) -> Dict:
        """
        Test the NATO phonetic alphabet transformation endpoint.
        """
        test_cases = [
            {"input": "hello", "expected_contains": "Hotel Echo Lima Lima Oscar"},
            {"input": "test", "expected_contains": "Tango Echo Sierra Tango"},
            {"input": "abc", "expected_contains": "Alpha Bravo Charlie"}
        ]
        
        results = []
        for case in test_cases:
            try:
                url = f"{self.base_url}/nato-echo/{case['input']}"
                response = requests.get(url, timeout=5)
                
                passed = (response.status_code == 200 and 
                         case['expected_contains'] in response.text)
                
                results.append({
                    "input": case['input'],
                    "passed": passed,
                    "response": response.text[:100] if response.text else None,
                    "status_code": response.status_code
                })
                
            except Exception as e:
                results.append({
                    "input": case['input'],
                    "passed": False,
                    "error": str(e)
                })
        
        return {"nato_transformation_tests": results}
    
    def run_health_checks(self) -> Dict:
        """
        Run comprehensive health checks on the application.
        """
        health_results = {
            "overall_health": "unknown",
            "checks": []
        }
        
        # Define health check endpoints
        endpoints_to_check = [
            {"path": "/", "name": "Homepage"},
            {"path": "/about", "name": "About Page"},
            {"path": "/contact", "name": "Contact Page"},
            {"path": "/transform", "name": "Transform Page"},
            {"path": "/admin-login", "name": "Admin Login"}
        ]
        
        passed_checks = 0
        total_checks = len(endpoints_to_check)
        
        for endpoint in endpoints_to_check:
            result = self.validate_endpoint(endpoint["path"])
            health_results["checks"].append({
                "name": endpoint["name"],
                "endpoint": endpoint["path"],
                "status": "PASS" if result["passed"] else "FAIL",
                "response_time": result["response_time"],
                "error": result.get("error")
            })
            
            if result["passed"]:
                passed_checks += 1
        
        # Determine overall health
        health_percentage = (passed_checks / total_checks) * 100
        if health_percentage >= 90:
            health_results["overall_health"] = "HEALTHY"
        elif health_percentage >= 70:
            health_results["overall_health"] = "WARNING"
        else:
            health_results["overall_health"] = "CRITICAL"
            
        health_results["health_percentage"] = health_percentage
        health_results["passed_checks"] = passed_checks
        health_results["total_checks"] = total_checks
        
        return health_results
    
    def generate_report(self) -> str:
        """
        Generate a comprehensive validation report.
        """
        report = []
        report.append("=" * 60)
        report.append("API VALIDATION REPORT")
        report.append("=" * 60)
        
        if not self.results:
            report.append("No validation tests have been run.")
            return "\n".join(report)
        
        passed_tests = sum(1 for result in self.results if result["passed"])
        total_tests = len(self.results)
        success_rate = (passed_tests / total_tests) * 100 if total_tests > 0 else 0
        
        report.append(f"Total Tests: {total_tests}")
        report.append(f"Passed: {passed_tests}")
        report.append(f"Failed: {total_tests - passed_tests}")
        report.append(f"Success Rate: {success_rate:.1f}%")
        report.append("-" * 60)
        
        for result in self.results:
            status = "PASS" if result["passed"] else "FAIL"
            report.append(f"[{status}] {result['method']} {result['endpoint']}")
            
            if result["response_time"]:
                report.append(f"  Response Time: {result['response_time']}ms")
            if result["actual_status"]:
                report.append(f"  Status Code: {result['actual_status']}")
            if result["error"]:
                report.append(f"  Error: {result['error']}")
            report.append("")
        
        return "\n".join(report)


def main():
    """
    Main function to run API validation.
    """
    print("🔍 Starting API Validation Service...")
    
    # Allow base URL to be passed as command line argument
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:5000"
    
    validator = APIValidator(base_url)
    
    print(f"📡 Testing API at: {base_url}")
    
    # Run health checks
    print("🏥 Running health checks...")
    health_results = validator.run_health_checks()
    
    print(f"📊 Overall Health: {health_results['overall_health']}")
    print(f"✅ Passed: {health_results['passed_checks']}/{health_results['total_checks']} checks")
    
    # Test NATO transformation functionality
    print("🔤 Testing NATO transformation...")
    nato_results = validator.validate_nato_transformation()
    
    nato_passed = sum(1 for test in nato_results["nato_transformation_tests"] if test.get("passed", False))
    nato_total = len(nato_results["nato_transformation_tests"])
    print(f"📝 NATO Tests: {nato_passed}/{nato_total} passed")
    
    # Generate and display report
    print("\n📋 Generating validation report...")
    report = validator.generate_report()
    print(report)
    
    # Write results to JSON file for CI artifacts
    results_data = {
        "health_checks": health_results,
        "nato_tests": nato_results,
        "validation_results": validator.results,
        "summary": {
            "total_tests": len(validator.results),
            "passed_tests": sum(1 for r in validator.results if r["passed"]),
            "health_status": health_results["overall_health"],
            "nato_tests_passed": nato_passed,
            "nato_tests_total": nato_total
        }
    }
    
    with open("api_validation_results.json", "w") as f:
        json.dump(results_data, f, indent=2)
    
    print("💾 Results saved to api_validation_results.json")
    
    # Exit with appropriate code for CI
    if health_results["overall_health"] == "CRITICAL":
        print("❌ API validation failed - critical issues detected")
        sys.exit(1)
    elif health_results["overall_health"] == "WARNING":
        print("⚠️  API validation completed with warnings")
        sys.exit(0)
    else:
        print("✅ API validation completed successfully")
        sys.exit(0)


if __name__ == "__main__":
    main()