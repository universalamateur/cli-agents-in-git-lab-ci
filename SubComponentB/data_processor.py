#!/usr/bin/env python3
"""
SubComponentB: Data Processing Service

This component handles data transformation, analysis, and validation for the main application.
It demonstrates data processing pipelines, performance monitoring, and quality checks.
"""

import json
import sys
import hashlib
import time
import re
from typing import Dict, List, Any, Tuple
from collections import Counter
import statistics


class DataProcessor:
    """
    Processes and analyzes data from various sources with quality checks.
    """
    
    def __init__(self):
        self.processed_data = []
        self.performance_metrics = {}
        self.quality_metrics = {}
        
    def process_text_data(self, text: str) -> Dict[str, Any]:
        """
        Process and analyze text data.
        
        Args:
            text: Input text to process
            
        Returns:
            Dictionary with processed text analysis
        """
        start_time = time.time()
        
        # Basic text processing
        word_count = len(text.split())
        char_count = len(text)
        char_count_no_spaces = len(text.replace(' ', ''))
        
        # Character frequency analysis
        char_frequency = Counter(text.lower())
        most_common_chars = char_frequency.most_common(5)
        
        # Word analysis
        words = text.lower().split()
        word_frequency = Counter(words)
        most_common_words = word_frequency.most_common(5)
        
        # Pattern analysis
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
        
        emails_found = len(re.findall(email_pattern, text))
        phones_found = len(re.findall(phone_pattern, text))
        
        # Security analysis
        suspicious_patterns = {
            'sql_injection_keywords': len(re.findall(r'\b(SELECT|INSERT|DELETE|DROP|UNION)\b', text, re.IGNORECASE)),
            'script_tags': len(re.findall(r'<script.*?>', text, re.IGNORECASE)),
            'potential_xss': len(re.findall(r'(javascript:|data:|vbscript:)', text, re.IGNORECASE))
        }
        
        processing_time = (time.time() - start_time) * 1000
        
        result = {
            "word_count": word_count,
            "character_count": char_count,
            "character_count_no_spaces": char_count_no_spaces,
            "most_common_characters": most_common_chars,
            "most_common_words": most_common_words,
            "emails_detected": emails_found,
            "phone_numbers_detected": phones_found,
            "security_analysis": suspicious_patterns,
            "processing_time_ms": round(processing_time, 2),
            "data_hash": hashlib.md5(text.encode()).hexdigest()
        }
        
        self.processed_data.append({
            "type": "text_analysis",
            "timestamp": time.time(),
            "result": result
        })
        
        return result
    
    def process_nato_conversions(self, conversions: List[str]) -> Dict[str, Any]:
        """
        Analyze NATO phonetic alphabet conversion patterns and performance.
        
        Args:
            conversions: List of NATO conversion strings
            
        Returns:
            Analysis results
        """
        start_time = time.time()
        
        nato_words = [
            'Alpha', 'Bravo', 'Charlie', 'Delta', 'Echo', 'Foxtrot', 'Golf',
            'Hotel', 'India', 'Juliet', 'Kilo', 'Lima', 'Mike', 'November',
            'Oscar', 'Papa', 'Quebec', 'Romeo', 'Sierra', 'Tango', 'Uniform',
            'Victor', 'Whiskey', 'X-ray', 'Yankee', 'Zulu'
        ]
        
        total_conversions = len(conversions)
        total_words = 0
        nato_word_frequency = Counter()
        invalid_conversions = 0
        
        for conversion in conversions:
            words = conversion.split()
            total_words += len(words)
            
            # Check if conversion contains valid NATO words
            valid_nato_words = [word for word in words if word in nato_words]
            nato_word_frequency.update(valid_nato_words)
            
            # Check for invalid conversions
            if not valid_nato_words and words:
                invalid_conversions += 1
        
        # Calculate statistics
        avg_words_per_conversion = total_words / total_conversions if total_conversions > 0 else 0
        most_used_nato_words = nato_word_frequency.most_common(10)
        
        # Performance metrics
        processing_time = (time.time() - start_time) * 1000
        
        result = {
            "total_conversions_processed": total_conversions,
            "total_nato_words": total_words,
            "average_words_per_conversion": round(avg_words_per_conversion, 2),
            "most_frequently_used_nato_words": most_used_nato_words,
            "invalid_conversions": invalid_conversions,
            "conversion_success_rate": round((total_conversions - invalid_conversions) / total_conversions * 100, 2) if total_conversions > 0 else 0,
            "processing_time_ms": round(processing_time, 2)
        }
        
        self.processed_data.append({
            "type": "nato_analysis",
            "timestamp": time.time(),
            "result": result
        })
        
        return result
    
    def analyze_performance_data(self, response_times: List[float]) -> Dict[str, Any]:
        """
        Analyze performance metrics from response times.
        
        Args:
            response_times: List of response times in milliseconds
            
        Returns:
            Performance analysis results
        """
        if not response_times:
            return {"error": "No response time data provided"}
        
        # Calculate basic statistics
        avg_response_time = statistics.mean(response_times)
        median_response_time = statistics.median(response_times)
        min_response_time = min(response_times)
        max_response_time = max(response_times)
        
        # Calculate percentiles
        sorted_times = sorted(response_times)
        p95_index = int(0.95 * len(sorted_times))
        p99_index = int(0.99 * len(sorted_times))
        
        p95_response_time = sorted_times[p95_index] if p95_index < len(sorted_times) else max_response_time
        p99_response_time = sorted_times[p99_index] if p99_index < len(sorted_times) else max_response_time
        
        # Performance thresholds
        fast_responses = sum(1 for t in response_times if t < 100)
        acceptable_responses = sum(1 for t in response_times if 100 <= t < 500)
        slow_responses = sum(1 for t in response_times if t >= 500)
        
        result = {
            "total_requests": len(response_times),
            "average_response_time": round(avg_response_time, 2),
            "median_response_time": round(median_response_time, 2),
            "min_response_time": round(min_response_time, 2),
            "max_response_time": round(max_response_time, 2),
            "p95_response_time": round(p95_response_time, 2),
            "p99_response_time": round(p99_response_time, 2),
            "performance_breakdown": {
                "fast_responses_under_100ms": fast_responses,
                "acceptable_responses_100_500ms": acceptable_responses,
                "slow_responses_over_500ms": slow_responses
            },
            "performance_score": self._calculate_performance_score(response_times)
        }
        
        self.performance_metrics = result
        return result
    
    def _calculate_performance_score(self, response_times: List[float]) -> str:
        """Calculate overall performance score based on response times."""
        avg_time = statistics.mean(response_times)
        
        if avg_time < 100:
            return "EXCELLENT"
        elif avg_time < 200:
            return "GOOD"
        elif avg_time < 500:
            return "ACCEPTABLE"
        else:
            return "POOR"
    
    def validate_data_quality(self, data_samples: List[str]) -> Dict[str, Any]:
        """
        Validate data quality across multiple samples.
        
        Args:
            data_samples: List of data samples to validate
            
        Returns:
            Data quality assessment
        """
        start_time = time.time()
        
        total_samples = len(data_samples)
        empty_samples = sum(1 for sample in data_samples if not sample.strip())
        duplicate_samples = total_samples - len(set(data_samples))
        
        # Character encoding issues
        encoding_issues = 0
        for sample in data_samples:
            try:
                sample.encode('utf-8').decode('utf-8')
            except UnicodeError:
                encoding_issues += 1
        
        # Length analysis
        lengths = [len(sample) for sample in data_samples if sample.strip()]
        avg_length = statistics.mean(lengths) if lengths else 0
        length_variance = statistics.variance(lengths) if len(lengths) > 1 else 0
        
        # Quality score calculation
        quality_score = 100
        quality_score -= (empty_samples / total_samples) * 30  # -30% for empty samples
        quality_score -= (duplicate_samples / total_samples) * 20  # -20% for duplicates
        quality_score -= (encoding_issues / total_samples) * 25  # -25% for encoding issues
        
        processing_time = (time.time() - start_time) * 1000
        
        result = {
            "total_samples": total_samples,
            "empty_samples": empty_samples,
            "duplicate_samples": duplicate_samples,
            "encoding_issues": encoding_issues,
            "average_sample_length": round(avg_length, 2),
            "length_variance": round(length_variance, 2),
            "quality_score": max(0, round(quality_score, 2)),
            "quality_grade": self._get_quality_grade(quality_score),
            "processing_time_ms": round(processing_time, 2)
        }
        
        self.quality_metrics = result
        return result
    
    def _get_quality_grade(self, score: float) -> str:
        """Convert quality score to letter grade."""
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
    
    def generate_comprehensive_report(self) -> str:
        """
        Generate a comprehensive data processing report.
        """
        report = []
        report.append("=" * 70)
        report.append("DATA PROCESSING COMPREHENSIVE REPORT")
        report.append("=" * 70)
        
        # Processing summary
        report.append(f"Total Data Items Processed: {len(self.processed_data)}")
        
        text_analyses = [item for item in self.processed_data if item['type'] == 'text_analysis']
        nato_analyses = [item for item in self.processed_data if item['type'] == 'nato_analysis']
        
        report.append(f"Text Analyses: {len(text_analyses)}")
        report.append(f"NATO Analyses: {len(nato_analyses)}")
        report.append("")
        
        # Performance metrics
        if self.performance_metrics:
            report.append("PERFORMANCE METRICS")
            report.append("-" * 30)
            perf = self.performance_metrics
            report.append(f"Total Requests: {perf['total_requests']}")
            report.append(f"Average Response Time: {perf['average_response_time']}ms")
            report.append(f"P95 Response Time: {perf['p95_response_time']}ms")
            report.append(f"Performance Score: {perf['performance_score']}")
            report.append("")
        
        # Quality metrics
        if self.quality_metrics:
            report.append("DATA QUALITY METRICS")
            report.append("-" * 30)
            quality = self.quality_metrics
            report.append(f"Quality Score: {quality['quality_score']}/100")
            report.append(f"Quality Grade: {quality['quality_grade']}")
            report.append(f"Empty Samples: {quality['empty_samples']}")
            report.append(f"Duplicate Samples: {quality['duplicate_samples']}")
            report.append("")
        
        # Recent processing activities
        if self.processed_data:
            report.append("RECENT PROCESSING ACTIVITIES")
            report.append("-" * 30)
            for item in self.processed_data[-5:]:  # Last 5 items
                timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(item['timestamp']))
                report.append(f"[{timestamp}] {item['type'].upper()}")
                if 'processing_time_ms' in item['result']:
                    report.append(f"  Processing Time: {item['result']['processing_time_ms']}ms")
                report.append("")
        
        return "\n".join(report)


