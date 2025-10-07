#!/usr/bin/env python3
"""
PhishHunt Startup Script
Provides easy access to different components of the phishing detection tool.
"""

import sys
import os
import argparse
from phish_detector import PhishDetector

def run_cli(url):
    """Run command line interface."""
    print(f"Analyzing URL: {url}")
    print("=" * 50)
    
    detector = PhishDetector()
    result = detector.analyze_url(url)
    report = detector.generate_report(result)
    print(report)
    
    # Color-coded output
    risk_level = result['risk_level']
    if risk_level in ['CRITICAL', 'HIGH']:
        print(f"\n🚨 WARNING: This URL appears to be {risk_level} risk!")
    elif risk_level == 'MEDIUM':
        print(f"\n⚠️  CAUTION: This URL has {risk_level} risk level.")
    elif risk_level == 'LOW':
        print(f"\n✅ This URL appears to be relatively safe ({risk_level} risk).")
    else:
        print(f"\n✅ This URL appears to be safe ({risk_level} risk).")

def run_web():
    """Run web interface."""
    print("Starting PhishHunt Web Interface...")
    print("Open your browser and go to: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    
    try:
        from web_app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except ImportError:
        print("Error: Flask not installed. Please run: pip install -r requirements.txt")
        sys.exit(1)

def run_examples():
    """Run example demonstrations."""
    print("Running PhishHunt Examples...")
    try:
        import examples
        examples.main()
    except ImportError:
        print("Error: examples.py not found")
        sys.exit(1)

def run_tests():
    """Run test suite."""
    print("Running PhishHunt Tests...")
    try:
        import test_phish_detector
        if hasattr(test_phish_detector, 'main'):
            test_phish_detector.main()
        else:
            print("Running basic tests...")
            import unittest
            # Run basic tests
            loader = unittest.TestLoader()
            suite = loader.loadTestsFromModule(test_phish_detector)
            runner = unittest.TextTestRunner(verbosity=2)
            runner.run(suite)
    except ImportError:
        print("Error: test_phish_detector.py not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error running tests: {e}")
        print("Running basic functionality test instead...")
        # Run a simple test
        try:
            from phish_detector import PhishDetector
            detector = PhishDetector()
            result = detector.analyze_url('https://www.google.com')
            print(f"✓ Basic test passed: {result['risk_level']} risk")
        except Exception as test_error:
            print(f"✗ Basic test failed: {test_error}")

def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='PhishHunt - Intelligent Phishing Detection Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py --url https://example.com          # Analyze a single URL
  python run.py --web                             # Start web interface
  python run.py --examples                        # Run examples
  python run.py --test                            # Run tests
        """
    )
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--url', help='URL to analyze')
    group.add_argument('--web', action='store_true', help='Start web interface')
    group.add_argument('--examples', action='store_true', help='Run examples')
    group.add_argument('--test', action='store_true', help='Run test suite')
    
    args = parser.parse_args()
    
    if args.url:
        run_cli(args.url)
    elif args.web:
        run_web()
    elif args.examples:
        run_examples()
    elif args.test:
        run_tests()

if __name__ == '__main__':
    main()
