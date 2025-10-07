#!/usr/bin/env python3
"""
Example usage of the PhishHunt phishing detection tool.
This file demonstrates various ways to use the tool with different types of URLs.
"""

import sys
import os
import json
from datetime import datetime

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from phish_detector import PhishDetector

def print_separator(title=""):
    """Print a formatted separator."""
    if title:
        print(f"\n{'='*60}")
        print(f" {title}")
        print(f"{'='*60}")
    else:
        print(f"\n{'='*60}")

def print_analysis_result(result):
    """Print a formatted analysis result."""
    print(f"\nURL: {result['url']}")
    print(f"Risk Level: {result['risk_level']}")
    print(f"Risk Score: {result['risk_score']}/100")
    
    if result['warnings']:
        print("Warnings:")
        for warning in result['warnings']:
            print(f"  • {warning}")
    else:
        print("Warnings: None")
    
    print(f"Analysis Time: {result['timestamp']}")

def example_safe_urls():
    """Example analysis of safe URLs."""
    print_separator("SAFE URLS ANALYSIS")
    
    detector = PhishDetector()
    safe_urls = [
        'https://www.google.com',
        'https://www.microsoft.com',
        'https://www.github.com',
        'https://www.stackoverflow.com',
        'https://www.wikipedia.org',
        'https://www.apple.com',
        'https://www.amazon.com'
    ]
    
    print("Analyzing legitimate websites...")
    for url in safe_urls:
        result = detector.analyze_url(url)
        print_analysis_result(result)

def example_suspicious_urls():
    """Example analysis of suspicious URLs."""
    print_separator("SUSPICIOUS URLS ANALYSIS")
    
    detector = PhishDetector()
    suspicious_urls = [
        'https://g00gle.com',  # Typosquatting
        'https://faceb00k.com',  # Typosquatting
        'https://amaz0n.com',  # Typosquatting
        'https://192.168.1.1',  # IP address
        'https://secure-paypal-verification.tk',  # Suspicious TLD
        'https://update-account-bank.tk',  # Suspicious TLD + keywords
        'https://bit.ly/abc123',  # URL shortener
        'https://tinyurl.com/xyz789',  # URL shortener
        'https://very-long-suspicious-domain-name-with-many-characters.com',  # Long domain
        'https://xn--gogle-7qa.com'  # Homograph attack
    ]
    
    print("Analyzing suspicious URLs...")
    for url in suspicious_urls:
        result = detector.analyze_url(url)
        print_analysis_result(result)

def example_batch_analysis():
    """Example of batch URL analysis."""
    print_separator("BATCH ANALYSIS")
    
    detector = PhishDetector()
    mixed_urls = [
        'https://www.google.com',
        'https://g00gle.com',
        'https://www.microsoft.com',
        'https://bit.ly/abc123',
        'https://secure-paypal-verification.tk'
    ]
    
    print("Performing batch analysis...")
    results = detector.batch_analyze(mixed_urls)
    
    # Group results by risk level
    risk_groups = {}
    for result in results:
        risk_level = result['risk_level']
        if risk_level not in risk_groups:
            risk_groups[risk_level] = []
        risk_groups[risk_level].append(result)
    
    # Print grouped results
    for risk_level, group_results in risk_groups.items():
        print(f"\n{risk_level} Risk ({len(group_results)} URLs):")
        for result in group_results:
            print(f"  • {result['url']} (Score: {result['risk_score']})")

def example_detailed_analysis():
    """Example of detailed analysis with all detection methods."""
    print_separator("DETAILED ANALYSIS")
    
    detector = PhishDetector()
    test_url = 'https://secure-paypal-verification.tk'
    
    print(f"Performing detailed analysis of: {test_url}")
    result = detector.analyze_url(test_url)
    
    print(f"\nRisk Level: {result['risk_level']}")
    print(f"Risk Score: {result['risk_score']}/100")
    
    print(f"\nWarnings ({len(result['warnings'])}):")
    for i, warning in enumerate(result['warnings'], 1):
        print(f"  {i}. {warning}")
    
    print(f"\nDetailed Analysis:")
    for key, value in result['details'].items():
        print(f"  {key.replace('_', ' ').title()}: {json.dumps(value, indent=4)}")

