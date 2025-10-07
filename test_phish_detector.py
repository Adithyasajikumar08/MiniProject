#!/usr/bin/env python3
"""
Test cases for the PhishHunt phishing detection tool.
"""

import unittest
import sys
import os

# Add the current directory to the path so we can import phish_detector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from phish_detector import PhishDetector

class TestPhishDetector(unittest.TestCase):
    """Test cases for the PhishDetector class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.detector = PhishDetector()
    
    def test_safe_urls(self):
        """Test that legitimate URLs are classified as safe."""
        safe_urls = [
            'https://www.google.com',
            'https://www.microsoft.com',
            'https://www.github.com',
            'https://www.stackoverflow.com',
            'https://www.wikipedia.org'
        ]
        
        for url in safe_urls:
            with self.subTest(url=url):
                result = self.detector.analyze_url(url)
                self.assertIn('risk_level', result)
                self.assertIn('risk_score', result)
                # Safe URLs should have low risk scores
                self.assertLess(result['risk_score'], 40, f"URL {url} has unexpectedly high risk score")
    
    def test_suspicious_urls(self):
        """Test that suspicious URLs are flagged appropriately."""
        suspicious_urls = [
            'https://g00gle.com',  # Typosquatting
            'https://192.168.1.1',  # IP address
            'https://secure-paypal-verification.tk',  # Suspicious TLD
            'https://bit.ly/abc123',  # URL shortener
            'https://very-long-suspicious-domain-name-with-many-characters.com'
        ]
        
        for url in suspicious_urls:
            with self.subTest(url=url):
                result = self.detector.analyze_url(url)
                self.assertIn('risk_level', result)
                self.assertIn('risk_score', result)
                # Suspicious URLs should have higher risk scores
                self.assertGreater(result['risk_score'], 20, f"URL {url} has unexpectedly low risk score")
    
    def test_url_normalization(self):
        """Test URL normalization functionality."""
        test_cases = [
            ('google.com', 'https://google.com'),
            ('http://example.com', 'http://example.com'),
            ('https://example.com/', 'https://example.com'),
            ('EXAMPLE.COM', 'https://EXAMPLE.COM')
        ]
        
        for input_url, expected_normalized in test_cases:
            with self.subTest(input=input_url):
                normalized = self.detector._normalize_url(input_url)
                self.assertEqual(normalized, expected_normalized)
    
    def test_domain_analysis(self):
        """Test domain analysis functionality."""
        # Test IP address detection
        result = self.detector.analyze_url('https://192.168.1.1')
        self.assertIn('warnings', result)
        self.assertTrue(any('IP address' in warning for warning in result['warnings']))
        
        # Test suspicious TLD detection
        result = self.detector.analyze_url('https://example.tk')
        self.assertIn('warnings', result)
        self.assertTrue(any('Suspicious TLD' in warning for warning in result['warnings']))
    
    def test_url_shortening_detection(self):
        """Test URL shortening service detection."""
        shortener_urls = [
            'https://bit.ly/abc123',
            'https://tinyurl.com/xyz789',
            'https://goo.gl/def456'
        ]
        
        for url in shortener_urls:
            with self.subTest(url=url):
                result = self.detector.analyze_url(url)
                self.assertIn('warnings', result)
                self.assertTrue(any('URL shortening' in warning for warning in result['warnings']))
    
    def test_typosquatting_detection(self):
        """Test typosquatting detection."""
        typosquatting_urls = [
            'https://g00gle.com',
            'https://faceb00k.com',
            'https://amaz0n.com'
        ]
        
        for url in typosquatting_urls:
            with self.subTest(url=url):
                result = self.detector.analyze_url(url)
                self.assertIn('warnings', result)
                # Should detect some form of suspicious pattern
                self.assertTrue(len(result['warnings']) > 0, f"No warnings for potentially suspicious URL: {url}")
    
    def test_keyword_analysis(self):
        """Test suspicious keyword detection."""
        keyword_urls = [
            'https://secure-verification-paypal.com',
            'https://update-account-bank.com',
            'https://verify-password-google.com'
        ]
        
        for url in keyword_urls:
            with self.subTest(url=url):
                result = self.detector.analyze_url(url)
                self.assertIn('warnings', result)
                self.assertTrue(any('Suspicious keywords' in warning for warning in result['warnings']))
    
    def test_batch_analysis(self):
        """Test batch URL analysis."""
        urls = [
            'https://www.google.com',
            'https://g00gle.com',
            'https://bit.ly/abc123'
        ]
        
        results = self.detector.batch_analyze(urls)
        
        self.assertEqual(len(results), len(urls))
        for i, result in enumerate(results):
            self.assertIn('url', result)
            self.assertEqual(result['url'], urls[i])
            self.assertIn('risk_level', result)
            self.assertIn('risk_score', result)
    
    def test_error_handling(self):
        """Test error handling for invalid inputs."""
        invalid_inputs = [
            '',  # Empty string
            'not-a-url',  # Invalid URL
            'ftp://example.com',  # Unsupported protocol
        ]
        
        for invalid_input in invalid_inputs:
            with self.subTest(input=invalid_input):
                result = self.detector.analyze_url(invalid_input)
                self.assertIn('risk_level', result)
                # Should handle errors gracefully
                self.assertIn(result['risk_level'], ['ERROR', 'LOW', 'MEDIUM', 'HIGH', 'CRITICAL'])
    
    def test_risk_level_calculation(self):
        """Test risk level calculation logic."""
        # Test different risk score ranges
        test_cases = [
            (10, 'SAFE'),
            (30, 'LOW'),
            (50, 'MEDIUM'),
            (70, 'HIGH'),
            (90, 'CRITICAL')
        ]
        
        for score, expected_level in test_cases:
            with self.subTest(score=score):
                # Create a mock result with the test score
                result = {'risk_score': score}
                self.detector._calculate_risk_level(result)
                self.assertEqual(result['risk_level'], expected_level)
    
    def test_report_generation(self):
        """Test report generation functionality."""
        test_url = 'https://www.google.com'
        result = self.detector.analyze_url(test_url)
        report = self.detector.generate_report(result)
        
        self.assertIsInstance(report, str)
        self.assertIn('PHISHING DETECTION REPORT', report)
        self.assertIn(test_url, report)
        self.assertIn('Risk Level:', report)
        self.assertIn('Risk Score:', report)

class TestPhishDetectorIntegration(unittest.TestCase):
    """Integration tests for the PhishDetector."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.detector = PhishDetector()
    
    def test_full_analysis_workflow(self):
        """Test the complete analysis workflow."""
        test_url = 'https://secure-paypal-verification.tk'
        result = self.detector.analyze_url(test_url)
        
        # Check that all expected fields are present
        expected_fields = [
            'url', 'normalized_url', 'domain', 'risk_score', 
            'risk_level', 'warnings', 'details', 'timestamp'
        ]
        
        for field in expected_fields:
            self.assertIn(field, result, f"Missing field: {field}")
        
        # Check that the result has reasonable values
        self.assertIsInstance(result['risk_score'], (int, float))
        self.assertGreaterEqual(result['risk_score'], 0)
        self.assertLessEqual(result['risk_score'], 100)
        self.assertIn(result['risk_level'], ['SAFE', 'LOW', 'MEDIUM', 'HIGH', 'CRITICAL', 'ERROR'])
        self.assertIsInstance(result['warnings'], list)
        self.assertIsInstance(result['details'], dict)