def main():
    """
    Main function to run data processing operations.
    """
    print("📊 Starting Data Processing Service...")
    
    processor = DataProcessor()
    
    # Sample data processing operations
    print("🔤 Processing text samples...")
    
    sample_texts = [
        "Hello World! This is a test message.",
        "Testing NATO: Alpha Bravo Charlie",
        "Contact us at test@example.com or call 555-123-4567",
        "SELECT * FROM users WHERE username = 'admin'",  # SQL injection example
        "<script>alert('xss')</script> malicious content"
    ]
    
    text_results = []
    for i, text in enumerate(sample_texts):
        print(f"  Processing text sample {i+1}...")
        result = processor.process_text_data(text)
        text_results.append(result)
    
    # Process NATO conversion data
    print("🔤 Analyzing NATO conversions...")
    nato_samples = [
        "Alpha Bravo Charlie",
        "Hotel Echo Lima Lima Oscar",
        "Tango Echo Sierra Tango",
        "Invalid conversion example",
        "Alpha Alpha Alpha Bravo Bravo"
    ]
    
    nato_result = processor.process_nato_conversions(nato_samples)
    
    # Generate performance data
    print("⚡ Analyzing performance data...")
    import random
    response_times = [random.uniform(50, 800) for _ in range(100)]  # Simulate response times
    performance_result = processor.analyze_performance_data(response_times)
    
    # Validate data quality
    print("🔍 Validating data quality...")
    quality_result = processor.validate_data_quality(sample_texts + nato_samples)
    
    # Generate comprehensive report
    print("📋 Generating comprehensive report...")
    report = processor.generate_comprehensive_report()
    print(report)
    
    # Save results to JSON for CI artifacts
    results_data = {
        "text_analysis_results": text_results,
        "nato_analysis_result": nato_result,
        "performance_analysis": performance_result,
        "quality_analysis": quality_result,
        "processing_summary": {
            "total_items_processed": len(processor.processed_data),
            "processing_timestamp": time.time(),
            "overall_quality_score": quality_result.get("quality_score", 0),
            "performance_score": performance_result.get("performance_score", "UNKNOWN")
        }
    }
    
    with open("data_processing_results.json", "w") as f:
        json.dump(results_data, f, indent=2)
    
    print("💾 Results saved to data_processing_results.json")
    
    # Determine exit code based on quality and performance
    quality_score = quality_result.get("quality_score", 0)
    performance_score = performance_result.get("performance_score", "POOR")
    
    if quality_score < 60 or performance_score == "POOR":
        print("❌ Data processing completed with critical issues")
        sys.exit(1)
    elif quality_score < 80 or performance_score in ["ACCEPTABLE"]:
        print("⚠️  Data processing completed with warnings")
        sys.exit(0)
    else:
        print("✅ Data processing completed successfully")
        sys.exit(0)


if __name__ == "__main__":
    main()