def example_api_usage():
    """Example of API usage patterns."""
    print_separator("API USAGE EXAMPLES")
    
    detector = PhishDetector()
    
    # Single URL analysis
    print("Single URL Analysis:")
    result = detector.analyze_url('https://www.google.com')
    print(f"  URL: {result['url']}")
    print(f"  Risk: {result['risk_level']} ({result['risk_score']}/100)")
    
    # Generate report
    print("\nGenerated Report:")
    report = detector.generate_report(result)
    print(report[:500] + "..." if len(report) > 500 else report)

def example_custom_detection():
    """Example of custom detection rules."""
    print_separator("CUSTOM DETECTION RULES")
    
    # Create a custom detector with modified rules
    detector = PhishDetector()
    
    # Add custom suspicious keywords
    detector.suspicious_keywords.extend([
        'crypto', 'bitcoin', 'investment', 'profit', 'guaranteed'
    ])
    
    # Add custom suspicious TLDs
    detector.suspicious_tlds.extend([
        '.click', '.download', '.review', '.online'
    ])
    
    print("Testing with custom rules...")
    test_urls = [
        'https://crypto-investment-profit.click',
        'https://guaranteed-bitcoin-profit.online',
        'https://www.google.com'  # Should still be safe
    ]
    
    for url in test_urls:
        result = detector.analyze_url(url)
        print(f"\nURL: {url}")
        print(f"Risk: {result['risk_level']} ({result['risk_score']}/100)")
        if result['warnings']:
            print("Warnings:")
            for warning in result['warnings']:
                print(f"  • {warning}")

def example_performance_test():
    """Example performance testing."""
    print_separator("PERFORMANCE TESTING")
    
    import time
    
    detector = PhishDetector()
    test_urls = [
        'https://www.google.com',
        'https://www.microsoft.com',
        'https://g00gle.com',
        'https://bit.ly/abc123',
        'https://secure-paypal-verification.tk',
        'https://192.168.1.1',
        'https://faceb00k.com',
        'https://amaz0n.com',
        'https://update-account-bank.tk',
        'https://tinyurl.com/xyz789'
    ]
    
    print(f"Testing performance with {len(test_urls)} URLs...")
    
    # Single URL analysis
    start_time = time.time()
    for url in test_urls:
        result = detector.analyze_url(url)
    single_time = time.time() - start_time
    
    # Batch analysis
    start_time = time.time()
    results = detector.batch_analyze(test_urls)
    batch_time = time.time() - start_time
    
    print(f"\nSingle URL Analysis:")
    print(f"  Total time: {single_time:.2f} seconds")
    print(f"  Average per URL: {single_time / len(test_urls):.2f} seconds")
    
    print(f"\nBatch Analysis:")
    print(f"  Total time: {batch_time:.2f} seconds")
    print(f"  Average per URL: {batch_time / len(test_urls):.2f} seconds")
    
    print(f"\nPerformance improvement: {((single_time - batch_time) / single_time * 100):.1f}%")

def main():
    """Run all examples."""
    print("PhishHunt - Example Usage")
    print("Intelligent Phishing Detection Tool")
    print(f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # Run all examples
        example_safe_urls()
        example_suspicious_urls()
        example_batch_analysis()
        example_detailed_analysis()
        example_api_usage()
        example_custom_detection()
        example_performance_test()
        
        print_separator("EXAMPLES COMPLETED")
        print("All examples have been executed successfully!")
        print("\nTo run the web interface:")
        print("  python web_app.py")
        print("\nTo run the command line interface:")
        print("  python phish_detector.py <URL>")
        
    except Exception as e:
        print(f"\nError running examples: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()