def run_performance_test():
    """Run a simple performance test."""
    import time
    
    detector = PhishDetector()
    test_urls = [
        'https://www.google.com',
        'https://www.microsoft.com',
        'https://g00gle.com',
        'https://bit.ly/abc123',
        'https://secure-paypal-verification.tk'
    ]
    
    print("Running performance test...")
    start_time = time.time()
    
    for url in test_urls:
        result = detector.analyze_url(url)
        print(f"Analyzed {url}: {result['risk_level']} ({result['risk_score']}/100)")
    
    end_time = time.time()
    total_time = end_time - start_time
    
    print(f"\nPerformance test completed in {total_time:.2f} seconds")
    print(f"Average time per URL: {total_time / len(test_urls):.2f} seconds")

def main():
    """Main function to run all tests."""
    # Run the test suite
    print("Running PhishHunt test suite...")
    print("=" * 50)
    
    # Run unit tests without command line arguments
    import sys
    original_argv = sys.argv
    sys.argv = ['test_phish_detector.py']  # Reset argv to avoid argument conflicts
    
    try:
        unittest.main(verbosity=2, exit=False)
    finally:
        sys.argv = original_argv  # Restore original argv
    
    print("\n" + "=" * 50)
    print("Running performance test...")
    run_performance_test()
    
    print("\n" + "=" * 50)
    print("Test suite completed!")

if __name__ == '__main__':
    main()
