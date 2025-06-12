#!/usr/bin/env python3
"""
SubComponentC: Security Scanning Service

This component performs security analysis, vulnerability detection, and compliance checks.
It demonstrates security testing, code analysis, and risk assessment capabilities.
"""

import json
import sys
import os
import re
import hashlib
import time
import subprocess
from typing import Dict, List, Any, Tuple
from pathlib import Path


class SecurityScanner:
    """
    Performs comprehensive security analysis and vulnerability detection.
    """
    
    def __init__(self, project_root: str = ".."):
        self.project_root = Path(project_root)
        self.scan_results = []
        self.vulnerability_count = 0
        self.security_score = 100
        
    def scan_hardcoded_secrets(self, file_path: str) -> Dict[str, Any]:
        """
        Scan for hardcoded secrets and sensitive information.
        
        Args:
            file_path: Path to file to scan
            
        Returns:
            Dictionary with secret detection results
        """
        secrets_found = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                
            # Define patterns for different types of secrets
            secret_patterns = {
                'hardcoded_password': r'password\s*=\s*["\'][^"\']{3,}["\']',
                'api_key': r'(api[_-]?key|apikey)\s*[=:]\s*["\'][a-zA-Z0-9_-]{16,}["\']',
                'secret_key': r'secret[_-]?key\s*[=:]\s*["\'][^"\']{8,}["\']',
                'database_url': r'(database_url|db_url)\s*[=:]\s*["\'][^"\']+["\']',
                'private_key': r'-----BEGIN (RSA |EC |DSA )?PRIVATE KEY-----',
                'aws_access_key': r'AKIA[0-9A-Z]{16}',
                'jwt_token': r'eyJ[A-Za-z0-9-_=]+\.[A-Za-z0-9-_=]+\.?[A-Za-z0-9-_.+/=]*'
            }
            
            line_number = 0
            for line in content.split('\n'):
                line_number += 1
                for secret_type, pattern in secret_patterns.items():
                    matches = re.findall(pattern, line, re.IGNORECASE)
                    for match in matches:
                        secrets_found.append({
                            'type': secret_type,
                            'line': line_number,
                            'match': match if len(str(match)) < 50 else str(match)[:50] + "...",
                            'severity': self._get_secret_severity(secret_type),
                            'recommendation': self._get_secret_recommendation(secret_type)
                        })
                        
        except Exception as e:
            return {'error': f"Error scanning {file_path}: {str(e)}"}
        
        return {
            'file': file_path,
            'secrets_found': secrets_found,
            'secret_count': len(secrets_found),
            'highest_severity': max([s['severity'] for s in secrets_found], default='LOW')
        }
    
    def scan_sql_injection_vulnerabilities(self, file_path: str) -> Dict[str, Any]:
        """
        Scan for potential SQL injection vulnerabilities.
        
        Args:
            file_path: Path to file to scan
            
        Returns:
            Dictionary with SQL injection vulnerability results
        """
        vulnerabilities = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Patterns for SQL injection vulnerabilities
            sql_injection_patterns = {
                'string_formatting': r'(SELECT|INSERT|UPDATE|DELETE).*%[sd]',
                'f_string_sql': r'f["\'][^"\']*?(SELECT|INSERT|UPDATE|DELETE)[^"\']*?{[^}]+}[^"\']*?["\']',
                'concatenated_queries': r'(SELECT|INSERT|UPDATE|DELETE).*?\+.*?["\'][^"\']*["\']',
                'format_method': r'(SELECT|INSERT|UPDATE|DELETE).*?\.format\(',
                'execute_with_format': r'execute\s*\(\s*f?["\'][^"\']*?(SELECT|INSERT|UPDATE|DELETE)[^"\']*?{[^}]*}[^"\']*?["\']'
            }
            
            line_number = 0
            for line in content.split('\n'):
                line_number += 1
                for vuln_type, pattern in sql_injection_patterns.items():
                    if re.search(pattern, line, re.IGNORECASE):
                        vulnerabilities.append({
                            'type': 'SQL Injection',
                            'subtype': vuln_type,
                            'line': line_number,
                            'code_snippet': line.strip()[:100],
                            'severity': 'HIGH',
                            'cwe': 'CWE-89',
                            'recommendation': 'Use parameterized queries or ORM methods'
                        })
                        
        except Exception as e:
            return {'error': f"Error scanning {file_path}: {str(e)}"}
        
        return {
            'file': file_path,
            'vulnerabilities': vulnerabilities,
            'vulnerability_count': len(vulnerabilities)
        }
    
    def scan_command_injection_vulnerabilities(self, file_path: str) -> Dict[str, Any]:
        """
        Scan for command injection vulnerabilities.
        
        Args:
            file_path: Path to file to scan
            
        Returns:
            Dictionary with command injection vulnerability results
        """
        vulnerabilities = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Patterns for command injection vulnerabilities
            cmd_injection_patterns = {
                'subprocess_shell_true': r'subprocess\.(call|check_call|check_output|run).*shell\s*=\s*True',
                'os_system': r'os\.system\s*\(',
                'popen_shell': r'os\.popen\s*\(',
                'eval_function': r'\beval\s*\(',
                'exec_function': r'\bexec\s*\('
            }
            
            line_number = 0
            for line in content.split('\n'):
                line_number += 1
                for vuln_type, pattern in cmd_injection_patterns.items():
                    if re.search(pattern, line, re.IGNORECASE):
                        vulnerabilities.append({
                            'type': 'Command Injection',
                            'subtype': vuln_type,
                            'line': line_number,
                            'code_snippet': line.strip()[:100],
                            'severity': 'HIGH',
                            'cwe': 'CWE-78',
                            'recommendation': 'Use subprocess with shell=False and input validation'
                        })
                        
        except Exception as e:
            return {'error': f"Error scanning {file_path}: {str(e)}"}
        
        return {
            'file': file_path,
            'vulnerabilities': vulnerabilities,
            'vulnerability_count': len(vulnerabilities)
        }
    
    def scan_xss_vulnerabilities(self, file_path: str) -> Dict[str, Any]:
        """
        Scan for Cross-Site Scripting (XSS) vulnerabilities.
        
        Args:
            file_path: Path to file to scan
            
        Returns:
            Dictionary with XSS vulnerability results
        """
        vulnerabilities = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Patterns for XSS vulnerabilities
            xss_patterns = {
                'direct_template_output': r'return\s+f?["\'][^"\']*{[^}]+}[^"\']*["\']',
                'flask_render_without_escape': r'render_template.*{[^}]+}',
                'html_concatenation': r'["\'][^"\']*<[^>]*>[^"\']*["\'].*\+.*{[^}]+}',
                'unsafe_markup': r'Markup\s*\([^)]*{[^}]+}[^)]*\)'
            }
            
            line_number = 0
            for line in content.split('\n'):
                line_number += 1
                for vuln_type, pattern in xss_patterns.items():
                    if re.search(pattern, line, re.IGNORECASE):
                        vulnerabilities.append({
                            'type': 'Cross-Site Scripting (XSS)',
                            'subtype': vuln_type,
                            'line': line_number,
                            'code_snippet': line.strip()[:100],
                            'severity': 'MEDIUM',
                            'cwe': 'CWE-79',
                            'recommendation': 'Use proper template escaping or sanitization'
                        })
                        
        except Exception as e:
            return {'error': f"Error scanning {file_path}: {str(e)}"}
        
        return {
            'file': file_path,
            'vulnerabilities': vulnerabilities,
            'vulnerability_count': len(vulnerabilities)
        }
    
    def scan_insecure_configurations(self, file_path: str) -> Dict[str, Any]:
        """
        Scan for insecure configuration settings.
        
        Args:
            file_path: Path to file to scan
            
        Returns:
            Dictionary with configuration security issues
        """
        issues = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Patterns for insecure configurations
            config_patterns = {
                'debug_mode_enabled': r'debug\s*=\s*True',
                'weak_secret_key': r'secret_key\s*=\s*["\'][^"\']{1,10}["\']',
                'ssl_disabled': r'ssl\s*=\s*False',
                'allow_all_origins': r'(cors|origin).*\*',
                'weak_session_config': r'session.*secure\s*=\s*False'
            }
            
            line_number = 0
            for line in content.split('\n'):
                line_number += 1
                for issue_type, pattern in config_patterns.items():
                    if re.search(pattern, line, re.IGNORECASE):
                        issues.append({
                            'type': 'Insecure Configuration',
                            'subtype': issue_type,
                            'line': line_number,
                            'code_snippet': line.strip()[:100],
                            'severity': 'MEDIUM',
                            'recommendation': self._get_config_recommendation(issue_type)
                        })
                        
        except Exception as e:
            return {'error': f"Error scanning {file_path}: {str(e)}"}
        
        return {
            'file': file_path,
            'configuration_issues': issues,
            'issue_count': len(issues)
        }
    
    def perform_comprehensive_scan(self) -> Dict[str, Any]:
        """
        Perform a comprehensive security scan of the project.
        
        Returns:
            Complete security scan results
        """
        print("🔍 Starting comprehensive security scan...")
        start_time = time.time()
        
        scan_results = {
            'scan_timestamp': time.time(),
            'project_root': str(self.project_root),
            'files_scanned': [],
            'total_vulnerabilities': 0,
            'vulnerability_breakdown': {
                'HIGH': 0,
                'MEDIUM': 0,
                'LOW': 0
            },
            'scan_details': {}
        }
        
        # Find Python files to scan
        python_files = list(self.project_root.glob('**/*.py'))
        
        for file_path in python_files:
            if 'venv' in str(file_path) or '__pycache__' in str(file_path):
                continue
                
            file_str = str(file_path)
            print(f"  Scanning: {file_str}")
            
            # Perform all security scans
            secrets_result = self.scan_hardcoded_secrets(file_str)
            sql_result = self.scan_sql_injection_vulnerabilities(file_str)
            cmd_result = self.scan_command_injection_vulnerabilities(file_str)
            xss_result = self.scan_xss_vulnerabilities(file_str)
            config_result = self.scan_insecure_configurations(file_str)
            
            file_results = {
                'secrets': secrets_result,
                'sql_injection': sql_result,
                'command_injection': cmd_result,
                'xss': xss_result,
                'configuration': config_result
            }
            
            scan_results['scan_details'][file_str] = file_results
            scan_results['files_scanned'].append(file_str)
            
            # Count vulnerabilities
            for scan_type, result in file_results.items():
                if 'vulnerabilities' in result:
                    for vuln in result['vulnerabilities']:
                        scan_results['total_vulnerabilities'] += 1
                        severity = vuln.get('severity', 'LOW')
                        scan_results['vulnerability_breakdown'][severity] += 1
                
                if 'secrets_found' in result:
                    for secret in result['secrets_found']:
                        scan_results['total_vulnerabilities'] += 1
                        severity = secret.get('severity', 'LOW')
                        scan_results['vulnerability_breakdown'][severity] += 1
                
                if 'configuration_issues' in result:
                    for issue in result['configuration_issues']:
                        scan_results['total_vulnerabilities'] += 1
                        severity = issue.get('severity', 'LOW')
                        scan_results['vulnerability_breakdown'][severity] += 1
        
        # Calculate security score
        total_high = scan_results['vulnerability_breakdown']['HIGH']
        total_medium = scan_results['vulnerability_breakdown']['MEDIUM']
        total_low = scan_results['vulnerability_breakdown']['LOW']
        
        security_score = 100
        security_score -= total_high * 15  # -15 points per high severity
        security_score -= total_medium * 5  # -5 points per medium severity
        security_score -= total_low * 1     # -1 point per low severity
        
        scan_results['security_score'] = max(0, security_score)
        scan_results['security_grade'] = self._get_security_grade(security_score)
        scan_results['scan_duration'] = round((time.time() - start_time) * 1000, 2)
        
        return scan_results
    
    def _get_secret_severity(self, secret_type: str) -> str:
        """Get severity level for secret type."""
        high_severity = ['api_key', 'private_key', 'aws_access_key', 'jwt_token']
        medium_severity = ['secret_key', 'database_url']
        
        if secret_type in high_severity:
            return 'HIGH'
        elif secret_type in medium_severity:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def _get_secret_recommendation(self, secret_type: str) -> str:
        """Get recommendation for secret type."""
        recommendations = {
            'hardcoded_password': 'Use environment variables or secure vaults',
            'api_key': 'Store in environment variables or key management service',
            'secret_key': 'Use environment variables and generate strong keys',
            'database_url': 'Use environment variables for database connections',
            'private_key': 'Store private keys in secure key management systems',
            'aws_access_key': 'Use IAM roles or environment variables',
            'jwt_token': 'Generate tokens dynamically, do not hardcode'
        }
        return recommendations.get(secret_type, 'Store securely and do not hardcode')
    
    def _get_config_recommendation(self, issue_type: str) -> str:
        """Get recommendation for configuration issue."""
        recommendations = {
            'debug_mode_enabled': 'Disable debug mode in production',
            'weak_secret_key': 'Use a strong, randomly generated secret key',
            'ssl_disabled': 'Enable SSL/TLS for secure communication',
            'allow_all_origins': 'Restrict CORS to specific origins',
            'weak_session_config': 'Enable secure session configuration'
        }
        return recommendations.get(issue_type, 'Follow security best practices')
    
    def _get_security_grade(self, score: float) -> str:
        """Convert security score to letter grade."""
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
    
    def generate_security_report(self, scan_results: Dict[str, Any]) -> str:
        """
        Generate a comprehensive security report.
        
        Args:
            scan_results: Results from comprehensive scan
            
        Returns:
            Formatted security report
        """
        report = []
        report.append("=" * 70)
        report.append("SECURITY SCAN REPORT")
        report.append("=" * 70)
        
        # Executive summary
        report.append(f"Security Score: {scan_results['security_score']}/100 (Grade: {scan_results['security_grade']})")
        report.append(f"Total Vulnerabilities Found: {scan_results['total_vulnerabilities']}")
        report.append(f"Files Scanned: {len(scan_results['files_scanned'])}")
        report.append(f"Scan Duration: {scan_results['scan_duration']}ms")
        report.append("")
        
        # Vulnerability breakdown
        report.append("VULNERABILITY BREAKDOWN")
        report.append("-" * 30)
        breakdown = scan_results['vulnerability_breakdown']
        report.append(f"🔴 HIGH Severity: {breakdown['HIGH']}")
        report.append(f"🟡 MEDIUM Severity: {breakdown['MEDIUM']}")
        report.append(f"🟢 LOW Severity: {breakdown['LOW']}")
        report.append("")
        
        # Detailed findings
        report.append("DETAILED FINDINGS")
        report.append("-" * 30)
        
        for file_path, file_results in scan_results['scan_details'].items():
            file_has_issues = False
            file_summary = []
            
            for scan_type, result in file_results.items():
                if result.get('vulnerabilities'):
                    file_has_issues = True
                    file_summary.append(f"  {scan_type.upper()}: {len(result['vulnerabilities'])} issues")
                elif result.get('secrets_found'):
                    file_has_issues = True
                    file_summary.append(f"  SECRETS: {len(result['secrets_found'])} found")
                elif result.get('configuration_issues'):
                    file_has_issues = True
                    file_summary.append(f"  CONFIG: {len(result['configuration_issues'])} issues")
            
            if file_has_issues:
                report.append(f"📁 {file_path}")
                report.extend(file_summary)
                report.append("")
        
        # Risk assessment
        report.append("RISK ASSESSMENT")
        report.append("-" * 30)
        
        if scan_results['security_score'] >= 80:
            report.append("🟢 LOW RISK: Good security posture with minimal issues")
        elif scan_results['security_score'] >= 60:
            report.append("🟡 MEDIUM RISK: Some security concerns need attention")
        else:
            report.append("🔴 HIGH RISK: Critical security issues require immediate action")
        
        return "\n".join(report)


def main():
    """
    Main function to run security scanning operations.
    """
    print("🛡️  Starting Security Scanning Service...")
    
    # Allow project root to be passed as command line argument
    project_root = sys.argv[1] if len(sys.argv) > 1 else ".."
    
    scanner = SecurityScanner(project_root)
    
    # Perform comprehensive security scan
    scan_results = scanner.perform_comprehensive_scan()
    
    # Generate security report
    report = scanner.generate_security_report(scan_results)
    print(report)
    
    # Save results to JSON for CI artifacts
    with open("security_scan_results.json", "w") as f:
        json.dump(scan_results, f, indent=2)
    
    print("💾 Security scan results saved to security_scan_results.json")
    
    # Determine exit code based on security score
    security_score = scan_results['security_score']
    high_severity_count = scan_results['vulnerability_breakdown']['HIGH']
    
    if high_severity_count > 0 or security_score < 50:
        print("❌ Security scan failed - critical vulnerabilities detected")
        sys.exit(1)
    elif security_score < 70:
        print("⚠️  Security scan completed with warnings")
        sys.exit(0)
    else:
        print("✅ Security scan completed successfully")
        sys.exit(0)


if __name__ == "__main__":
    main()